using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Net;
using System.Security.Principal;
using System.Threading;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace DomainLookup
{
    internal static class Program
    {
        [STAThread]
        private static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            string userId;
            using (var identity = WindowsIdentity.GetCurrent())
                userId = identity.User.Value;
            using (var instance = new Mutex(false, @"Global\DomainLookup." + userId))
            {
                bool acquired;
                try { acquired = instance.WaitOne(0); }
                catch (AbandonedMutexException) { acquired = true; }
                if (!acquired)
                {
                    MessageBox.Show("域名查询工具已打开。", "域名查询工具",
                        MessageBoxButtons.OK, MessageBoxIcon.Information);
                    return;
                }
                try
                {
                    string path = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                        "DomainLookup", "history.json");
                    Application.Run(new MainWindow(new HistoryStore(path)));
                }
                finally { instance.ReleaseMutex(); }
            }
        }
    }

    internal sealed class MainWindow : Form
    {
        private readonly HistoryStore history;
        private readonly ComboBox domain = new ComboBox();
        private readonly ComboBox server = new ComboBox();
        private readonly ComboBox recordType = new ComboBox();
        private readonly DataGridView results = new DataGridView();
        private readonly Label status = new Label();
        private readonly Label resultTitle = new Label();
        private readonly Button queryButton;
        private readonly Button copyButton;
        private string historyError;

        internal MainWindow(HistoryStore history)
        {
            SuspendLayout();
            this.history = history;
            Text = "域名查询工具";
            Font = Theme.BodyFont;
            AutoScaleDimensions = new SizeF(96, 96);
            AutoScaleMode = AutoScaleMode.Dpi;
            BackColor = Theme.Canvas;
            ForeColor = Theme.Ink;
            ClientSize = new Size(840, 590);
            MinimumSize = new Size(710, 490);
            StartPosition = FormStartPosition.CenterScreen;

            queryButton = Theme.Button("查询", 102, true);
            queryButton.Click += Query;
            copyButton = Theme.Button("复制结果", 102, false);
            copyButton.Enabled = false;
            copyButton.Click += CopyResults;

            var body = new TableLayoutPanel
            {
                Dock = DockStyle.Fill, ColumnCount = 1, RowCount = 4, Padding = new Padding(24, 14, 24, 12)
            };
            body.RowStyles.Add(new RowStyle(SizeType.Absolute, 53));
            body.RowStyles.Add(new RowStyle(SizeType.Absolute, 160));
            body.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
            body.RowStyles.Add(new RowStyle(SizeType.Absolute, 36));
            Controls.Add(body);
            var title = Theme.Label("域名查询", 21, true);
            title.Dock = DockStyle.Fill;
            body.Controls.Add(title, 0, 0);
            body.Controls.Add(CreateInputs(), 0, 1);
            body.Controls.Add(CreateResults(), 0, 2);
            status.Dock = DockStyle.Fill;
            status.TextAlign = ContentAlignment.MiddleLeft;
            status.AutoEllipsis = true;
            status.ForeColor = Theme.Muted;
            status.Text = "输入域名后按 Enter 或点击查询。";
            body.Controls.Add(status, 0, 3);

            AcceptButton = queryButton;
            ActiveControl = domain;
            try { history.Load(); }
            catch (Exception error)
            {
                historyError = error.Message;
                status.Text = "历史记录读取失败。";
                Shown += (sender, args) => ShowError("读取历史记录失败", historyError);
            }
            RefreshHistory();
            ResumeLayout(true);
        }

        private Control CreateInputs()
        {
            var fields = new TableLayoutPanel
            {
                Dock = DockStyle.Fill, BackColor = Color.White, ColumnCount = 3, RowCount = 3,
                Margin = new Padding(0, 0, 0, 12), Padding = new Padding(14, 10, 14, 10)
            };
            fields.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 80));
            fields.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            fields.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 112));
            for (int row = 0; row < 3; row++)
                fields.RowStyles.Add(new RowStyle(SizeType.Percent, 100f / 3));

            ConfigureInput(domain, "域名", 254);
            ConfigureInput(server, "DNS 服务器，留空时使用本机 DNS", 64);
            var domainHistory = Theme.Button("管理域名", 102, false);
            domainHistory.Click += (sender, args) => ManageHistory(true);
            var dnsHistory = Theme.Button("管理 DNS", 102, false);
            dnsHistory.Click += (sender, args) => ManageHistory(false);
            AddInputRow(fields, 0, "域名", domain, domainHistory);
            AddInputRow(fields, 1, "DNS 服务器", server, dnsHistory);

            var hint = new Label
            {
                Text = "留空时使用本机 DNS，可填 IPv4 或 IPv6 地址。", ForeColor = Theme.Muted,
                AutoSize = true, Margin = new Padding(12, 8, 0, 0)
            };
            recordType.DropDownStyle = ComboBoxStyle.DropDownList;
            recordType.AccessibleName = "记录类型";
            recordType.Width = 120;
            recordType.Margin = new Padding(0, 5, 0, 0);
            recordType.Items.Add("A + AAAA");
            foreach (DnsType item in new[] { DnsType.A, DnsType.AAAA, DnsType.CNAME, DnsType.MX, DnsType.NS, DnsType.TXT })
                recordType.Items.Add(item);
            recordType.SelectedIndex = 0;
            var options = new FlowLayoutPanel { Dock = DockStyle.Fill, WrapContents = false, Margin = Padding.Empty };
            options.Controls.Add(recordType);
            options.Controls.Add(hint);
            AddInputRow(fields, 2, "记录类型", options, queryButton);
            return fields;
        }

        private static void ConfigureInput(ComboBox input, string accessibleName, int maxLength)
        {
            input.Dock = DockStyle.Fill;
            input.Margin = new Padding(0, 6, 0, 0);
            input.AccessibleName = accessibleName;
            input.DropDownStyle = ComboBoxStyle.DropDown;
            input.MaxLength = maxLength;
            input.IntegralHeight = true;
            input.MaxDropDownItems = 12;
        }

        private static void AddInputRow(TableLayoutPanel table, int row, string caption, Control input, Button button)
        {
            var label = Theme.Label(caption, 9, false);
            label.Dock = DockStyle.Fill;
            button.Anchor = AnchorStyles.Right;
            table.Controls.Add(label, 0, row);
            table.Controls.Add(input, 1, row);
            table.Controls.Add(button, 2, row);
        }

        private Control CreateResults()
        {
            var panel = new TableLayoutPanel
            {
                Dock = DockStyle.Fill, BackColor = Color.White, Margin = Padding.Empty, ColumnCount = 2, RowCount = 2,
                Padding = new Padding(14, 5, 14, 12)
            };
            panel.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            panel.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 112));
            panel.RowStyles.Add(new RowStyle(SizeType.Absolute, 46));
            panel.RowStyles.Add(new RowStyle(SizeType.Percent, 100));

            resultTitle.Text = "查询结果";
            resultTitle.Font = Theme.SectionFont;
            resultTitle.Dock = DockStyle.Fill;
            resultTitle.TextAlign = ContentAlignment.MiddleLeft;
            resultTitle.AutoEllipsis = true;
            copyButton.Anchor = AnchorStyles.Right;
            panel.Controls.Add(resultTitle, 0, 0);
            panel.Controls.Add(copyButton, 1, 0);

            results.Dock = DockStyle.Fill;
            results.Margin = Padding.Empty;
            results.AccessibleName = "查询结果";
            results.ReadOnly = true;
            results.AllowUserToAddRows = false;
            results.AllowUserToDeleteRows = false;
            results.AllowUserToResizeRows = false;
            results.RowHeadersVisible = false;
            results.AutoSizeColumnsMode = DataGridViewAutoSizeColumnsMode.Fill;
            results.AutoSizeRowsMode = DataGridViewAutoSizeRowsMode.AllCells;
            results.SelectionMode = DataGridViewSelectionMode.FullRowSelect;
            results.ClipboardCopyMode = DataGridViewClipboardCopyMode.EnableWithoutHeaderText;
            results.BackgroundColor = Color.White;
            results.GridColor = Theme.Line;
            results.BorderStyle = BorderStyle.FixedSingle;
            results.CellBorderStyle = DataGridViewCellBorderStyle.SingleHorizontal;
            results.ColumnHeadersBorderStyle = DataGridViewHeaderBorderStyle.None;
            results.ColumnHeadersHeight = 33;
            results.EnableHeadersVisualStyles = false;
            results.ColumnHeadersDefaultCellStyle.BackColor = Theme.Canvas;
            results.ColumnHeadersDefaultCellStyle.ForeColor = Theme.Ink;
            results.DefaultCellStyle.Padding = new Padding(5, 5, 5, 5);
            results.DefaultCellStyle.WrapMode = DataGridViewTriState.True;
            results.DefaultCellStyle.SelectionBackColor = Color.FromArgb(218, 234, 250);
            results.DefaultCellStyle.SelectionForeColor = Theme.Ink;
            AddColumn("记录名称", 32, 105);
            AddColumn("类型", 9, 54);
            AddColumn("记录值", 50, 140);
            AddColumn("TTL (秒)", 9, 72);
            panel.Controls.Add(results, 0, 1);
            panel.SetColumnSpan(results, 2);
            return panel;
        }

        private void AddColumn(string title, float weight, int minimumWidth)
        {
            results.Columns.Add(new DataGridViewTextBoxColumn
            {
                HeaderText = title, FillWeight = weight, MinimumWidth = minimumWidth,
                SortMode = DataGridViewColumnSortMode.NotSortable
            });
        }

        private async void Query(object sender, EventArgs args)
        {
            string domainText = domain.Text.Trim();
            string dnsText = server.Text.Trim();
            string name;
            IPAddress address = null;
            try { name = QueryInput.Domain(domainText); }
            catch (ArgumentException)
            {
                status.Text = "请输入有效的域名，例如 example.com。";
                domain.Focus();
                return;
            }
            if (dnsText.Length != 0)
            {
                try { address = QueryInput.Server(dnsText); }
                catch (ArgumentException)
                {
                    status.Text = "请输入有效的 DNS 服务器 IP 地址，或者留空。";
                    server.Focus();
                    return;
                }
                dnsText = address.ToString();
            }

            var types = recordType.SelectedIndex == 0
                ? new[] { DnsType.A, DnsType.AAAA } : new[] { (DnsType)recordType.SelectedItem };
            HistoryData updated = history.Data.Copy();
            HistoryStore.Remember(updated.Domains, domainText);
            if (address != null)
                HistoryStore.Remember(updated.Servers, dnsText);
            string saveError = SaveHistory(updated);
            if (saveError == null)
            {
                domain.Text = domainText;
                server.Text = dnsText;
                RefreshHistory();
            }

            string source = address == null ? "本机 DNS" : dnsText;
            resultTitle.Text = "查询结果  ·  " + domainText + "  ·  " + source;
            results.Rows.Clear();
            queryButton.Enabled = false;
            copyButton.Enabled = false;
            status.Text = "正在查询 " + string.Join("、", types) + "…";
            try
            {
                LookupResult[] answers = await Task.WhenAll(types.Select(type =>
                    Task.Run(() => DnsLookup.Query(name, address, type))));
                if (IsDisposed)
                    return;
                foreach (LookupRecord record in answers.SelectMany(answer => answer.Records)
                    .GroupBy(record => new { record.Name, record.Type, record.Value }).Select(group => group.First()))
                    results.Rows.Add(record.Name, record.Type, record.Value, record.Ttl);
                results.ClearSelection();
                copyButton.Enabled = results.Rows.Count > 0;
                status.Text = string.Join("     |     ", answers.Select(answer => answer.Summary));
            }
            catch (Exception error)
            {
                if (!IsDisposed)
                {
                    status.Text = "查询失败。";
                    ShowError("查询失败", error.Message);
                }
            }
            finally
            {
                if (!IsDisposed)
                {
                    queryButton.Enabled = true;
                    if (saveError != null)
                        ShowError("历史记录未保存", saveError);
                }
            }
        }

        private void CopyResults(object sender, EventArgs args)
        {
            var lines = new List<string> { "记录名称\t类型\t记录值\tTTL (秒)" };
            foreach (DataGridViewRow row in results.Rows)
                lines.Add(string.Join("\t", row.Cells.Cast<DataGridViewCell>().Select(cell => cell.Value)));
            try { Clipboard.SetText(string.Join(Environment.NewLine, lines)); }
            catch (System.Runtime.InteropServices.ExternalException error) { ShowError("复制失败", error.Message); }
        }

        private void ManageHistory(bool isDomain)
        {
            if (historyError != null)
            {
                ShowError("历史记录读取失败", historyError);
                return;
            }
            using (var dialog = new HistoryWindow(history, SaveHistory, isDomain))
            {
                if (dialog.ShowDialog(this) == DialogResult.OK)
                    (isDomain ? domain : server).Text = dialog.SelectedEntry;
            }
            RefreshHistory();
        }

        private string SaveHistory(HistoryData updated)
        {
            if (historyError != null)
                return historyError;
            try
            {
                history.Save(updated);
                return null;
            }
            catch (Exception error) { return error.Message; }
        }

        private void RefreshHistory()
        {
            ReplaceItems(domain, history.Data.Domains);
            ReplaceItems(server, history.Data.Servers);
        }

        private static void ReplaceItems(ComboBox input, List<string> items)
        {
            string text = input.Text;
            input.BeginUpdate();
            input.Items.Clear();
            input.Items.AddRange(items.ToArray());
            input.Text = text;
            input.EndUpdate();
        }

        private void ShowError(string caption, string message)
        {
            MessageBox.Show(this, message, caption, MessageBoxButtons.OK, MessageBoxIcon.Warning);
        }
    }

    internal static class Theme
    {
        internal static readonly Color Canvas = Color.FromArgb(239, 244, 249);
        internal static readonly Color Ink = Color.FromArgb(21, 42, 64);
        internal static readonly Color Muted = Color.FromArgb(74, 93, 112);
        internal static readonly Color Line = Color.FromArgb(218, 227, 237);
        private static readonly Color Accent = Color.FromArgb(23, 86, 151);
        internal static readonly Font BodyFont = new Font("Microsoft YaHei UI", 9);
        internal static readonly Font SectionFont = new Font("Microsoft YaHei UI", 11, FontStyle.Bold);

        internal static Button Button(string text, int width, bool primary)
        {
            var button = new Button
            {
                Text = text, Width = width, Height = 30, FlatStyle = FlatStyle.Flat,
                BackColor = primary ? Accent : Canvas, ForeColor = primary ? Color.White : Ink,
                UseVisualStyleBackColor = false
            };
            button.FlatAppearance.BorderColor = primary ? Accent : Line;
            button.FlatAppearance.MouseOverBackColor = primary ? Color.FromArgb(30, 101, 174) : Line;
            return button;
        }

        internal static Label Label(string text, int points, bool bold)
        {
            return new Label
            {
                Text = text, Font = points == 9 && !bold ? BodyFont :
                    new Font("Microsoft YaHei UI", points, bold ? FontStyle.Bold : FontStyle.Regular),
                TextAlign = ContentAlignment.MiddleLeft, ForeColor = Ink
            };
        }
    }
}
