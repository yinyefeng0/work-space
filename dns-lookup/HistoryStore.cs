using System;
using System.Collections.Generic;
using System.IO;
using System.Runtime.Serialization;
using System.Runtime.Serialization.Json;

namespace DomainLookup
{
    [DataContract]
    internal sealed class HistoryData
    {
        [DataMember(Name = "domains")]
        internal List<string> Domains = new List<string>();

        [DataMember(Name = "servers")]
        internal List<string> Servers = new List<string>();

        internal HistoryData Copy()
        {
            return new HistoryData
            {
                Domains = new List<string>(Domains),
                Servers = new List<string>(Servers)
            };
        }
    }

    internal sealed class HistoryStore
    {
        private readonly DataContractJsonSerializer serializer = new DataContractJsonSerializer(typeof(HistoryData));
        private readonly string path;
        internal HistoryData Data { get; private set; }

        internal HistoryStore(string path)
        {
            this.path = path;
            Data = new HistoryData();
        }

        internal void Load()
        {
            try
            {
                using (var file = File.OpenRead(path))
                {
                    var data = (HistoryData)serializer.ReadObject(file);
                    if (data == null || data.Domains == null || data.Servers == null ||
                        data.Domains.Exists(string.IsNullOrWhiteSpace) || data.Servers.Exists(string.IsNullOrWhiteSpace))
                        throw new SerializationException("历史记录文件格式无效。");
                    Data = data;
                }
            }
            catch (FileNotFoundException) { }
            catch (DirectoryNotFoundException) { }
        }

        internal void Save(HistoryData data)
        {
            Directory.CreateDirectory(Path.GetDirectoryName(path));
            string temporary = path + "." + Guid.NewGuid().ToString("N") + ".tmp";
            try
            {
                using (var file = new FileStream(temporary, FileMode.CreateNew, FileAccess.Write))
                {
                    serializer.WriteObject(file, data);
                    file.Flush(true);
                }
                if (File.Exists(path))
                    File.Replace(temporary, path, null);
                else
                    File.Move(temporary, path);
                Data = data;
            }
            finally
            {
                if (File.Exists(temporary))
                    File.Delete(temporary);
            }
        }

        internal static void Remember(List<string> items, string value)
        {
            items.RemoveAll(item => string.Equals(item, value, StringComparison.OrdinalIgnoreCase));
            items.Insert(0, value);
        }
    }
}
