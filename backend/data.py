"""课堂演示用合成数据，无个人身份信息。"""
COURSES = {"spm": "软件过程与项目管理", "db": "数据库原理", "net": "计算机网络"}
QUESTIONS = [
    {"id": "Q01", "course": "spm", "title": "怎样从发布标签定位到交付的软件包？", "kind": "简答"},
    {"id": "Q02", "course": "spm", "title": "变更控制委员会应评估哪些风险？", "kind": "简答"},
    {"id": "Q03", "course": "db", "title": "请举例说明事务的原子性。", "kind": "简答"},
    {"id": "Q04", "course": "net", "title": "TCP 建立连接需要几次握手？", "kind": "填空"},
]
SCORES = [{"course": code, "student": f"S{i:02d}", "score": score}
          for code, series in (("spm", [95, 86, 78, 60, 56, None]), ("db", [98, 100, 64, 59]))
          for i, score in enumerate(series, 1)]
