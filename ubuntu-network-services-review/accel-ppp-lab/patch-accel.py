"""Apply the lab's provisioning extensions to the pinned accel-ppp source."""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "accel-pppd"


def edit(name, *changes):
    path = root / name
    source = path.read_text()
    for before, after in changes:
        if source.count(before) != 1:
            raise ValueError(f"{name}: expected exactly one anchor {before!r}")
        source = source.replace(before, after)
    path.write_text(source)


edit("include/ap_session.h",
     ("#include <sys/socket.h>", "#include <netinet/in.h>\n#include <sys/socket.h>"),
     ("\tuint64_t acct_rx_packets;", "\tstruct in6_addr assigned_dns6[2];\n"
      "\tunsigned int assigned_dns6_count;\n\n\tuint64_t acct_rx_packets;"))

edit("ppp/ppp_auth.c", (
    "\ttriton_event_fire(EV_SES_AUTHORIZED, &ppp->ses);",
    "\ttriton_event_fire(EV_SES_AUTHORIZED, &ppp->ses);\n\tif (ppp->ses.terminating)\n\t\treturn;",
))

edit("ppp/ipcp_opt_dns.c",
     ("#include <stdlib.h>", """#include <stdlib.h>
#include <stdio.h>
#include <errno.h>
#include <fcntl.h>
#include <spawn.h>
#include <sys/wait.h>
#include <unistd.h>

extern char **environ;"""),
     ("static void load_config(void)", r"""/* Reserve both address families before IPCP starts. */
static void reserve_session_dns(struct ap_session *ses)
{
	const char *helper;
	struct ev_dns_t dns = {.ses = ses};
	struct in6_addr dns6[2];
	posix_spawn_file_actions_t actions;
	int fd[2], status, ret, have_line;
	pid_t pid;
	FILE *response;
	char v4[2][INET_ADDRSTRLEN], v6[2][INET6_ADDRSTRLEN], line[160];

	if (ses->ctrl->type != CTRL_TYPE_PPPOE)
		return;
	helper = conf_get_opt("dns", "session-reserve");
	if (!helper)
		return;
	if (pipe2(fd, O_CLOEXEC))
		goto failed;
	ret = posix_spawn_file_actions_init(&actions);
	if (ret) {
		close(fd[0]);
		close(fd[1]);
		goto failed;
	}
	ret = posix_spawn_file_actions_adddup2(&actions, fd[1], STDOUT_FILENO);
	if (!ret) {
		char *argv[] = {"/usr/bin/timeout", "-k", "1", "4", (char *)helper,
			"--accel", ses->ifname, ses->ctrl->calling_station_id, ses->sessionid, NULL};
		ret = posix_spawn(&pid, argv[0], &actions, NULL, argv, environ);
	}
	posix_spawn_file_actions_destroy(&actions);
	close(fd[1]);
	if (ret) {
		close(fd[0]);
		goto failed;
	}
	response = fdopen(fd[0], "r");
	have_line = response && fgets(line, sizeof(line), response);
	if (response)
		fclose(response);
	else
		close(fd[0]);
	do {
		ret = waitpid(pid, &status, 0);
	} while (ret < 0 && errno == EINTR);
	if (ret != pid || !WIFEXITED(status) || WEXITSTATUS(status) || !have_line ||
	    sscanf(line, "%15s %15s %45s %45s", v4[0], v4[1], v6[0], v6[1]) != 4 ||
	    inet_pton(AF_INET, v4[0], &dns.dns1) != 1 ||
	    inet_pton(AF_INET, v4[1], &dns.dns2) != 1 ||
	    inet_pton(AF_INET6, v6[0], &dns6[0]) != 1 ||
	    inet_pton(AF_INET6, v6[1], &dns6[1]) != 1)
		goto failed;
	ev_dns(&dns);
	memcpy(ses->assigned_dns6, dns6, sizeof(dns6));
	ses->assigned_dns6_count = 2;
	return;

failed:
	log_ppp_error("DNS reservation failed; terminating session before IPCP\n");
	ap_session_terminate(ses, TERM_NAS_ERROR, 0);
}

static void load_config(void)"""),
     ("\ttriton_event_register_handler(EV_DNS, (triton_event_func)ev_dns);",
      "\ttriton_event_register_handler(EV_DNS, (triton_event_func)ev_dns);\n"
      "\ttriton_event_register_handler(EV_SES_AUTHORIZED, (triton_event_func)reserve_session_dns);"))

edit("extra/ipv6pool.c",
     ("mask > 127", "mask > 128"),
     ("\t\t\t\tmemcpy(&it->it.peer_intf_id, a->addr.s6_addr + 8, 8);",
      "\t\t\t\t/* The IA_NA host address is independent of the peer's link-local IID. */\n"
      "\t\t\t\tit->it.peer_intf_id = 0;"))

edit("ifcfg.c",
     ("""				if (ses->ctrl->ppp) {
					ifr6.ifr6_addr.s6_addr32[0] = htonl(0xfe800000);
					memcpy(ifr6.ifr6_addr.s6_addr + 8, &ses->ipv6->intf_id, 8);
					ifr6.ifr6_prefixlen = 64;
					ifr6.ifr6_ifindex = ses->ifindex;

					if (net->sock6_ioctl(SIOCSIFADDR, &ifr6))
						log_ppp_error("faild to set LL IPv6 address: %s\\n", strerror(errno));
				}""",
      """				if (ses->ctrl->ppp) {
					struct in6_addr peer = IN6ADDR_ANY_INIT;
					ifr6.ifr6_addr.s6_addr32[0] = htonl(0xfe800000);
					memcpy(ifr6.ifr6_addr.s6_addr + 8, &ses->ipv6->intf_id, 8);
					peer.s6_addr32[0] = htonl(0xfe800000);
					memcpy(peer.s6_addr + 8, &ses->ipv6->peer_intf_id, 8);
					if (ip6addr_add_peer(ses->ifindex, &ifr6.ifr6_addr, &peer))
						log_ppp_error("failed to set link-local IPv6 endpoints: %s\\n", strerror(errno));
				}"""),
     ("\t\t\t\tlog_ppp_error(\"failed to get interface flags: %s\\n\", strerror(errno));\n\n"
      "\t\t\tifr.ifr_flags |= IFF_UP;",
      "\t\t\t\tlog_ppp_error(\"failed to get interface flags: %s\\n\", strerror(errno));\n\n"
      "\t\t\t/* IPv6 ICMP and DHCPv6 use link-scoped multicast over PPP. */\n"
      "\t\t\tif (ses->ctrl->ppp && ses->ipv6)\n\t\t\t\tifr.ifr_flags |= IFF_MULTICAST;\n"
      "\t\t\tifr.ifr_flags |= IFF_UP;"),
     ("""			if (ses->ctrl->ppp) {
				ppp = container_of(ses, typeof(*ppp), ses);""",
      """			if (ses->ctrl->ppp && ses->ipv6) {
				struct in6_addr linklocal = { .s6_addr = {0xfe, 0x80} };
				struct in6_addr multicast = { .s6_addr = {0xff, 0x02} };
				if (ip6route_add(ses->ifindex, &linklocal, 64, NULL, 0, 1024) ||
				    ip6route_add(ses->ifindex, &multicast, 16, NULL, 0, 1024))
					log_ppp_error("failed to set IPv6 link-scope routes: %s\\n", strerror(errno));
			}

			if (ses->ctrl->ppp) {
				ppp = container_of(ses, typeof(*ppp), ses);"""))

edit("ipv6/dhcpv6.c",
     ("static uint8_t *conf_aftr_gw;", "static pthread_rwlock_t aftr_lock = PTHREAD_RWLOCK_INITIALIZER;\n"
      "static uint8_t *conf_aftr_gw;"),
     ("\t\t} else if (ntohs(*ptr) == D6_OPTION_AFTR_NAME) {",
      "\t\t} else if (ntohs(*ptr) == D6_OPTION_AFTR_NAME) {\n\t\t\tpthread_rwlock_rdlock(&aftr_lock);"),
     ("\t\t\t\tmemcpy(opt1->hdr->data, conf_aftr_gw, conf_aftr_gw_size);\n\t\t\t}",
      "\t\t\t\tmemcpy(opt1->hdr->data, conf_aftr_gw, conf_aftr_gw_size);\n\t\t\t}\n"
      "\t\t\tpthread_rwlock_unlock(&aftr_lock);"),
     ("static void insert_oro(struct dhcpv6_packet *reply, struct dhcpv6_option *opt)",
      "static void insert_oro(struct dhcpv6_packet *reply, struct dhcpv6_option *opt, "
      "struct ap_session *ses)"),
     ("\tstruct in6_addr addr, *addr_ptr;", """	const struct in6_addr *dns = ses->assigned_dns6_count ? ses->assigned_dns6 : conf_dns;
	int dns_count = ses->assigned_dns6_count ? ses->assigned_dns6_count : conf_dns_count;
	struct in6_addr addr, *addr_ptr;"""),
     ("""			if (conf_dns_count) {
				opt1 = dhcpv6_option_alloc(reply, D6_OPTION_DNS_SERVERS, conf_dns_count * sizeof(addr));
				for (j = 0, addr_ptr = (struct in6_addr *)opt1->hdr->data; j < conf_dns_count; j++, addr_ptr++)
					memcpy(addr_ptr, conf_dns + j, sizeof(addr));""",
      """			if (dns_count) {
				opt1 = dhcpv6_option_alloc(reply, D6_OPTION_DNS_SERVERS, dns_count * sizeof(addr));
				for (j = 0, addr_ptr = (struct in6_addr *)opt1->hdr->data; j < dns_count; j++, addr_ptr++)
					memcpy(addr_ptr, dns + j, sizeof(addr));"""),
     ("\t\t\t\t\t\t\tmemcpy(peer_addr.s6_addr, &a->addr, 8);\n"
      "\t\t\t\t\t\t\tmemcpy(peer_addr.s6_addr + 8, &ses->ipv6->peer_intf_id, 8);",
      "\t\t\t\t\t\t\tpeer_addr = a->addr;"),
     ("""	if (opt) {
		add_aftr_gw(opt);
	}""", """	pthread_rwlock_wrlock(&aftr_lock);
	if (conf_aftr_gw) {
		_free(conf_aftr_gw);
		conf_aftr_gw = NULL;
	}
	conf_aftr_gw_size = 0;
	if (opt && *opt)
		add_aftr_gw(opt);
	pthread_rwlock_unlock(&aftr_lock);"""))

dhcpv6 = root / "ipv6/dhcpv6.c"
source = dhcpv6.read_text()
assert source.count("insert_oro(reply, opt);") == 2
dhcpv6.write_text(source.replace("insert_oro(reply, opt);", "insert_oro(reply, opt, req->ses);"))

edit("ipv6/nd.c",
     ("static int conf_AdvLinkMTU;", "static int conf_AdvLinkMTU;\nstatic struct in6_addr conf_ppp_slaac_prefix;"),
     ("\t//struct nd_opt_mtu *mtu;", "\tstruct nd_opt_mtu *mtu;\n\tunsigned int unit;\n\tchar suffix;"),
     ("""	pinfo = (struct nd_opt_prefix_info *)(adv + 1);
	list_for_each_entry(a, &ses->ipv6->addr_list, entry) {""", """	pinfo = (struct nd_opt_prefix_info *)(adv + 1);
	if (conf_AdvLinkMTU) {
		mtu = (void *)pinfo;
		memset(mtu, 0, sizeof(*mtu));
		mtu->nd_opt_mtu_type = ND_OPT_MTU;
		mtu->nd_opt_mtu_len = 1;
		mtu->nd_opt_mtu_mtu = htonl(conf_AdvLinkMTU);
		pinfo = (void *)(mtu + 1);
	}
	if (!IN6_IS_ADDR_UNSPECIFIED(&conf_ppp_slaac_prefix) &&
	    sscanf(ses->ifname, "ppp%u%c", &unit, &suffix) == 1 && unit <= 65535) {
		struct in6_addr prefix = conf_ppp_slaac_prefix;
		prefix.s6_addr16[3] = htons(unit);
		memset(pinfo, 0, sizeof(*pinfo));
		pinfo->nd_opt_pi_type = ND_OPT_PREFIX_INFORMATION;
		pinfo->nd_opt_pi_len = 4;
		pinfo->nd_opt_pi_prefix_len = 64;
		pinfo->nd_opt_pi_flags_reserved = ND_OPT_PI_FLAG_ONLINK | ND_OPT_PI_FLAG_AUTO;
		pinfo->nd_opt_pi_valid_time = htonl(conf_AdvPrefixValidLifetime);
		pinfo->nd_opt_pi_preferred_time = htonl(conf_AdvPrefixPreferredLifetime);
		pinfo->nd_opt_pi_prefix = prefix;
		pinfo++;
		if (h->ra_sent == 1) {
			struct in6_addr legacy = conf_ppp_slaac_prefix;
			memcpy(legacy.s6_addr + 8, &ses->ipv6->peer_intf_id, 8);
			ip6route_add(ses->ifindex, &prefix, 64, NULL, 0, 1024);
			ip6route_add(ses->ifindex, &legacy, 128, NULL, 0, 10);
		}
	} else list_for_each_entry(a, &ses->ipv6->addr_list, entry) {"""),
     ("\tnet->sendto(h->hnd.fd, buf, endptr - buf, 0, (struct sockaddr *)dst_addr, sizeof(*dst_addr));",
      """	if (net->sendto(h->hnd.fd, buf, endptr - buf, 0, (struct sockaddr *)dst_addr, sizeof(*dst_addr)) < 0)
		log_ppp_error("ipv6_nd: send RA: %s\\n", strerror(errno));"""),
     ('\topt = conf_get_opt("ipv6-nd", "AdvLinkMTU");',
      """	memset(&conf_ppp_slaac_prefix, 0, sizeof(conf_ppp_slaac_prefix));
	opt = conf_get_opt("ipv6-nd", "ppp-slaac-prefix");
	if (opt && inet_pton(AF_INET6, opt, &conf_ppp_slaac_prefix) != 1)
		log_error("ipv6_nd: invalid ppp-slaac-prefix\\n");
	opt = conf_get_opt("ipv6-nd", "AdvLinkMTU");"""))
