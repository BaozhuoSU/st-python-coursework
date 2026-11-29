# python-slugify 8.0.4 本地 Jupyter 项目

把项目 ZIP 解压到一个目录，在本地 Jupyter 打开 `run_local_tests.ipynb`。先执行第 1–3 节，再运行所需的预设单元或学生用例单元。<br>
[参数修改指南（逐项列出文件和行号）](parameter_guide.md)

- `run_local_tests.ipynb` 运行入口。第 4 节包含 R01–R06 的 17 条预设，第 5 节按编号运行一条学生用例。
- `student_cases.json` R01–R06 的可编辑用例。保存后重跑第 5 节会读取新值。
- `requirement_menu.json` 原始教师预设，可用于对照与课堂演示。
- `evidence/` 运行后生成的本地文件夹。每一轮独立保存用例、逐条输出、覆盖率、pytest 日志与 JUnit 报告。屏幕只显示三个英文字段。
- [教学测试计划](teaching_plan.md) 与[评分项对照](rubric_mapping.md)。

命令行也可从同一环境运行 `python run_requirement.py R03`。需要完整 pytest 和 coverage 输出时，附加 `--verbose`。
