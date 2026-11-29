using System;
using System.Collections.Generic;
using System.Drawing;
using System.Windows.Forms;

namespace DomainLookup
{
    internal sealed class HistoryWindow : Form
    {
        private readonly HistoryStore history;
        private readonly Func<HistoryData, string> save;
        private readonly bool isDomain;
        private readonly ListBox entries = new ListBox();
        private readonly TextBox entry = new TextBox();
        private readonly Label status = new Label();
        private readonly Button edit;
        private readonly Button delete;
        private readonly Button use;

        internal string SelectedEntry { get { return entries.SelectedItem as string; } }

        internal HistoryWindow(HistoryStore history, Func<HistoryData, string> save, bool isDomain)
        {
            SuspendLayout();
            this.history = history;
            this.save = save;
            this.isDomain = isDomain;
            Text = isDomain ? "管理域名记录" : "管理 DNS 记录";
            Font = Theme.BodyFont;
            AutoScaleDimensions = new SizeF(96, 96);
            AutoScaleMode = AutoScaleMode.Dpi;
            BackColor = Theme.Canvas;
            ClientSize = new Size(544, 385);
            MinimumSize = new Size(540, 320);
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            MaximizeBox = false;
            MinimizeBox = false;

            var layout = new TableLayoutPanel
            {
                Dock = DockStyle.Fill, ColumnCount = 1, RowCount = 6, Padding = new Padding(16, 10, 16, 10)
            };
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 32));
            layout.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 29));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 32));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 42));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 26));
            Controls.Add(layout);

            var label = Theme.Label(isDomain ? "已保存的域名" : "已保存的 DNS 服务器", 11, true);
            label.Dock = DockStyle.Fill;
            layout.Controls.Add(label, 0, 0);
            entries.Dock = DockStyle.Fill;
            entries.IntegralHeight = false;
            entries.HorizontalScrollbar = true;
            entries.AccessibleName = label.Text;
            layout.Controls.Add(entries, 0, 1);

            var entryLabel = Theme.Label(isDomain ? "域名" : "DNS 服务器 IP 地址", 9, false);
            entryLabel.Dock = DockStyle.Fill;
            layout.Controls.Add(entryLabel, 0, 2);
            entry.Dock = DockStyle.Fill;
            entry.MaxLength = isDomain ? 254 : 64;
            entry.AccessibleName = entryLabel.Text;
            layout.Controls.Add(entry, 0, 3);

            var buttons = new FlowLayoutPanel { Dock = DockStyle.Fill, WrapContents = false };
            var add = Theme.Button("添加", 72, false);
            edit = Theme.Button("保存修改", 90, false);
            delete = Theme.Button("删除", 72, false);
            use = Theme.Button("填入查询", 94, true);
            var close = Theme.Button("关闭", 72, false);
            add.Click += (sender, args) => SaveEntry(false);
            edit.Click += (sender, args) => SaveEntry(true);
            delete.Click += DeleteEntry;
            use.Click += (sender, args) => UseEntry();
            close.DialogResult = DialogResult.Cancel;
            CancelButton = close;
            buttons.Controls.AddRange(new Control[] { add, edit, delete, use, close });
            layout.Controls.Add(buttons, 0, 4);

            status.Dock = DockStyle.Fill;
            status.ForeColor = Theme.Muted;
            status.AutoEllipsis = true;
            layout.Controls.Add(status, 0, 5);
            entries.SelectedIndexChanged += (sender, args) => UpdateSelection();
            entries.DoubleClick += (sender, args) => UseEntry();
            RefreshEntries(-1);
            status.Text = entries.Items.Count == 0 ? "暂无记录，可在输入框中手动添加。" : "";
            ActiveControl = entry;
            ResumeLayout(true);
        }

        private List<string> GetEntries(HistoryData data)
        {
            return isDomain ? data.Domains : data.Servers;
        }

        private void RefreshEntries(int selectedIndex)
        {
            entries.BeginUpdate();
            entries.Items.Clear();
            entries.Items.AddRange(GetEntries(history.Data).ToArray());
            entries.SelectedIndex = selectedIndex;
            entries.EndUpdate();
            UpdateSelection();
        }

        private void UpdateSelection()
        {
            string selected = SelectedEntry;
            entry.Text = selected ?? "";
            edit.Enabled = delete.Enabled = use.Enabled = selected != null;
        }

        private void SaveEntry(bool changeExisting)
        {
            string value = entry.Text.Trim();
            try
            {
                if (isDomain)
                    QueryInput.Domain(value);
                else
                    value = QueryInput.Server(value).ToString();
            }
            catch (ArgumentException)
            {
                status.Text = isDomain ? "请输入有效的域名。" : "请输入有效的 IPv4 或 IPv6 地址。";
                entry.Focus();
                return;
            }

            HistoryData updated = history.Data.Copy();
            List<string> values = GetEntries(updated);
            int index = changeExisting ? entries.SelectedIndex : -1;
            int existing = values.FindIndex(item => string.Equals(item, value, StringComparison.OrdinalIgnoreCase));
            if (existing >= 0 && existing != index)
            {
                status.Text = "该记录已存在。";
                return;
            }
            if (changeExisting)
                values[index] = value;
            else
            {
                values.Insert(0, value);
                index = 0;
            }
            SaveChanges(updated, index, changeExisting ? "修改已保存。" : "记录已添加。");
        }

        private void DeleteEntry(object sender, EventArgs args)
        {
            int index = entries.SelectedIndex;
            HistoryData updated = history.Data.Copy();
            List<string> values = GetEntries(updated);
            values.RemoveAt(index);
            SaveChanges(updated, Math.Min(index, values.Count - 1), "记录已删除。");
        }

        private void SaveChanges(HistoryData updated, int selectedIndex, string message)
        {
            string error = save(updated);
            if (error != null)
            {
                MessageBox.Show(this, error, "历史记录未保存", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }
            RefreshEntries(selectedIndex);
            status.Text = message;
        }

        private void UseEntry()
        {
            if (SelectedEntry != null)
                DialogResult = DialogResult.OK;
        }
    }
}
