# Foundation 作业记录

这里保存 Python 基础学习各阶段的练习代码、学习笔记、数据和实验截图。目录按学习阶段排列，方便回顾每次作业。

## 目录总览

```text
foundation0/
  task0/                  基础练习和笔记
foundation1/
  Nabia_Snack_Incident/    Python 小游戏练习
  Pokemon_Example/        宝可梦对战项目
  campus_if_love/         校园主题小游戏
  markdown/               Markdown 与终端笔记
foundation2/              矩阵、函数和数据处理练习
foundation3/
  markdown/               AI 实验记录与截图
```

## Foundation 0 · 基础练习

`task0` 保存初期 Python 练习。

- `99乘法表.py` 练习嵌套循环。
- `素数.py`、`p5737.py` 记录数值判断相关练习。
- `dict.py`、`list.py` 涉及字典与列表操作。
- `p1046.py`、`bonus.py`、`bonus1.1.py` 等记录基础编程题。
- `crazy-day.md` 包含标题、图片、代码块和表格等 Markdown 示例。

## Foundation 1 · 项目与笔记

- `Nabia_Snack_Incident` 包含游戏入口、游戏逻辑和参考答案文件，可以阅读练习过程并对照实现。
- [Pokemon_Example](foundation1/Pokemon_Example/README.md) 将角色、技能、效果和游玩逻辑放在不同文件中，`difficult.md` 记录开发问题。
- `campus_if_love` 包含故事、游戏逻辑、入口和存档数据。
- `markdown` 保存 Markdown、正则表达式配图和终端使用笔记。

## Foundation 2 · 数据与函数

- `矩阵3.1.ipynb`、`矩阵3.2.ipynb` 保存矩阵相关练习。
- `logistic 函数.ipynb` 保存 Logistic 函数绘图练习。
- `天气分析.py` 与两个 `temperature_*.csv` 文件用于天气数据练习。
- `福大教务.ipynb`、`福大教务处.py`、`jwch_news.csv` 和 `课程调整通知.csv` 记录教务主题练习及数据。现有数据未收集附件下载次数，因此报告未分析该指标。
- 目录中还保留 `开源之夏.py`、`知乎.py` 和 `zhihu_hw.csv` 等练习文件。

## Foundation 3 · 实验记录

`markdown/task3.md` 记录三组 AI 实验的运行过程与观察。

- 实验一关注情绪判断，以及表达方式对结果的影响。
- 实验二比较描述词变化后的颜色判断结果。
- 实验三记录多次调整提示词后的运行结果。

同目录的 `img.png` 和 `img_1.png` 至 `img_5.png` 为实验配图。

## 如何查看和运行

1. 使用 GitHub 直接阅读 Markdown 笔记，或下载仓库到本地。
2. 使用 Python 3 运行 `.py` 文件。游戏入口可从对应目录中的入口脚本开始阅读。
3. 使用 Jupyter Notebook 或支持笔记本的编辑器打开 `.ipynb` 文件。
4. 运行前查看脚本的依赖，并将工作目录设为对应作业目录，以便读取 CSV、图片或存档文件。

例如，在本地仓库根目录运行基础练习。

```powershell
cd foundation0/task0
python 99乘法表.py
```

各文件保留学习时的练习内容，部分练习可能需要根据题目输入数据。
