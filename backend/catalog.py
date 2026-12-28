from backend.data import QUESTIONS


def search(params):
    course = params.get("course")
    term = params.get("q", "").strip().casefold()
    return [item for item in QUESTIONS
            if (not course or item["course"] == course)
            and term in item["title"].casefold()]
