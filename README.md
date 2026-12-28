# 慧学 · 课程与考试服务平台

一个可离线运行的配置管理课程实验。用同一套合成数据验证题库检索、移动课堂、成绩报表、版本追溯和回退。所有服务只监听本机，不包含真实教务数据。

**[下载发布包](https://github.com/miracleguy919/huixue-platform/releases)**　·　[配置管理计划](docs/scm/PLAN.md)　·　[需求](docs/requirements/SRS.md)　·　[接口](docs/design/API.md)　·　[恢复操作](deploy/README.md)

## 本地运行

使用 Python 3.10 或更高版本，无须安装依赖。解压发布包后进入 huixue 目录。在 Windows 下也可将 python 换为 py -3.12。

```sh
python app.py
```

打开 [Web 课程分析](http://127.0.0.1:8080/) 或 [移动课堂](http://127.0.0.1:8080/mobile)。选择「软件过程与项目管理」可看到 5 人实考、缺考 1 人、均分 75.0、及格率 80.0%。选择「计算机网络」检验空成绩与题库检索。按 Ctrl+C 停止。

## 从需求到发布

|需求与变更|代码与评审记录|验收依据|
|---|---|---|
|原始接管 #1|v1.5.0|基础测试、健康检查|
|课程筛选 #3|[紧急修复 #5](https://github.com/miracleguy919/huixue-platform/pull/5)、[回合 #6](https://github.com/miracleguy919/huixue-platform/pull/6)|v1.5.1，6 条本课程记录|
|题库、移动与部署 #4|[题库 #8](https://github.com/miracleguy919/huixue-platform/pull/8)、[移动 #9](https://github.com/miracleguy919/huixue-platform/pull/9)、[运维 #11](https://github.com/miracleguy919/huixue-platform/pull/11)|组合查询、移动端与同包恢复|
|成绩分析 #2|[报表 #10](https://github.com/miracleguy919/huixue-platform/pull/10)|缺考、分段、空样本测试|

## 回归与恢复

```sh
python -m unittest discover -s tests -v
python deploy/drill.py dist
```

演练前从 Releases 下载 v1.5.1 和 v2.0.0 的 ZIP、JSON、.sha256 共六份文件到 dist。详见[演练说明](deploy/README.md)。仓库为单人实践，合并前执行自查，没有独立审核人。[权限核验快照](docs/scm/access.json)与[安全材料清单](docs/security/checklist.md)随版本归档。
