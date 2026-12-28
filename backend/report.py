def summarize(rows):
    scores = [r["score"] for r in rows if r["score"] is not None]
    count = len(scores)
    bands = [(0, 59), (60, 74), (75, 89), (90, 100)]
    return {
        "count": count,
        "absent": len(rows) - count,
        "mean": round(sum(scores) / count, 1) if count else None,
        "pass_rate": round(100 * sum(x >= 60 for x in scores) / count, 1) if count else None,
        "bins": [sum(lo <= x <= hi for x in scores) for lo, hi in bands],
    }
