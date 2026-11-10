# -*- coding: utf-8 -*-
"""Offline deployment checks. Never prints credential values or contacts CAS."""
import os
import struct
import sys
from pathlib import Path


def main():
    print('Python {}（{} 位）'.format(sys.version.split()[0], struct.calcsize('P') * 8))
    if sys.version_info < (3, 7):
        print('需要 Python 3.7 或以上版本。')
        return 1
    if os.name != 'nt':
        print('此部署包需要 Windows，登录会话使用 Windows DPAPI 加密。')
        return 1
    root = Path(__file__).resolve().parent
    try:
        import web_login_upload as app
    except (ImportError, SyntaxError):
        print('程序文件缺失或无法加载，请重新完整解压部署包。')
        return 1
    try:
        config = app.read_config(root)
        jobs = app.sync_jobs(config)
    except (OSError, ValueError, KeyError, TypeError, app.SyncError):
        print('配置文件格式或任务设置不正确，请检查 config.json；未输出任何配置值。')
        return 1
    print('配置：已加载；启用的同步任务 {} 组。'.format(sum(job['Enabled'] for job in jobs)))
    print('保存的账号密码：' + ('已配置' if config.get('Username') and config.get('Password') else '未配置'))
    print('TOTP 自动生成：' + ('已配置' if config.get('TotpSecret') else '未配置'))
    print('同步基线：' + ('已携带' if (root / '.runtime' / 'web-state.json').exists() else '暂无，将按首次方式初始化'))
    unavailable = 0
    for index, job in enumerate(jobs, 1):
        if not job['Enabled']:
            continue
        print('任务 {} 上传方式：{}；静默等待 {} 秒。'.format(index, '整个目录 ZIP' if job['UploadAsZip'] else '逐文件', job['QuietSeconds']))
        try:
            available = Path(job['SourcePath']).is_dir()
        except OSError:
            available = False
        print('任务 {} 本地目录：{}'.format(index, '可访问' if available else '不可访问，请在菜单 10 调整路径或检查共享权限'))
        unavailable += not available
    print('检查未登录、未上传文件。请在菜单 2 验证公司网盘连接和认证。')
    return 1 if unavailable else 0


if __name__ == '__main__':
    sys.exit(main())
