<<<<<<< HEAD
# py_homework (A)
=======
# py_homework (B)
>>>>>>> feature/readme-b

D1 环境练习：验证 Python 版本管理、venv 隔离与 pip 依赖导出。

## 环境

| 项 | 版本 / 说明 |
|---|---|
| Python | 3.13.15（用 `py -3.13` 启动） |
| 虚拟环境 | `.venv`（项目根目录） |
| pip | 26.3（venv 内） |
| requests | 2.34.2 |
| 系统 | Windows 11 + PowerShell 5.1 |

## 初始化

```powershell
cd D:\py_homework
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 验证

```powershell
where.exe python          # 首行应为 D:\py_homework\.venv\Scripts\python.exe
python --version          # Python 3.13.15
python -m pip --version   # 路径应包含 .venv
python -c "import requests; print(requests.__version__)"
```

预期最后一行输出：`2.34.2`

隔离验证（应指向不同的 site-packages）：

```powershell
python -c "import requests; print(requests.__file__)"
# venv:   D:\py_homework\.venv\Lib\site-packages\requests\__init__.py
# global: ...\Programs\Python\Python313\Lib\site-packages\requests\__init__.py
```

## 目录结构

```
py_homework/
├─ .venv/            # 虚拟环境，不提交到 Git
├─ requirements.txt  # 依赖清单
├─ .gitignore
└─ README.md
```

## 说明

- `.venv/` 已加入 `.gitignore`，不提交。
- 依赖变更后重新导出：`python -m pip freeze > requirements.txt`
- 换电脑复现：按「初始化」四步执行即可。

## 文档

- [Git 速查卡](docs/git-cheatsheet.md)：日常命令、分支合并、冲突处理、报错对照

## 常见问题

**激活报“禁止运行脚本”**

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**装了包却 import 不到**

先确认解释器：`where.exe python`，再看 `python -m pip list`。多半是激活了 A 环境、却用 B 解释器装包。

**下载慢**

```powershell
python -m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```
## 脚本用法

```powershell
python scripts/wordcount.py README.md -n 5   # 词频 Top5
python scripts/file_stats.py .               # 目录统计
python scripts/guess_number.py               # 猜数字
```