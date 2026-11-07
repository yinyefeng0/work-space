# Linux 认证与 Git、GitHub 的关系

## 1. Git 和 GitHub 是同一个东西吗？

两者不同。Git 是版本控制工具，负责记录文件历史、创建分支、合并修改；GitHub 是基于 Git 的代码托管与协作平台，提供远程仓库、代码评审、问题跟踪等功能。

| 对比 | Git | GitHub |
| --- | --- | --- |
| 本质 | 安装在电脑或服务器上的版本控制工具 | 提供仓库托管与协作服务的平台 |
| 典型操作 | `add`、`commit`、`branch`、`merge` | 创建远程仓库、发起 Pull Request、在线评审 |
| 是否需要网络 | 本地提交和查看已有历史不需要 | 访问在线服务需要网络 |
| 是否需要 GitHub 账号 | 不需要 | 个人托管、推送及参与协作通常需要 |

例如维护 `test_dnsmasq_memleak.sh`：先用 Git 在本机记录每次修改，需要共享时，再将提交推送到 GitHub。远程也可以选 GitLab 或企业 Git 服务器。只在本机使用 Git，也能完整管理版本。

概念依据：[GitHub 官方对 Git 与 GitHub 的说明](https://docs.github.com/en/get-started/start-your-journey/what-is-github)。

## 2. Linux 上的“Git 登录”指什么？

Git 没有统一的 `git login` 命令。平时说的登录，通常是访问远程仓库时，由 GitHub、GitLab 或企业服务器验证你的身份。

```bash
git config --global user.name "你的姓名"
git config --global user.email "你的邮箱"
```

这两条设置提交记录中的作者信息，不能完成远程认证。即使填写 GitHub 的姓名和邮箱，也不会因此登录 GitHub。参见 [Git 配置说明](https://git-scm.com/docs/git-config)。

常见认证方式：SSH 密钥，或 HTTPS 配合平台支持的令牌、凭据助手。下面以 GitHub.com 为例；公司平台应使用它提供的实际地址和认证规则。

## 3. 方式一：SSH 密钥

以下命令在 Linux 的 Bash 中运行。先确认 Git 和 OpenSSH 客户端可用：

```bash
git --version
ssh -V
ls -la ~/.ssh
```

如果没有 `~/.ssh` 目录，最后一条报不存在是正常的。若已有合适的密钥，可复用它；不要覆盖已有私钥。

### 3.1 没有合适密钥时，生成一对

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

将邮箱替换为自己的邮箱，它在这里是密钥备注。保存位置可接受默认值 `~/.ssh/id_ed25519`；若该文件已存在，选择另一个文件名，不要确认覆盖。建议设置密钥口令。

使用默认文件名时，加载密钥并显示公钥：

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub
```

自定义文件名时，相应替换路径。`ssh-add` 会要求输入前面设置的密钥口令；新会话是否需要重新加载取决于系统的 agent 配置。密钥生成及 agent 说明见 [GitHub 官方指南](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent?platform=linux)。

### 3.2 把公钥添加到平台

登录 GitHub 网页，在账号设置的 **SSH and GPG keys** 中新增用于认证的 SSH key，粘贴上一步 `.pub` 文件的完整内容。

`.pub` 是可提交给平台的公钥；不带 `.pub` 的文件是私钥，应留在本机。GitLab 中也有 SSH Keys 设置，参见 [GitLab SSH 指南](https://docs.gitlab.com/user/ssh/)。

### 3.3 测试连接

```bash
ssh -T git@github.com
```

首次连接时，将显示的主机指纹与 [GitHub 官方公布的指纹](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) 核对，一致后再输入 `yes`。

看到问候中包含自己的用户名，并提示认证成功，即表示通过。GitHub 不提供交互式 Shell，因此成功消息中出现不提供 Shell 的提示是正常的；此测试成功时退出码也可能为 1。见 [GitHub SSH 测试说明](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)。

GitLab.com 的常见测试命令为 `ssh -T git@gitlab.com`。公司服务器的主机、用户和端口以平台的 SSH 克隆地址为准，不一定与网页地址完全相同。

### 3.4 Git 仓库必须使用 SSH 地址

新项目从平台复制 SSH 克隆地址，例如：

```bash
git clone git@github.com:OWNER/REPO.git
```

`OWNER/REPO` 替换为实际仓库。已有本地仓库时，进入该仓库检查；确认需要转换协议再修改：

```bash
git remote -v
git remote set-url origin git@github.com:OWNER/REPO.git
git ls-remote origin
```

`ls-remote` 是只读访问，可检查仓库可读性；空仓库可能无引用输出。SSH 账号认证成功不代表有任意仓库的读取或推送权限。参考 [git-remote](https://git-scm.com/docs/git-remote) 和 [git-ls-remote](https://git-scm.com/docs/git-ls-remote)。

## 4. 方式二：HTTPS + 个人访问令牌

以 GitHub 为例，在网页账号设置中创建个人访问令牌（Personal access token，PAT），选择所需仓库及最小权限。读取内容与推送修改需要的权限不同；组织也可能要求审批或额外授权。

使用 HTTPS 克隆：

```bash
git clone https://github.com/OWNER/REPO.git
```

在终端要求凭据时输入：

```text
Username: 你的 GitHub 用户名
Password: 你的个人访问令牌
```

密码提示处通常不回显字符。GitHub 的 Git HTTPS 认证使用令牌等受支持方式，不使用网页账号密码；若已配置凭据助手，也可能通过助手完成认证。不要把令牌直接拼入 URL 或命令，避免留下命令历史和配置记录。详见 [GitHub 个人访问令牌说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)。

GitLab 也支持 PAT 进行 HTTPS 认证；公司服务是否允许密码、令牌或单点登录，按平台配置处理。见 [GitLab 令牌说明](https://docs.gitlab.com/user/profile/personal_access_tokens/)。

### 减少重复输入

先检查已有凭据助手配置：

```bash
git config --show-origin --get-all credential.helper
```

没有助手时可配置短期内存缓存，例如一小时：

```bash
git config --global credential.helper 'cache --timeout=3600'
```

缓存到期后需要重新输入，不是永久登录。需要长期保存时，可以按系统环境配置 libsecret、Git Credential Manager 等凭据助手。`credential.helper store` 会将凭据以明文方式保存到磁盘，选择前应了解其影响。参考 [Git 凭据助手](https://git-scm.com/docs/gitcredentials)、[内存缓存](https://git-scm.com/docs/git-credential-cache) 和 [磁盘存储](https://git-scm.com/docs/git-credential-store)。

## 5. 常见情况

| 现象 | 检查方向 |
| --- | --- |
| 配置了姓名邮箱，仍要求认证 | 作者信息和远程认证是两件事 |
| SSH 测试成功，pull 仍问 HTTPS 密码 | 用 `git remote -v` 检查仓库是否仍使用 HTTPS |
| `Permission denied (publickey)` | 核对公钥所属账号、已加载私钥、主机及 SSH 用户 |
| 提示输入 `Enter passphrase for key` | 要求的是本机私钥口令 |
| SSH 提示输入 `git@主机` 的密码 | 可能未使用正确密钥或连接地址不符，先核对平台说明 |
| 能认证但提示仓库不存在 | 检查仓库路径和账号访问权限，私有仓库也可能这样提示 |
| 能拉取，不能推送 | 检查写权限、令牌权限以及分支保护规则 |
| HTTPS 令牌无效 | 核对过期时间、撤销状态、仓库范围及组织授权 |

本文为操作指南，未连接或修改任何 Linux 主机、平台账号、密钥或远程仓库。
