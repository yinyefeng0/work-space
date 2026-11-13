using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Web.Script.Serialization;
using System.Windows.Automation;

// A single-purpose native messaging host. No browser debugging port, trust store or browser flags.
public static class NativeHost
{
    [DllImport("user32.dll")] private static extern IntPtr GetForegroundWindow();
    private static readonly JavaScriptSerializer Json = new JavaScriptSerializer();
    private static readonly string[] AdvancedNames = { "Advanced", "Erweitert", "高级", "進階" };

    [STAThread]
    public static void Main()
    {
        object response;
        try
        {
            Stream input = Console.OpenStandardInput();
            byte[] prefix = ReadExactly(input, 4);
            int length = BitConverter.ToInt32(prefix, 0);
            if (length < 1 || length > 8192) throw new Exception("Invalid message size.");
            var request = Json.Deserialize<Dictionary<string, object>>(Encoding.UTF8.GetString(ReadExactly(input, length)));
            string action = request.ContainsKey("action") ? request["action"] as string : null;
            if (action == "ping") response = new { ok = true, version = "1.0.0" };
            else if (action == "continueCertificate")
            {
                string address = request.ContainsKey("url") ? request["url"] as string : null;
                Uri expected;
                if (!Uri.TryCreate(address, UriKind.Absolute, out expected) || expected.Scheme != "https" ||
                    expected.DnsSafeHost != "tplinkmodem.net" || expected.UserInfo.Length != 0)
                    throw new Exception("Only https://tplinkmodem.net is allowed.");
                Continue(expected);
                response = new { ok = true };
            }
            else throw new Exception("Unsupported action.");
        }
        catch (Exception error) { response = new { ok = false, message = error.Message }; }
        try
        {
            byte[] payload = Encoding.UTF8.GetBytes(Json.Serialize(response));
            Stream output = Console.OpenStandardOutput();
            byte[] prefix = BitConverter.GetBytes(payload.Length);
            output.Write(prefix, 0, prefix.Length);
            output.Write(payload, 0, payload.Length);
            output.Flush();
        }
        catch { /* Browser disconnected or canceled the operation. */ }
    }

    private static byte[] ReadExactly(Stream stream, int count)
    {
        byte[] buffer = new byte[count];
        int offset = 0;
        while (offset < count)
        {
            int read = stream.Read(buffer, offset, count - offset);
            if (read == 0) throw new EndOfStreamException("Incomplete native message.");
            offset += read;
        }
        return buffer;
    }

    private static void Continue(Uri expected)
    {
        DateTime end = DateTime.UtcNow.AddSeconds(8);
        IntPtr lockedWindow = IntPtr.Zero;
        bool expanded = false;
        while (DateTime.UtcNow < end)
        {
            IntPtr handle = GetForegroundWindow();
            if (lockedWindow != IntPtr.Zero && handle != lockedWindow)
                throw new Exception("Browser focus changed; stopped.");
            AutomationElement root = AutomationElement.FromHandle(handle);
            string process = Process.GetProcessById(root.Current.ProcessId).ProcessName;
            if (process != "msedge" && process != "chrome")
                throw new Exception("Keep the router certificate tab in the foreground.");
            if (!AddressMatches(root, expected))
                throw new Exception("The active browser address changed; stopped.");
            lockedWindow = handle;

            AutomationElement errorCode = root.FindFirst(TreeScope.Descendants,
                new PropertyCondition(AutomationElement.NameProperty, "net::ERR_CERT_AUTHORITY_INVALID", PropertyConditionFlags.IgnoreCase));
            if (errorCode == null || errorCode.Current.IsOffscreen) { Thread.Sleep(200); continue; }

            AutomationElement proceed = FindProceed(root);
            if (proceed != null)
            {
                // Recheck foreground and address immediately before the final action.
                if (GetForegroundWindow() != lockedWindow || !AddressMatches(root, expected))
                    throw new Exception("The active tab changed; stopped.");
                Invoke(proceed);
                return;
            }
            if (!expanded)
            {
                AutomationElement advanced = FindAdvanced(root);
                if (advanced == null) { Thread.Sleep(200); continue; }
                if (GetForegroundWindow() != lockedWindow || !AddressMatches(root, expected))
                    throw new Exception("The active tab changed; stopped.");
                Invoke(advanced);
                expanded = true;
            }
            Thread.Sleep(200);
        }
        throw new Exception("No available Proceed link found. Continue manually if the browser allows it.");
    }

    private static bool AddressMatches(AutomationElement root, Uri expected)
    {
        var edits = root.FindAll(TreeScope.Descendants, new PropertyCondition(AutomationElement.ControlTypeProperty, ControlType.Edit));
        foreach (AutomationElement edit in edits)
        {
            string label = edit.Current.Name.Trim();
            bool omnibox = edit.Current.AutomationId == "addressEditBox" ||
                label == "Address and search bar" || label == "Adress- und Suchleiste" ||
                label == "Adresse und Suchleiste" || label == "Adress- und Suchfeld" ||
                label == "地址和搜索栏" || label == "網址列與搜尋列" || label == "網址列和搜尋列";
            if (!omnibox || edit.Current.IsOffscreen) continue;
            // The omnibox is browser chrome, outside the web document. Never trust a page text field.
            bool inDocument = false;
            AutomationElement parent = TreeWalker.ControlViewWalker.GetParent(edit);
            while (parent != null && !Automation.Compare(parent, root))
            {
                if (parent.Current.ControlType == ControlType.Document) { inDocument = true; break; }
                parent = TreeWalker.ControlViewWalker.GetParent(parent);
            }
            if (inDocument) continue;
            object pattern;
            if (!edit.TryGetCurrentPattern(ValuePattern.Pattern, out pattern)) continue;
            string value = ((ValuePattern)pattern).Current.Value.Trim().Trim('\u200e', '\u200f');
            if (!value.Contains("://")) value = "https://" + value;
            Uri actual;
            if (Uri.TryCreate(value, UriKind.Absolute, out actual) && actual.Scheme == "https" && actual.UserInfo.Length == 0 &&
                actual.DnsSafeHost == expected.DnsSafeHost && actual.Port == expected.Port &&
                actual.AbsolutePath == expected.AbsolutePath && actual.Query == expected.Query) return true;
        }
        return false;
    }

    private static bool Available(AutomationElement element)
    {
        return element != null && element.Current.IsEnabled && !element.Current.IsOffscreen;
    }

    private static AutomationElement FindAdvanced(AutomationElement root)
    {
        var buttons = root.FindAll(TreeScope.Descendants, new PropertyCondition(AutomationElement.ControlTypeProperty, ControlType.Button));
        foreach (AutomationElement element in buttons)
        {
            if (!Available(element)) continue;
            if (element.Current.AutomationId == "details-button") return element;
            foreach (string name in AdvancedNames)
                if (String.Equals(element.Current.Name.Trim(), name, StringComparison.OrdinalIgnoreCase)) return element;
        }
        return null;
    }

    private static AutomationElement FindProceed(AutomationElement root)
    {
        var links = root.FindAll(TreeScope.Descendants, new PropertyCondition(AutomationElement.ControlTypeProperty, ControlType.Hyperlink));
        foreach (AutomationElement element in links)
        {
            if (!Available(element)) continue;
            string name = element.Current.Name.Trim();
            if (!name.Contains("tplinkmodem.net")) continue;
            if (element.Current.AutomationId == "proceed-link" ||
                name.StartsWith("Proceed to ", StringComparison.OrdinalIgnoreCase) ||
                name.StartsWith("Weiter zu ", StringComparison.OrdinalIgnoreCase) ||
                name.StartsWith("继续访问") || name.StartsWith("继续前往") || name.StartsWith("繼續前往")) return element;
        }
        return null;
    }

    private static void Invoke(AutomationElement element)
    {
        object pattern;
        if (element.TryGetCurrentPattern(InvokePattern.Pattern, out pattern))
            ((InvokePattern)pattern).Invoke();
        else throw new Exception("The browser does not expose an accessible click action.");
    }
}
