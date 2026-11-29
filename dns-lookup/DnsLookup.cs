using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Diagnostics;
using System.Globalization;
using System.Linq;
using System.Net;
using System.Net.Sockets;
using System.Runtime.InteropServices;
using System.Text.RegularExpressions;

namespace DomainLookup
{
    internal static class QueryInput
    {
        internal static string Domain(string value)
        {
            string domain = new IdnMapping().GetAscii(value);
            string name = domain.EndsWith(".", StringComparison.Ordinal)
                ? domain.Substring(0, domain.Length - 1) : domain;
            if (name.Length > 253 ||
                !Regex.IsMatch(name, @"^(?:\*\.)?(?:[A-Za-z0-9_](?:[A-Za-z0-9_-]{0,61}[A-Za-z0-9_])?\.)*[A-Za-z0-9_](?:[A-Za-z0-9_-]{0,61}[A-Za-z0-9_])?\z"))
                throw new ArgumentException();
            return domain;
        }

        internal static IPAddress Server(string value)
        {
            IPAddress address;
            if (!IPAddress.TryParse(value, out address) ||
                (address.AddressFamily == AddressFamily.InterNetwork && address.ToString() != value))
                throw new ArgumentException();
            return address;
        }
    }

    internal enum DnsType : ushort { A = 1, NS = 2, CNAME = 5, MX = 15, TXT = 16, AAAA = 28 }

    internal sealed class LookupRecord
    {
        internal string Name;
        internal DnsType Type;
        internal string Value;
        internal uint Ttl;
    }

    internal sealed class LookupResult
    {
        internal readonly List<LookupRecord> Records = new List<LookupRecord>();
        internal DnsType Type;
        internal int Status;
        internal long Milliseconds;

        internal string Summary
        {
            get
            {
                string message;
                switch (Status)
                {
                    case 0:
                        int count = Records.Count(record => record.Type == Type);
                        message = count == 0 ? "无此类型记录" : count + " 条";
                        break;
                    case 9501: message = "无此类型记录"; break;
                    case 9003: message = "域名不存在 (NXDOMAIN)"; break;
                    case 9002: message = "DNS 服务器故障 (SERVFAIL)"; break;
                    case 9005: message = "DNS 服务器拒绝查询 (REFUSED)"; break;
                    case 1460:
                    case 10060: message = "查询超时"; break;
                    default: message = new Win32Exception(Status).Message + " (" + Status + ")"; break;
                }
                return Type + " " + message + " · " + Milliseconds + " ms";
            }
        }
    }

    internal static class DnsLookup
    {
        private const ulong BypassCache = 0x0008;
        private const ulong NoLocalName = 0x0020;
        private const ulong NoHostsFile = 0x0040;
        private const ulong NoNetBt = 0x0080;
        private const ulong WireOnly = 0x0100;
        private const ulong NoMulticast = 0x0800;
        private const ulong TreatAsFqdn = 0x1000;
        private const uint AnswerSection = 1;
        private const uint SectionMask = 3;
        private const int FreeRecordList = 1;

        [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
        private struct NativeRequest
        {
            internal uint Version;
            [MarshalAs(UnmanagedType.LPWStr)]
            internal string Name;
            internal DnsType Type;
            internal ulong Options;
            internal IntPtr Servers;
            internal uint InterfaceIndex;
            internal IntPtr Callback;
            internal IntPtr Context;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct NativeResult
        {
            internal uint Version;
            internal int Status;
            internal ulong Options;
            internal IntPtr Records;
            internal IntPtr Reserved;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct NativeRecordHeader
        {
            internal IntPtr Next;
            internal IntPtr Name;
            internal DnsType Type;
            internal ushort DataLength;
            internal uint Flags;
            internal uint Ttl;
            internal uint Reserved;
        }

        // One-entry DNS_ADDR_ARRAY, with its 32-byte sockaddr and 32 reserved bytes.
        [StructLayout(LayoutKind.Sequential)]
        private struct NativeServerList
        {
            internal uint MaxCount;
            internal uint Count;
            internal uint Tag;
            internal ushort Family;
            internal ushort ReservedWord;
            internal uint Flags;
            internal uint MatchFlag;
            internal uint Reserved1;
            internal uint Reserved2;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 64)]
            internal byte[] Address;
        }

        [DllImport("dnsapi.dll", ExactSpelling = true)]
        private static extern int DnsQueryEx(ref NativeRequest request, ref NativeResult result, IntPtr cancel);

        [DllImport("dnsapi.dll", ExactSpelling = true)]
        private static extern void DnsRecordListFree(IntPtr records, int freeType);

        internal static LookupResult Query(string domain, IPAddress server, DnsType type)
        {
            var timer = Stopwatch.StartNew();
            var result = new LookupResult { Type = type };
            var request = new NativeRequest { Version = 1, Name = domain, Type = type };
            var nativeResult = new NativeResult { Version = 1 };
            try
            {
                if (server != null)
                {
                    NativeServerList list = ToServerList(server);
                    request.Servers = Marshal.AllocHGlobal(Marshal.SizeOf(typeof(NativeServerList)));
                    Marshal.StructureToPtr(list, request.Servers, false);
                    request.Options = BypassCache | NoLocalName | NoHostsFile | NoNetBt |
                        WireOnly | NoMulticast | TreatAsFqdn;
                }
                int status = DnsQueryEx(ref request, ref nativeResult, IntPtr.Zero);
                result.Status = status != 0 ? status : nativeResult.Status;
                ReadRecords(nativeResult.Records, result.Records);
            }
            finally
            {
                if (nativeResult.Records != IntPtr.Zero)
                    DnsRecordListFree(nativeResult.Records, FreeRecordList);
                if (request.Servers != IntPtr.Zero)
                    Marshal.FreeHGlobal(request.Servers);
            }
            result.Milliseconds = timer.ElapsedMilliseconds;
            return result;
        }

        private static NativeServerList ToServerList(IPAddress server)
        {
            var endpoint = new IPEndPoint(server, 0).Serialize();
            var list = new NativeServerList { MaxCount = 1, Count = 1, Address = new byte[64] };
            for (int index = 0; index < endpoint.Size; index++)
                list.Address[index] = endpoint[index];
            return list;
        }

        private static void ReadRecords(IntPtr current, List<LookupRecord> records)
        {
            int headerSize = Marshal.SizeOf(typeof(NativeRecordHeader));
            while (current != IntPtr.Zero)
            {
                var header = (NativeRecordHeader)Marshal.PtrToStructure(current, typeof(NativeRecordHeader));
                IntPtr data = IntPtr.Add(current, headerSize);
                current = header.Next;
                if ((header.Flags & SectionMask) != AnswerSection)
                    continue;
                string value = ReadValue(header.Type, data);
                if (value != null)
                {
                    records.Add(new LookupRecord
                    {
                        Name = Marshal.PtrToStringUni(header.Name),
                        Type = header.Type,
                        Value = value,
                        Ttl = header.Ttl
                    });
                }
            }
        }

        private static string ReadValue(DnsType type, IntPtr data)
        {
            switch (type)
            {
                case DnsType.A:
                case DnsType.AAAA:
                    byte[] bytes = new byte[type == DnsType.A ? 4 : 16];
                    Marshal.Copy(data, bytes, 0, bytes.Length);
                    return new IPAddress(bytes).ToString();
                case DnsType.NS:
                case DnsType.CNAME:
                    return Marshal.PtrToStringUni(Marshal.ReadIntPtr(data));
                case DnsType.MX:
                    ushort priority = unchecked((ushort)Marshal.ReadInt16(data, IntPtr.Size));
                    return priority + " " + Marshal.PtrToStringUni(Marshal.ReadIntPtr(data));
                case DnsType.TXT:
                    int count = Marshal.ReadInt32(data);
                    string[] strings = new string[count];
                    for (int index = 0; index < count; index++)
                    {
                        IntPtr text = Marshal.ReadIntPtr(data, (index + 1) * IntPtr.Size);
                        strings[index] = Marshal.PtrToStringUni(text);
                    }
                    return string.Concat(strings);
                default:
                    return null;
            }
        }
    }
}
