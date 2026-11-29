# 本地 Jupyter 参数修改指南

本项目的学生用例集中在 `student_cases.json`。下面的行号对应 **2026-11-27 版 ZIP 刚解压时**的文件。用文本编辑器打开并显示行号。修改一行的值会保留行号，增删行后请按 `R01`–`R06` 和字段名定位。

## 一、在本地打开 Notebook

解压整个项目，从解压目录打开 `run_local_tests.ipynb`。已有 Jupyter 时，使用项目的 Python 内核，先运行第 1–3 节的设置单元。第 2 节会为当前内核安装测试依赖。第 4 节可以按编号运行原始预设，第 5 节运行你修改的那一条。

需要安装本地 Jupyter 时，在解压目录用以下命令创建并启动独立环境。建议使用 Python 3.11 或 3.12。

Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install notebook ipykernel
.\.venv\Scripts\python.exe -m notebook
```

macOS / Linux

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install notebook ipykernel
./.venv/bin/python -m notebook
```

若第 1 节提示缺少项目文件，请将该代码单元第 8 行的 `PROJECT_DIR` 设为实际解压目录。

## 二、改哪个文件、哪一行

下表全部指 `student_cases.json`。改输入或选项后，重新判断并填写该用例的预期输出。

| 需求 | 输入行 | 参数行 | 预期输出行 |
|---|---|---|---|
| R01 默认文本转换 | **第 7 行** `text` | 默认配置在第 8 行 `options` | **第 9 行** `expected` |
| R02 大小写和分隔符 | **第 17 行** `text` | **第 19 行** `lowercase`，**第 20 行** `separator` | **第 22 行** `expected` |
| R03 长度上限 | **第 30 行** `text` | **第 32 行** `max_length` | **第 34 行** `expected` |
| R04 整词截断 | **第 42 行** `text` | **第 44 行** `max_length`，**第 45 行** `word_boundary` | **第 47 行** `expected` |
| R05 命令行 | **第 60 行**为文本参数 | **第 57 行**为长度参数，**第 58 行**为整词选项 | **第 63 行** `exit_code`，**第 64 行** `stdout` |
| R06 删除停用词 | **第 73 行** `text` | **第 76 行**为示例停用词，第 75–77 行为列表 | **第 79 行** `expected` |

- JSON 布尔值用小写的 `true` 或 `false`。R03、R04 的 `max_length` 是数值，R05 的长度位于命令行参数数组里，要保留引号。
- R05 需要保留 `args` 中第 59 行的 `"--"`，它标记后面是待处理文本。正常命令用例的 `stdout` 预期要包含末尾的 `\n`，例如 `"alpha-beta\n"`。
- 用例编号、被测入口和测试方法已填写。当前的六个示例都可以通过第 5 节运行，包括可自定义停用词的 R06。

## 三、示范：修改 R03 的长度上限

第 30 行的输入保持 `"Alpha Beta"`。把第 **32** 行的 `"max_length": 8` 改为 `"max_length": 10`。因为 `alpha-beta` 刚好有 10 个字符，把第 **34** 行的预期值改为 `"alpha-beta"`。保存文件。

在 Notebook 第 5 节 **Select and run a student case** 的代码单元第 **1** 行选择编号，再运行整格。

```python
REQUIREMENT = "R03"
student_run = run_student_case(REQUIREMENT)
```

每次运行都会重新从磁盘读取保存后的配置。屏幕输出字段是 `Actual input`、`Expected output` 和 `Actual output`。详细结果和覆盖率在 `evidence/project-R03-student-.../` 的 `test_results.json`、`summary.json`、`coverage.json`，第 6 节可以显示实际目录名。

要回到教师原始测试组，运行第 4 节的对应预设单元。教师预设保存在 `requirement_menu.json`，学生单条测试使用 `student_cases.json`。
