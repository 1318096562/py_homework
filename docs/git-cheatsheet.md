# Git 速查卡

> 配套 D2 练习使用。仓库：py_homework

## 1. 每天的四步

```powershell
git status                 # 我在哪个分支？改了什么？
git diff                   # 改动内容对不对？
git add <具体文件>          # 只暂存这次要提交的
git diff --cached          # 最后检查一遍
git commit -m "feat: ..."  # 提交
git push                   # 推到远程
```

## 2. 提交信息规范

| 前缀 | 用途 | 例子 |
|---|---|---|
| `feat` | 新功能 | feat: 新增词频统计脚本 |
| `fix` | 修 bug | fix: 修复空目录除零错误 |
| `docs` | 文档 | docs: 补充脚本用法 |
| `refactor` | 重构 | refactor: 拆分统计函数 |
| `test` | 测试 | test: 补充 wordcount 用例 |
| `chore` | 杂项 | chore: 更新依赖 |

三条规则：

1. 一个 commit 只做一件事
2. 信息必须描述 diff，不能文不对题
3. 不写 “update”、“fix bug” 这种废话

## 3. 分支

```powershell
git switch -c feature/xxx   # 建并切换
git switch main             # 回主分支
git merge feature/xxx       # 合并
git branch -d feature/xxx   # 删除已合并分支
git log --oneline --graph --all
```

## 4. 解决冲突

```powershell
git status                  # 看到 both modified: 文件
code 冲突文件                # 删除 <<<<<<< ======= >>>>>>> 三行标记，保留最终内容
git add 冲突文件
git commit -m "merge: 合并 xxx 并解决冲突"
```

冲突不是错误，是 Git 在问“这两处我决定不了，你来定”。

## 5. 撤销操作

| 目的 | 命令 |
|---|---|
| 丢弃工作区改动 | `git restore 文件` |
| 取消暂存 | `git restore --staged 文件` |
| 撤销最后一次提交（保留改动） | `git reset --soft HEAD~1` |
| 修改最后一次提交信息 | `git commit --amend -m "新信息"` |
| 看某次提交内容 | `git show --stat <hash>` |

## 6. 远程仓库

```powershell
git remote -v               # 看远程地址
git remote set-url origin <url>
git push -u origin main     # 首次推送并建立跟踪
git pull --no-rebase        # 拉取并合并
git branch -vv              # 看本地分支跟踪哪个远程
```

## 7. 报错对照

| 报错 | 原因 | 处理 |
|---|---|---|
| `not a git repository` | 不在仓库目录 | `cd` 到项目根目录 |
| `nothing to commit` | 没改文件或没 `add` | 先 `git status` |
| `no changes added to commit` | 有改动但未暂存 | `git add` 具体文件 |
| `rejected (non-fast-forward)` | 远程有新提交 | 先 `git pull` 再 push |
| `Authentication failed` | 密码栏填了账号密码 | 改填 PAT |
| `CONFLICT (content)` | 两边改同一处 | 手改 + `add` + `commit` |
| `detached HEAD` | 切到了某个提交而非分支 | `git switch main` |
| `LF will be replaced by CRLF` | Windows 换行提示 | 正常，忽略 |

## 8. 本机网络特例

GitHub 被 DNS 污染时（网页打不开、push 超时），可临时强制解析：

```powershell
git -c http.curloptResolve=github.com:443:140.82.113.3 push
# 备用 IP：20.205.243.166
```

只想对当前仓库生效：

```powershell
git config --local http.curloptResolve github.com:443:140.82.113.3
git config --local --unset http.curloptResolve   # 网络恢复后删除
```

## 9. 提交前检查清单

- [ ] `git status` 里只有预期文件
- [ ] `.venv/`、`.env` 没有出现
- [ ] `git diff --cached` 有实际内容（不是 0 行）
- [ ] 提交信息与 diff 一致
- [ ] 分支选对了（别在 feature 分支提交无关改动）

## 10. 踩过的坑

1. **`git commit -a` 卷进无关文件**：它会把所有已跟踪的修改一起提交。用 `git add 文件`。
2. **空文件提交**：输出里有 `create mode` 但 `0 insertions`，说明文件是空的。
3. **分支上改错文件**：提交前先问“这个改动属于当前分支吗”。
4. **PowerShell 5.1 中文编码**：调 API 时中文会变成 `???`，用 UTF-8 文件 + curl，或升级 PowerShell 7。
5. **`--force` 推 main**：只适用于个人仓库修正刚推错的信息；有协作者的分支绝对不要用。
