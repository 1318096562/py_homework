# py-homework

Python 练习工具集：词频统计、目录统计、猜数字。用标准 `src/` 布局组织，可安装为命令行工具。

## 环境

| 项 | 版本 / 说明 |
|---|---|
| Python | 3.13.15（`py -3.13`） |
| 虚拟环境 | `.venv` |
| 打包 | `pyproject.toml`（hatchling） |
| 测试 / 检查 | pytest、ruff、pre-commit |

## 安装

```powershell
cd D:\py_homework
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

`-e` 是开发模式：改代码立即生效，不用重装。

## 用法

```powershell
py-homework --version
py-homework words README.md -n 5
py-homework stats . -t 5
py-homework guess
```

不激活环境也能跑：

```powershell
.\.venv\Scripts\python.exe -m py_homework words README.md
```

## 配置

复制模板并修改（`.env` 已被 `.gitignore` 忽略）：

```powershell
Copy-Item .env.example .env
```

| 变量 | 默认值 | 说明 |
|---|---|---|
| `PYH_LOG_LEVEL` | `INFO` | DEBUG / INFO / WARNING / ERROR |
| `PYH_LOG_FILE` | 空 | 设置后日志同时写入文件，1MB 轮转，保留 3 份 |
| `PYH_DATA_DIR` | `.` | 数据目录 |

优先级：命令行参数 > 环境变量 > `.env` > 代码默认值。

## 日志

```powershell
py-homework stats .                          # 控制台 INFO
py-homework -v words README.md               # 控制台 DEBUG
py-homework --log-file logs/app.log stats .  # 同时写文件
```

日志格式：`时间 级别 logger名 | 消息`。

## 退出码

| 码 | 含义 |
|---|---|
| 0 | 成功 |
| 1 | 未分类错误 |
| 2 | 输入错误（文件/目录不存在） |
| 3 | 配置错误 |

## 项目结构

```
py_homework/
├─ src/py_homework/
│  ├─ __init__.py      # 版本号
│  ├─ __main__.py      # python -m py_homework
│  ├─ cli.py           # argparse 子命令
│  ├─ config.py        # pydantic-settings 配置
│  ├─ logging_setup.py # 日志初始化
│  ├─ exceptions.py    # 异常与退出码
│  ├─ stats.py         # 词频、目录统计
│  └─ games.py         # 猜数字
├─ tests/
│  ├─ test_stats.py
│  └─ test_cli.py
├─ docs/git-cheatsheet.md
├─ .env.example
├─ pyproject.toml
├─ .pre-commit-config.yaml
└─ README.md
```

**为什么用 `src/` 布局**：避免当前目录的 `py_homework` 被当成包导入，逼你用安装后的包，能提前发现打包问题。

## 开发

```powershell
python -m pytest              # 跑测试
python -m pytest --cov        # 带覆盖率
python -m ruff check .        # 静态检查
python -m ruff format .       # 格式化
pre-commit install            # 提交前自动跑 ruff
pre-commit run --all-files    # 手动全量跑
```

## 文档

- [Git 速查卡](docs/git-cheatsheet.md)

## 常见问题

**`py-homework` 找不到命令**

确认已激活 `.venv`，或直接用 `python -m py_homework`。

**改了代码但命令没变**

确认安装时用了 `-e`（editable）；非 editable 安装需要重新 `pip install`。

**激活报“禁止运行脚本”**

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
