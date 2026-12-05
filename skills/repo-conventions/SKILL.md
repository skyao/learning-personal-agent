---
name: repo-conventions
description: Personal Agent 学习笔记仓库的通用约定：git 提交与推送、路径写法、本机 shell 的坑。收集、翻译、分析各阶段都适用；开始任何一项工作前读一遍，并先 git pull 与远端同步。由用户的本地记忆整理而来（2026-11-14），随仓库保存，换机器、换用户也能看到。
---

# 仓库通用约定

收集（`skills/collect-sources/`）、分析（`skills/analyze/`）等 skill 只写各自阶段的流程；几个阶段都会遇到的约定写在这里。新发现的通用经验也写在这里，不写进某台机器的本地记忆：用户会在不同机器上、用不同用户操作这个仓库，本地记忆换环境后就没有了（用户 2026-11-14 决定）。

## 开工前先同步远端

- **每次开始工作前先 `git pull --ff-only`，让本地 `main` 与远端一致，再读 `progress.md`、跑 `inventory.py --new` 或收集脚本。** 别的会话可能已经在远端做完了同一件事，本地落后时，`--new` 和进度表看到的都是旧状态。
- `git pull --ff-only` 失败时不要硬拉，先停下来看原因：
  - 本地有未推送的提交（`git log --oneline @{u}..HEAD` 不为空），说明本地与远端分叉了。用 `git log --oneline HEAD..@{u}` 看远端多了什么，告诉用户，不替别的会话 rebase、merge 或推送它们的提交。
  - 工作目录里有别的会话未提交的改动时，不 stash，改用下面「提交与推送」里的临时 worktree 做法，从 `origin/main` 开工。
- 依据：2026-12-05 grok-bot 增量时，本地 `main` 比远端落后，`--new` 列出 17 篇，实际上另一个会话当天 01:49 已经推送了这 23 篇的增量（`1ec342f`）。整轮提取、改页都白做了，最后丢弃。本地 `main` 上还有别的会话未推送的 today、autopilot 增量，远端对这两个产品也已各有一轮（用户 2026-12-05 要求加这一条）。

## 提交与推送

- 直接在 `main` 上提交、推送（这个仓库的习惯）。提交信息用「阶段: 内容」格式，如 `collect: muse 5 篇`、`analysis: workbuddy 总览与 11 个主题`、`sources: …（某某分析中发现）`、`analyze: progress.md 记入…`。资料页的修改与分析页、进度文件分开提交。
- **推送被拒时先 fetch 再 rebase。** 常有多个会话同时往 `main` 推送（例如一个会话在分析，另一个在收集）。推送被拒（non-fast-forward）时：
  1. `git fetch`，用 `git log --oneline HEAD..@{u}` 和 `git diff --stat HEAD...@{u}` 看远端多了什么；
  2. 确认远端改动与本次改动的文件不重叠后，`git rebase @{u}` 再推送；不用 merge，不用 force；有重叠时停下来告诉用户；
  3. 分析阶段 rebase 之后，重新运行 `inventory.py product <product> --new`：远端新收的 industry 资料可能涉及正在分析的产品。
  4. 报告里告诉用户远端有并行提交。
- **工作目录里有别的会话未提交的改动时，不 stash、不 rebase，改用临时 worktree。** 几个会话可能共用同一个仓库目录：`git rebase` 会因对方未提交的文件拒绝执行，stash 又会打断对方。做法：先 `git branch <暂存分支> HEAD` 保住自己的提交，再 `git reset --keep HEAD~N` 把 `main` 退回对方开工时的提交（`--keep` 只动自己的文件，碰到有本地改动的文件会中止），免得对方提交时把自己未 rebase 的提交一起推上去；然后 `git worktree add -b <分支> <临时目录>/wt origin/main`，在里面 cherry-pick、解决冲突、继续工作，最后 `git push origin HEAD:main`。worktree 里构建要补两个链接：`ln -s <仓库>/node_modules node_modules`，以及在 worktree 的上一级建 `docsy` 指向仓库旁边的 `../docsy`（`go.work` 用相对路径引用它，否则报 `cannot load module ../docsy`）（2026-12-04 Gemini Spark 分析时，另一个会话正在同一目录写 WorkBuddy 页面）。
- **共用工作目录时只提交自己的路径，等对方推送别用提交哈希判断。** `git add` 写具体路径，不用 `git add -A`、`git commit -a`，否则会把对方未提交的页面一起提交。等对方推送完再开工时，后台等待的条件写成「工作区干净、`git rev-list --count origin/main..HEAD` 为 0、远端有某条提交信息」，不要写「某个哈希已进入 origin/main」：对方推送前会 rebase，本地未推送的提交哈希随之改变，按哈希等永远等不到（2026-12-04 Grok Bot 分析中遇到）。

  依据：2026-11-13 WorkBuddy 分析提交时推送被拒，原因是远端多了另一个会话的 Muse 收集提交；按上面的做法 rebase 后推送成功，`--new` 仍为 0 篇。

- **丢弃自己的提交时用 `git reset --keep`，不用 `--hard`；重置前先看 `git status --short` 和 `git log --oneline @{u}..HEAD`。** 共用目录里，fetch 之后到重置之前，别的会话可能已经在 `main` 上提交、在工作目录里改了文件；`--hard` 会把这些一起冲掉，未暂存的改动无法从 git 找回。只有确认 `@{u}..HEAD` 全是自己的提交、`status` 里没有别人的文件时才重置（2026-12-05 Autopilot 增量与远端重复，用户决定丢弃本地版本；`reset --hard` 冲掉了另一会话刚提交的 2 个 today 提交（已从 reflog 救回到 `rescue/` 分支）和未提交的 grok-bot 分析页改动）。
- **开工前先 fetch，看远端是不是已有同一产品的提交。** 同一天可能有几个会话做同一个产品的增量更新；开工前 `git fetch` 后 `git log --oneline HEAD..@{u} | grep <product>`，有就停下告诉用户（同日 Autopilot、today、grok-bot 都被重复做了一遍）。

## 路径

- 不在 skill、任务说明、脚本里写死 home 路径（如 `/home/sky`、`/home/claude`）。写 `$HOME/...` 或相对仓库根目录的路径；Python 脚本里用 `os.path.expanduser("~")`，或者从脚本自身位置推出仓库根目录（用户 2026-11-14 决定，此前 home 路径变动导致子 agent 读错目录）。
- 临时文件放会话的临时目录（scratchpad），不放进仓库。并行的子 agent 共用同一个临时目录，文件名要带上区分用的前缀。

## 构建

- **`npm run build` 报 `binary with name "npx" not found` 时，先看 `node_modules/` 在不在。** 这个报错来自 Hugo 的 PostCSS 管道：本仓库的 `postcss-cli` 是 devDependency，`node_modules/.bin` 里没有时就退到用 `npx` 装，找不到就报这句，与 npx 本身是否可用无关。在仓库根目录跑 `npm install`（几十秒）后重跑即可，`node_modules/` 不进仓库（2026-11-28 批量翻译后校验时遇到）。

## 本机 shell 的坑

- **临时函数别用一两个字母的名字。** 用户的 zsh profile 把 `g` 等短名字定义成了别名，写 `g(){ ...; }` 会报 `defining function based on alias 'g'` 和 `parse error near '()'`，整条命令都不执行。用 `chk`、`vrf` 这类名字（2026-11-13 WorkBuddy 分析中遇到）。
- **`grep` 是 ugrep。** 带长上下文的中文正则会超出复杂度限制；核对用 `/usr/bin/grep` 或 Python（2026-11-12 Muse 分析中遇到）。
- **zsh 里单独的 `=` 开头的词会被展开。** `echo ===` 报 `=== not found`，整条命令中止（zsh 把 `=word` 当成命令路径展开）。分隔线写 `echo ---` 或加引号 `echo '==='`（2026-11-14 Poke 分析中遇到）。
- **变量别叫 `path`。** zsh 的 `path` 数组和 `PATH` 是绑在一起的，在函数或命令里写 `path=...` 会把 `PATH` 换掉，之后的 `mkdir`、`ls` 全部报 `command not found`。同理不用 `cdpath`、`fpath`、`manpath`。用 `pth`、`url_path` 这类名字（2026-11-28 WorkBuddy 收集中遇到）。
- 这几条取决于机器配置，换机器后不一定成立；遇到新的差异就补在这里。
