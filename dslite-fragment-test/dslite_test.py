#!/usr/bin/env python3
"""DS-Lite fragmentation lab: offline PCAP generation, L2 sending, UDP checking."""
import argparse
import hashlib
import ipaddress
import json
import math
import re
import secrets
import socket
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from scapy.all import (Ether, IP, IPv6, IPv6ExtHdrFragment, PcapReader,
                       Raw, UDP, fragment, fragment6, get_if_hwaddr, rdpcap, sendp, wrpcap)

CASES = ("normal", "reverse", "first-last", "missing", "duplicate")
RECEIVE_POLL_SECONDS = 0.2


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def payload_for(size, token):
    """Unique content per run so stale fragments/previous deliveries are detectable."""
    seed = ("DSLITE:" + token + ":").encode("ascii") + bytes(range(256))
    return (seed * ((size + len(seed) - 1) // len(seed)))[:size]


def ordered_indices(count, case):
    if count < 2 and case != "normal":
        raise ValueError("This case needs at least two fragments; reduce fragment size.")
    indices = list(range(count))
    if case == "reverse":
        return indices[::-1]
    if case == "first-last":
        return indices[1:] + [0]
    if case == "missing":
        if count < 3:
            raise ValueError("missing needs at least three fragments; reduce fragment size.")
        return indices[:1] + indices[2:]
    if case == "duplicate":
        return indices[:1] + [0] + indices[1:]
    return indices


def make_ipv4(src, dst, sport, dport, size, token, ident, df=False):
    ipaddress.IPv4Address(src)
    ipaddress.IPv4Address(dst)
    pkt = IP(src=src, dst=dst, id=ident, flags="DF" if df else 0) / \
        UDP(sport=sport, dport=dport) / Raw(payload_for(size, token))
    return IP(bytes(pkt))  # finalize UDP checksum before fragmentation


def read_template(path, index):
    """Read an actual unfragmented Ethernet/IPv6/IPv4/UDP tunnel frame."""
    with PcapReader(str(path)) as reader:
        for number, frame in enumerate(reader):
            if number != index:
                continue
            if IPv6 not in frame:
                raise ValueError("Selected frame has no IPv6 layer.")
            pkt = IPv6(bytes(frame[IPv6]))
            if pkt.nh != 4 or not isinstance(pkt.payload, IP):
                raise ValueError("Select an unfragmented IPv6(nh=4)/IPv4 tunnel frame.")
            inner = pkt.payload
            if inner.frag or inner.flags.MF or not isinstance(inner.payload, UDP):
                raise ValueError("Template must contain a complete, unfragmented IPv4/UDP datagram.")
            if inner.len != len(bytes(inner)) or inner[UDP].len != len(bytes(inner[UDP])):
                raise ValueError("Truncated or padded inner datagram; select a full capture.")
            if pkt.plen != len(bytes(inner)):
                raise ValueError("Truncated or padded outer packet; select a full capture.")
            return pkt
    raise ValueError("Template packet index is outside the capture (index starts at 0).")


def make_ipv6_fragments(pkt, size, ident):
    # A Fragment Header belongs to the outer IPv6 layer; inner IPv4 stays intact.
    outer = IPv6(src=pkt.src, dst=pkt.dst, tc=pkt.tc, fl=pkt.fl, hlim=pkt.hlim) / \
        IPv6ExtHdrFragment(nh=4, id=ident) / pkt.payload.copy()
    return fragment6(outer, size)


def fragment_info(pkt):
    if IPv6ExtHdrFragment in pkt:
        hdr = pkt[IPv6ExtHdrFragment]
        return {"ip_length": len(bytes(pkt)), "id": hdr.id,
                "offset_bytes": hdr.offset * 8, "more": bool(hdr.m)}
    hdr = pkt[IP]
    return {"ip_length": len(bytes(pkt)), "id": hdr.id,
            "offset_bytes": hdr.frag * 8, "more": bool(hdr.flags.MF)}


def validate_mac(value):
    if not re.fullmatch(r"(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}", value):
        raise ValueError("MAC must have the form 00:11:22:33:44:55.")
    return value


def validate_ppp_interface(iface, packets):
    if not sys.platform.startswith("linux"):
        raise ValueError("replay6 --send requires Linux on the AFTR/PPPoE server.")
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,15}", iface):
        raise ValueError("Invalid Linux interface name.")
    base = Path("/sys/class/net") / iface
    if int((base / "type").read_text().strip()) != 512:  # ARPHRD_PPP
        raise ValueError("replay6 requires a PPP interface (for example ppp0); use replay for Ethernet.")
    mtu = int((base / "mtu").read_text().strip())
    if any(len(bytes(packet)) > mtu for packet in packets):
        raise ValueError("Generated IPv6 fragment exceeds the PPP MTU; reduce send6 --fragment-size.")
    return mtu


def send_scheduled(frames, schedule, send_one, metadata):
    deadline = time.monotonic()
    for frame, offset in zip(frames, schedule):
        time.sleep(max(0, deadline + offset - time.monotonic()))
        send_one(frame)
        metadata["frames_sent"] += 1


def transmit(args, frames, schedule, metadata, save_manifest):
    metadata["execution"] = "sending"
    metadata["frames_sent"] = 0
    metadata["send_started_utc"] = datetime.now(timezone.utc).isoformat()
    save_manifest()
    try:
        if args.command == "replay6":
            metadata["ppp_mtu"] = validate_ppp_interface(args.iface, frames)
            # Cooked device-level packets start with IPv6. The PPP driver adds
            # PPP/PPPoE. Avoid LOCAL_OUT IPv6 defrag rewriting our fragment order.
            family = getattr(socket, "AF_PACKET", 17)  # Linux AF_PACKET
            with socket.socket(family, socket.SOCK_DGRAM, socket.htons(0x86DD)) as sock:
                sock.bind((args.iface, 0x86DD))

                def send_ipv6(packet):
                    raw = bytes(packet)
                    if sock.send(raw) != len(raw):
                        raise OSError("Incomplete IPv6 packet write.")

                send_scheduled(frames, schedule, send_ipv6, metadata)
        else:
            from scapy.all import conf
            with conf.L2socket(iface=args.iface) as sock:
                send_scheduled(frames, schedule,
                               lambda frame: sendp(frame, socket=sock, verbose=False), metadata)
        metadata["execution"] = "sent"
    except BaseException:
        metadata["execution"] = "interrupted_or_failed"
        raise
    finally:
        metadata["send_finished_utc"] = datetime.now(timezone.utc).isoformat()
        save_manifest()
    print("Transmitted frames:", metadata["frames_sent"], "(verify on an external capture)")


def write_run(args, packets, inner, metadata):
    order = ordered_indices(len(packets), args.case)
    src_mac = args.src_mac
    if src_mac is None:
        src_mac = get_if_hwaddr(args.iface) if args.send else "02:00:00:00:00:02"
    dst_mac = args.dst_mac or "02:00:00:00:00:01"
    validate_mac(src_mac)
    validate_mac(dst_mac)
    frames = [Ether(src=src_mac, dst=dst_mac) / packets[i] for i in order]
    start = time.time()
    elapsed = 0.0
    schedule = []
    for number, frame in enumerate(frames):
        if number:
            elapsed += args.interval
        if number == len(frames) - 1:
            elapsed += args.delay_last
        frame.time = start + elapsed
        schedule.append(round(elapsed, 6))
    if args.output:
        prefix = Path(args.output)
    else:
        prefix = Path("artifacts") / (args.command + "-" +
                 datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" +
                 secrets.token_hex(3))
    pcap = Path(str(prefix) + ".pcap")
    manifest = Path(str(prefix) + ".json")
    if pcap.exists() or manifest.exists():
        raise ValueError("Output already exists; choose a new --output prefix.")
    prefix.parent.mkdir(parents=True, exist_ok=True)
    data = bytes(inner[UDP].payload)
    metadata.update({
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "command": args.command, "case": args.case,
        "execution": "offline", "pcap": str(pcap),
        "expected_payload_length": len(data), "expected_sha256": sha256(data),
        "inner_src": inner.src, "inner_dst": inner.dst,
        "sport": inner[UDP].sport, "dport": inner[UDP].dport,
        "fragment_count": len(packets), "send_order_zero_based": order,
        "scheduled_seconds": schedule,
        "fragments": [fragment_info(p) for p in packets],
        "src_mac": src_mac, "dst_mac": dst_mac,
        "expect_delivery": (None if args.command == "send6" and args.case == "duplicate"
                            else args.case != "missing"),
    })
    wrpcap(str(pcap), frames)
    metadata["pcap_sha256"] = sha256(pcap.read_bytes())

    def save_manifest():
        manifest.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")

    save_manifest()
    print("PCAP:", pcap)
    print("Manifest:", manifest)
    print("Order:", order, "Payload:", len(data), "SHA256:", sha256(data))
    if not args.send:
        print("Offline generation only. Add --send --iface ... --dst-mac ... to transmit.")
        return
    transmit(args, frames, schedule, metadata, save_manifest)


def replay_run(args):
    manifest = Path(args.manifest)
    metadata = json.loads(manifest.read_text(encoding="utf-8"))
    # PCAP sits next to its manifest; permits copying the pair to another host.
    pcap = manifest.with_suffix(".pcap")
    if sha256(pcap.read_bytes()) != metadata["pcap_sha256"]:
        raise ValueError("PCAP checksum differs from its manifest.")
    frames = list(rdpcap(str(pcap)))
    schedule = metadata["scheduled_seconds"]
    if not frames or len(frames) != len(schedule):
        raise ValueError("PCAP frame count does not match the manifest schedule.")
    previous = 0
    for offset in schedule:
        if not math.isfinite(offset) or offset < previous:
            raise ValueError("Invalid replay schedule.")
        previous = offset
    ppp = args.command == "replay6"
    if ppp:
        if metadata.get("command") != "send6":
            raise ValueError("replay6 requires a send6-generated manifest.")
        packets = []
        for frame in frames:
            if IPv6 not in frame or IPv6ExtHdrFragment not in frame:
                raise ValueError("replay6 requires outer IPv6 fragments.")
            packets.append(IPv6(bytes(frame[IPv6])))
        frames = packets
    else:
        src_mac = validate_mac(args.src_mac or get_if_hwaddr(args.iface)) if args.send else args.src_mac
        dst_mac = validate_mac(args.dst_mac)
        for frame in frames:
            if not isinstance(frame, Ether):
                raise ValueError("Replay requires Ethernet frames.")
            frame.dst = dst_mac
            if src_mac:
                frame.src = src_mac
    if not args.send:
        print("Validated replay:", len(frames), "frames. Add --send to transmit.")
        return
    metadata["replay_of"] = str(manifest)
    metadata["transport"] = "ppp-ipv6-cooked" if ppp else "ethernet"
    metadata["iface"] = args.iface
    if ppp:
        metadata.pop("src_mac", None)
        metadata.pop("dst_mac", None)
    else:
        metadata["src_mac"] = src_mac
        metadata["dst_mac"] = dst_mac
    journal = manifest.with_name(manifest.stem + "-replay-" + secrets.token_hex(4) + ".json")

    def save_journal():
        journal.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")

    print("Replay journal:", journal)
    transmit(args, frames, schedule, metadata, save_journal)


def run_sender(args):
    if args.send and (not args.iface or not args.dst_mac):
        raise ValueError("Sending requires --iface and --dst-mac (next-hop MAC).")
    if any(not math.isfinite(v) or v < 0 for v in (args.interval, args.delay_last)):
        raise ValueError("Intervals must be nonnegative.")
    if args.command == "send4":
        if not 1 <= args.payload_size <= 65507:
            raise ValueError("UDP payload size must be 1..65507.")
        if args.df and not args.whole:
            raise ValueError("Use --df with --whole; intentional IPv4 fragments use DF=0.")
        if not 8 <= args.fragment_size <= 65512 or args.fragment_size % 8:
            raise ValueError("IPv4 fragment size must be a multiple of 8 in 8..65512.")
        token = secrets.token_hex(8)
        ident = secrets.randbelow(65536)
        inner = make_ipv4(args.src, args.dst, args.sport, args.dport,
                          args.payload_size, token, ident, args.df)
        packets = [inner] if args.whole else fragment(inner, args.fragment_size)
        metadata = {"token": token, "whole": args.whole, "df": args.df}
    else:
        if not 80 <= args.fragment_size <= 65535:
            raise ValueError("IPv6 fragment total size must be 80..65535.")
        template = read_template(args.template_pcap, args.packet_index)
        packets = make_ipv6_fragments(template, args.fragment_size, secrets.randbits(32))
        if len(packets) < 2:
            raise ValueError("Template does not need fragmentation; reduce --fragment-size.")
        inner = template.payload
        metadata = {"template_pcap": str(args.template_pcap),
                    "packet_index_zero_based": args.packet_index,
                    "outer_src": template.src, "outer_dst": template.dst}
    write_run(args, packets, inner, metadata)


def run_receiver(args):
    expected = None
    if args.expect:
        expected = json.loads(Path(args.expect).read_text(encoding="utf-8"))
    log = Path(args.log)
    log.parent.mkdir(parents=True, exist_ok=True)
    mismatches = 0
    received = 0
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((args.bind, args.port))
        if args.peer:
            sock.sendto(b"DSLITE-PRIME", (args.peer, args.peer_port))
        print("Listening:", sock.getsockname(), "Log:", log, flush=True)
        with log.open("a", encoding="utf-8") as output:
            idle_since = time.monotonic()
            while not args.count or received < args.count:
                # Windows can defer Ctrl+C while recvfrom blocks indefinitely.
                # Poll quietly so Python handles signals without ending the session.
                wait = RECEIVE_POLL_SECONDS
                if args.timeout:
                    remaining = args.timeout - (time.monotonic() - idle_since)
                    if remaining <= 0:
                        print("Receive timeout. Compare log and captures before judging.", flush=True)
                        return 2
                    wait = min(wait, remaining)
                sock.settimeout(wait)
                try:
                    data, peer = sock.recvfrom(65535)
                except socket.timeout:
                    continue
                idle_since = time.monotonic()
                received += 1
                digest = sha256(data)
                match = None if expected is None else (
                    len(data) == expected["expected_payload_length"] and
                    digest == expected["expected_sha256"] and
                    expected.get("expect_delivery", True) is not False)
                if match is False:
                    mismatches += 1
                record = {"time_utc": datetime.now(timezone.utc).isoformat(),
                          "peer": list(peer), "length": len(data), "sha256": digest,
                          "matches_expected": match}
                if args.echo:
                    reply = payload_for(args.reply_size, secrets.token_hex(8)) if args.reply_size else data
                    sent = sock.sendto(reply, peer)
                    record.update({"reply_length": len(reply),
                                   "reply_sha256": sha256(reply), "reply_bytes_sent": sent})
                line = json.dumps(record, ensure_ascii=False)
                print(line, flush=True)
                output.write(line + "\n")
                output.flush()
    return 1 if mismatches else 0


def port(value):
    number = int(value)
    if not 1 <= number <= 65535:
        raise argparse.ArgumentTypeError("port must be 1..65535")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("send4", "send6"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--case", choices=CASES, default="normal")
        cmd.add_argument("--interval", type=float, default=0.05, help="seconds between frames")
        cmd.add_argument("--delay-last", type=float, default=0, help="extra delay before final sent frame")
        cmd.add_argument("--output", help="output prefix; writes .pcap and .json")
        cmd.add_argument("--send", action="store_true", help="transmit after generating artifacts")
        cmd.add_argument("--iface")
        cmd.add_argument("--src-mac")
        cmd.add_argument("--dst-mac", help="Ethernet next-hop MAC; required for sending")
        if name == "send4":
            cmd.add_argument("--src", required=True)
            cmd.add_argument("--dst", required=True)
            cmd.add_argument("--sport", type=port, default=40000)
            cmd.add_argument("--dport", type=port, default=50000)
            cmd.add_argument("--payload-size", type=int, default=3000)
            cmd.add_argument("--fragment-size", type=int, default=1200,
                             help="IPv4 fragment payload size, excludes IPv4 header")
            cmd.add_argument("--whole", action="store_true", help="send one complete IPv4 packet")
            cmd.add_argument("--df", action="store_true", help="set DF; requires --whole")
        else:
            cmd.add_argument("--template-pcap", type=Path, required=True)
            cmd.add_argument("--packet-index", type=int, default=0, help="zero-based frame index")
            cmd.add_argument("--fragment-size", type=int, default=700,
                             help="maximum IPv6 fragment total size, includes IPv6 and fragment headers")
    replay = commands.add_parser("replay", help="replay a previously generated PCAP/manifest pair")
    replay.add_argument("--manifest", required=True)
    replay.add_argument("--iface", required=True)
    replay.add_argument("--dst-mac", required=True)
    replay.add_argument("--src-mac")
    replay.add_argument("--send", action="store_true")
    replay6 = commands.add_parser("replay6", help="Linux PPP: replay IPv6 fragments through a PPP interface")
    replay6.add_argument("--manifest", required=True)
    replay6.add_argument("--iface", required=True, help="PPP interface toward this B4, e.g. ppp0")
    replay6.add_argument("--send", action="store_true")
    receiver = commands.add_parser("receive")
    receiver.add_argument("--bind", default="0.0.0.0")
    receiver.add_argument("--port", type=port, default=50000)
    receiver.add_argument("--expect", help="sender .json manifest for length/SHA256 comparison")
    receiver.add_argument("--log", default="artifacts/receive.jsonl")
    receiver.add_argument("--echo", action="store_true")
    receiver.add_argument("--reply-size", type=int, default=0,
                          help="with --echo: reply with this many generated bytes; 0 echoes input")
    receiver.add_argument("--peer", help="send a small priming datagram from this bound socket")
    receiver.add_argument("--peer-port", type=port, default=50000)
    receiver.add_argument("--count", type=int, default=0, help="stop after N datagrams; 0 means unlimited")
    receiver.add_argument("--timeout", type=float, default=0, help="receive idle timeout; 0 means unlimited")
    args = parser.parse_args(argv)
    try:
        if args.command == "receive":
            if args.count < 0 or not math.isfinite(args.timeout) or args.timeout < 0:
                raise ValueError("count/timeout must be nonnegative.")
            if not 0 <= args.reply_size <= 65507 or (args.reply_size and not args.echo):
                raise ValueError("reply-size must be 0..65507 and requires --echo.")
            return run_receiver(args)
        if args.command in ("replay", "replay6"):
            replay_run(args)
            return 0
        run_sender(args)
        return 0
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nStopped by keyboard interrupt.", file=sys.stderr, flush=True)
        sys.exit(130)
