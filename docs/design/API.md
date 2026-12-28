# HX.DES.API.V2.0 · 只读接口和发布设计

请求为 GET，响应为 UTF-8 JSON。所有示例数据都在内存中只读。

|路径|参数|响应及约束|
|---|---|---|
|/api/health|无|status、version，取自运行包 VERSION|
|/api/courses|无|课程码到名称的映射，spm、db、net|
|/api/questions|course、q 可选|按课程和题干子串组合过滤，忽略英文大小写及关键字前后空格|
|/api/scores|course 可选|学生代号及成绩，null 代表缺考，未知课程返回空数组|
|/api/report|course 可选|count、absent、mean、pass_rate、bins，无实考时两项比例指标为 null|
|/mobile|无|移动 Web 页面，复用相同接口|

## 验收样本

spm 成绩 95、86、78、60、56、缺考。实考 5 人，平均分 75.0，及格率 80.0%，四段人数为 1、1、2、1。net 没有成绩。安装包用 git archive 从已确认提交产生，ZIP 对应的 JSON 包含提交标识、版本、大小和 SHA-256。恢复按上一个稳定清单选择 v1.5.1，重新启动后检查版本和按课程筛选。
