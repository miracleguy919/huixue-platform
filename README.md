# 慧学 · 课程与考试服务平台

用合成课程和成绩演示版本接管、变更评审、制品发布与回退。本仓库用于软件配置管理课程实验，不包含真实学生数据。

## 运行

Python 3.10+，只需标准库。在项目根目录执行 `python app.py`，浏览器打开 http://127.0.0.1:8080/ 。Windows 也可以用 `py -3.12 app.py`。执行 `python -m unittest discover -s tests -v` 运行回归测试。

## 当前基线

v1.5.0 支持课程题库、成绩列表和 /api/health 健康检查。接管记录见 [REQ-000](../../issues/1)。

补丁 v1.5.1 支持 /api/scores?course=spm，详见 [CR-002](docs/changes/CR-002.md)。
