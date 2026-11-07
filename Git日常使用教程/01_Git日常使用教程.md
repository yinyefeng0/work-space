# Git 日常使用教程

适用环境：Windows PowerShell；Git 示例使用 `switch`、`restore` 等现代命令。建议安装官方提供的当前稳定版本。文中的仓库、分支和提交 ID 为示例。

## 1. 安装与首次配置

### 1.1 检查安装

```powershell
git --version
Get-Command git
```

能看到版本号和命令路径即可继续。若提示无法识别 `git`，从 [Git 官方 Windows 安装入口](https://git-scm.com/downloads/win) 安装 Git for Windows，选择允许在命令行中使用 Git 的 PATH 选项。安装后重新打开 PowerShell；VS Code 集成终端仍无法识别时，重启 VS Code 后再检查。若已安装，核对其安装目录中的 `cmd` 路径是否加入 PATH。

### 1.2 设置提交身份

把下面的示例值替换为自己的姓名和邮箱：

```powershell
git config --global user.name "YOUR_NAME"
git config --global user.email "YOUR_EMAIL"
git config --global --get user.name
git config --global --get user.email
```

`--global` 对当前系统用户生效；仅为某个项目设置身份时，在该仓库中去掉 `--global`。姓名和邮箱用于提交记录，不能代替远程平台的登录凭据。

可选：中文路径被显示为转义字符时，设置：

```powershell
git config --global core.quotePath false
```

这影响路径显示，文件内容编码仍由编辑器管理。配置说明见 [git-config](https://git-scm.com/docs/git-config)。

## 2. 先理解四个位置

| 位置 | 含义 | 常用命令 |
| --- | --- | --- |
| 工作区 | 当前能看到、编辑的项目文件 | 编辑器、`git diff` |
| 暂存区 | 下一次提交准备包含的内容 | `git add`、`git diff --staged` |
| 本地仓库 | 本机已经提交的版本历史 | `git commit`、`git log` |
| 远程仓库 | 托管服务器上的仓库 | `git fetch`、`git pull`、`git push` |

日常流转：编辑文件 → `add` 选择内容 → `commit` 保存本地版本 → `push` 上传提交。

`commit` 可以离线完成；它不会自动上传。`add` 暂存的是执行当时的内容，之后继续修改同一文件，需要再次 `add` 才会包含新改动。基础概念与操作见 [Git 官方入门教程](https://git-scm.com/docs/gittutorial)。

## 3. 开始管理项目：两种方式选一种

### 3.1 已有远程项目：克隆

从项目平台复制真实克隆地址，在准备存放项目的父目录执行：

```powershell
git clone "https://example.com/team/test-project.git" test-project
Set-Location .\test-project
git status
git remote -v
```

`clone` 会创建本地目录、下载仓库历史、检出默认分支，并通常配置名为 `origin` 的远程。不需要再执行 `git init`。详见 [git-clone](https://git-scm.com/docs/git-clone)。

### 3.2 本地新项目：初始化

下面创建一个独立示例项目。实际使用时也可以进入已有项目目录，但应先确认要管理的目录范围。

```powershell
New-Item -ItemType Directory -Path .\my-test-project
Set-Location .\my-test-project
git init -b main
```

先创建 `.gitignore`，再选择需要提交的文件。例如项目已有 `README.md` 和 `scripts` 目录时：

```powershell
git status
git add -- README.md scripts
git diff --staged
git commit -m "初始化测试项目"
```

不存在的路径会报错，应按实际文件替换。初始化仅创建本地仓库，首次提交后才有可查看的提交历史。详见 [git-init](https://git-scm.com/docs/git-init)。

## 4. 最常用的查看和提交操作

### 4.1 先看状态，再看差异

```powershell
git status
git status -sb
git diff
git diff --staged
git diff HEAD
```

`git diff` 比较工作区与暂存区，`--staged` 比较暂存区与最近提交，`git diff HEAD` 查看已跟踪文件相对最近提交的总体变化。新建且未跟踪的文件内容不会直接出现在普通 `git diff` 中。

`git status --short` 中，第一列表示暂存区状态，第二列表示工作区状态：

| 示例 | 含义 |
| --- | --- |
| `?? notes.md` | 新文件，尚未跟踪 |
| ` M notes.md` | 已跟踪文件在工作区修改，尚未暂存 |
| `M  notes.md` | 修改已暂存 |
| `MM notes.md` | 已暂存后又修改，两个位置都有变化 |
| `A  notes.md` | 新文件已暂存 |
| ` D notes.md` | 工作区删除，删除尚未暂存 |

详见 [git-status](https://git-scm.com/docs/git-status) 和 [git-diff](https://git-scm.com/docs/git-diff)。

### 4.2 选择内容并提交

假设仓库内有一个测试脚本：

```powershell
git diff -- scripts/test_dnsmasq_memleak.sh
git add -- scripts/test_dnsmasq_memleak.sh
git diff --staged
git commit -m "修复内存泄漏测试脚本的采样间隔"
git status
```

`git add -A` 会暂存整个仓库中的新增、修改和删除，使用前应检查状态。`git add -p` 可以分块选择文本修改。一条提交尽量对应一个明确目的，例如“新增压力场景”或“修正结果判定”，便于复查和回退。

详见 [git-add](https://git-scm.com/docs/git-add) 和 [git-commit](https://git-scm.com/docs/git-commit)。

### 4.3 查询历史

```powershell
git log --oneline -10
git log --graph --oneline --decorate --all
git log --oneline -- scripts/test_dnsmasq_memleak.sh
git show abc1234
git diff abc1234 HEAD -- scripts/test_dnsmasq_memleak.sh
```

提交 ID 从 `git log` 输出复制。进入分页显示后按 `q` 退出。详见 [git-log](https://git-scm.com/docs/git-log)。

## 5. 分支：一项任务一个分支

团队开发时，先让本地主分支更新，再创建任务分支。以下同步命令要求已经配置远程且工作区干净：

```powershell
git switch main
git pull --ff-only origin main
git switch -c feature/dnsmasq-memleak
```

纯本地项目跳过 `pull`。随后编辑、验证、提交；首次上传当前分支：

```powershell
git push -u origin feature/dnsmasq-memleak
```

`-u` 建立上游关系，之后通常可以直接 `git push`。查看分支及跟踪状态：

```powershell
git branch
git branch -a
git branch -vv
```

远程已有分支，本地尚未创建时：

```powershell
git fetch origin
git switch --track origin/feature/dnsmasq-memleak
```

协作项目通常在平台发起 PR/MR，审核后合并。若是允许本地合并的个人项目：

```powershell
git switch main
git merge feature/dnsmasq-memleak
git branch -d feature/dnsmasq-memleak
```

只有确认任务成果已合入目标分支后再清理分支。`-d` 可能因未合并而拒绝删除；先核对历史。详见 [git-switch](https://git-scm.com/docs/git-switch)、[git-branch](https://git-scm.com/docs/git-branch) 和 [git-merge](https://git-scm.com/docs/git-merge)。

## 6. 远程同步与团队协作

### 6.1 给本地项目添加远程

先在 GitHub、GitLab 或企业平台创建仓库。已有本地历史时，远程建为空仓库可以避免额外的独立初始历史。替换实际 URL 后执行：

```powershell
git remote add origin "https://example.com/team/my-test-project.git"
git remote -v
git push -u origin main
```

若提示 `remote origin already exists`，先检查 `git remote -v`；确认需要修改时使用 `git remote set-url origin "真实URL"`。HTTPS 或 SSH 的认证方式按平台及组织要求配置。详见 [git-remote](https://git-scm.com/docs/git-remote)。

### 6.2 fetch、pull、push 的区别

| 命令 | 做什么 |
| --- | --- |
| `git fetch origin` | 下载更新并更新远程跟踪引用，当前分支和工作区不自动合并 |
| `git pull --ff-only` | 获取更新并仅允许快进，出现分叉时停止 |
| `git push` | 将本地提交推送到远程，受权限和远程规则限制 |

想先查看别人改了什么，可以执行：

```powershell
git fetch origin
git log --oneline HEAD..origin/main
git diff HEAD origin/main
```

上面的 `diff` 比较两个版本的最终内容。合并前仍需确认当前分支及工作区状态。详见 [git-fetch](https://git-scm.com/docs/git-fetch) 和 [git-pull](https://git-scm.com/docs/git-pull)。

### 6.3 pull 不能快进，或 push 被拒绝

先提交当前改动或使用第 8 节的 stash。对已设置上游的当前分支，查看分叉情况：

```powershell
git fetch origin
git status -sb
git log --graph --oneline --decorate -15
```

如果本地与上游各有新提交，可按团队规则选择一种方式：

- 合并方式：`git merge '@{u}'`，保留已有提交，分叉时通常新增合并提交。
- 变基方式：仅对允许改写的个人提交使用 `git rebase '@{u}'`，将本地提交重新放到上游之后，提交 ID 会改变。

`@{u}` 表示当前分支上游，PowerShell 中加引号；未设置上游时，先通过 `git branch -vv` 核对，再使用明确的远程分支名。处理完冲突、完成验证后再 `git push`。共享分支的历史改写须遵循团队约定。

若推送失败来自权限、受保护分支或认证，应解决相应问题；强制推送不能作为通用处理方法。详见 [git-rebase](https://git-scm.com/docs/git-rebase) 和 [git-push](https://git-scm.com/docs/git-push)。

## 7. 解决冲突

以 `git merge` 出现冲突为例：

1. 执行 `git status`，找出冲突文件。
2. 打开文件，结合双方意图编辑最终内容。
3. 删除冲突标记，保存，运行与修改有关的检查或测试。
4. `git add -- 冲突文件路径`，然后 `git merge --continue`。
5. 执行 `git status` 和 `git log --oneline -5` 确认完成。

常见标记如下，实际也可能出现额外的基线区段：

```text
<<<<<<< HEAD
当前一侧的内容
=======
另一侧的内容
>>>>>>> feature/example
```

不确定怎么合并时，可以在原工作区干净的前提下用 `git merge --abort` 中止本次合并。带着未提交改动开始合并时，中止不保证能完整重建先前状态，因此先保存工作。

变基冲突解决后使用 `git add -- 文件路径`、`git rebase --continue`；中止用 `git rebase --abort`。合并和变基时“当前/传入”的含义可能不同，应根据实际代码判断。详见 [git-merge](https://git-scm.com/docs/git-merge) 和 [git-rebase](https://git-scm.com/docs/git-rebase)。

## 8. 临时切换任务：stash

当前任务未做完，需要处理其他任务时，可在已有提交的仓库中暂存现场：

```powershell
git stash push -u -m "内存泄漏脚本开发中"
git stash list
git status
```

`-u` 包含未跟踪文件，不包含被忽略文件。完成其他工作后切回原分支，先恢复，再确认是否删除暂存记录：

```powershell
git stash apply 'stash@{0}'
git status
```

确认恢复完整后才执行 `git stash drop 'stash@{0}'`。`apply` 保留记录；`pop` 成功时会移除记录。恢复也可能冲突，冲突未处理完成前保留 stash。默认恢复不保证还原原来的暂存选择，需要时了解 `--index`。stash 是本机临时存放，长期成果应形成提交。详见 [git-stash](https://git-scm.com/docs/git-stash)。

## 9. 撤销与恢复：先判断当前阶段

### 9.1 只是 add 错了，保留编辑内容

```powershell
git restore --staged -- notes.md
```

撤销该路径的暂存，工作区保留。以下示例默认仓库已有提交；全新仓库首次提交前的状态处理有所不同。

### 9.2 丢弃某个文件尚未暂存的改动

**此操作会覆盖工作区内容。先用 `git diff -- notes.md` 检查，需要保留时先复制备份。**

```powershell
git restore -- notes.md
```

默认从暂存区恢复；已经暂存的内容不会因此被撤销。未被 Git 保存的编辑通常不能靠 Git 恢复。详见 [git-restore](https://git-scm.com/docs/git-restore)。

### 9.3 修改最近一次提交说明

仅对尚未推送、允许改写的个人提交使用：

```powershell
git status
git commit --amend -m "修正后的提交说明"
```

如果暂存区还有内容，`--amend` 也会把这些内容加入提交。只想修改说明时，先确认没有额外暂存内容。修改后提交 ID 会改变。详见 [git-commit](https://git-scm.com/docs/git-commit)。

### 9.4 撤回最近一次本地提交，但保留内容

仅适用于最近提交尚未共享、并且存在父提交的情况。先确保没有其他未提交修改，再执行：

```powershell
git branch backup/before-reset
git reset --soft HEAD~1
git status
```

备份分支名须尚未存在。`--soft` 将当前分支退回父提交，暂存区和工作区保留；可重新组织并提交。备份分支保护原提交，不保护其他未提交内容。详见 [git-reset](https://git-scm.com/docs/git-reset)。

### 9.5 已推送的普通提交：用 revert

先保证工作区干净，将 ID 替换为目标普通提交：

```powershell
git revert --no-edit abc1234
git push
```

它新增一个反向提交，保留原历史。若发生冲突，解决后暂存并执行 `git revert --continue`；中止用 `git revert --abort`。合并提交的撤销需要额外判断主线，此示例不适用。详见 [git-revert](https://git-scm.com/docs/git-revert)。

### 9.6 找回误移走的提交

```powershell
git reflog -15
git branch rescue/lost-work abc1234
```

从 reflog 找到目标 ID 后，创建救援分支再检查。reflog 是本地记录，有保留期限，无法保证恢复未提交内容。详见 [git-reflog](https://git-scm.com/docs/git-reflog)。

`reset --hard` 会覆盖已跟踪文件的本地改动，某些挡住检出的未跟踪文件也可能被删除；`clean -fd` 删除未跟踪文件和目录。日常先考虑上述按阶段恢复方法。若准备清理未跟踪文件，先用 `git clean -nd` 预览清单。详见 [git-clean](https://git-scm.com/docs/git-clean)。

## 10. 忽略文件与 Shell 脚本换行

### 10.1 .gitignore

在仓库根目录创建 `.gitignore`，以下是测试项目示例，按需要调整：

```gitignore
# 自动生成的日志与临时结果
*.log
/tmp/
/test-results/

# 本机配置与凭据
.env
.env.local
*.pem

# Python 缓存
__pycache__/
*.pyc
```

应保留的测试基线、用例和预期结果不要放入忽略目录。`.gitignore` 只影响未跟踪文件，不会自动停止跟踪已经提交的文件。

若 `local-config.ini` 已被跟踪，希望保留本机文件但从后续版本移除：先把路径加入 `.gitignore`，再执行：

```powershell
git rm --cached -- local-config.ini
git add -- .gitignore
git diff --staged
git commit -m "停止跟踪本机配置"
```

历史中的旧版本仍存在；若曾提交真实凭据，还应撤销或轮换凭据。检查某路径为何被忽略可用 `git check-ignore -v -- 文件路径`。详见 [gitignore](https://git-scm.com/docs/gitignore) 和 [git-rm](https://git-scm.com/docs/git-rm)。

### 10.2 Shell 脚本采用 LF

Windows 编辑、Linux 执行的 `.sh` 脚本，建议在仓库根目录的 `.gitattributes` 中声明：

```gitattributes
*.sh text eol=lf
```

编辑器也应将脚本保存为 LF。已有脚本需要规范化时，在工作区干净的前提下执行下面的命令，逐一审查暂存差异后再提交：

```powershell
git add -- .gitattributes
git add --renormalize -- '*.sh'
git diff --staged
```

规范化会更新暂存内容，不保证立即改写当前工作区文件；当前脚本换行仍需在编辑器确认。详见 [gitattributes](https://git-scm.com/docs/gitattributes)。

## 11. VS Code 中的对应操作

打开正确的项目文件夹，进入“源代码管理”面板：点击文件查看差异，点击加号暂存，输入说明后提交。点击状态栏分支名可切换或新建分支。执行拉取、推送或同步前，先确认当前分支和上游。

界面操作同样遵循“工作区 → 暂存区 → 本地提交 → 远程”的流程。遇到失败时，记录完整错误，在终端先执行 `git status`、`git branch -vv` 和 `git remote -v`，再对应下表处理。

## 12. 常见问题

| 提示或现象 | 处理方法 |
| --- | --- |
| `not a git repository` | 用 `Get-Location` 确认位置，进入含 `.git` 的项目；不要随意在父目录初始化 |
| `Author identity unknown` | 设置 `user.name` 和 `user.email` 后重新提交 |
| `nothing to commit` | 查看状态：可能未保存文件、未暂存、文件被忽略，或没有实际变化 |
| `pathspec ... did not match` | 核对路径、大小写和分支名；远程分支先 fetch 再查看 |
| `Your local changes ... would be overwritten` | 先提交或 stash 保存现场，再切换或合并 |
| `no upstream branch` | 首次推送使用 `git push -u origin 当前分支名` |
| `non-fast-forward` / `fetch first` | 按第 6.3 节获取并整合远程更新后再推送 |
| `Authentication failed` / `Permission denied (publickey)` | 核对 URL、账号权限、平台令牌或 SSH 公钥配置 |
| `src refspec main does not match any` | 检查是否已有提交，以及实际分支名是否为 main |
| `.gitignore` 不生效 | 检查文件是否已跟踪、规则路径及规则顺序 |
| 修改后差异几乎覆盖整份脚本 | 检查 LF/CRLF 或编码是否被批量改变 |

日常开始任务前看状态和同步情况，提交前检查暂存差异并完成相关验证，结束时确认提交已推送到预期分支。完整命令入口见 [Git 官方参考手册](https://git-scm.com/docs)。
