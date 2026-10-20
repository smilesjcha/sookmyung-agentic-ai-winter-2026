"""Validate calendar, curriculum continuity, hours and local Markdown links."""

import json
import re
from datetime import date, timedelta
from pathlib import Path


def check(root):
    data = json.loads((root / "course/course.json").read_text(encoding="utf-8"))
    weeks = data["weeks"]
    assert len(weeks) == 3
    videos = [v for week in weeks for v in week["videos"]]
    assert len(videos) == 9 and len({v["id"] for v in videos}) == 9
    start, end = date.fromisoformat(data["period"]["start"]), date.fromisoformat(data["period"]["end"])
    holidays = {date(2026, 12, 25), date(2027, 1, 1)}
    weekdays = [start + timedelta(days=i) for i in range((end-start).days + 1)
                if (start + timedelta(days=i)).weekday() < 5 and start + timedelta(days=i) not in holidays]
    assert len(weekdays) == 15
    previous_lab = None
    for week in weeks:
        lab = date.fromisoformat(week["lab_date"])
        assert start <= lab <= end and lab.weekday() == 5
        assert len(week["videos"]) == 3 and len(week["labs"]) == 8
        assert [slot["slot"] for slot in week["labs"]] == list(range(1, 9))
        for video in week["videos"]:
            day = date.fromisoformat(video["date"])
            assert day in weekdays and day < lab
            assert previous_lab is None or previous_lab < day
            assert len(video["chapters"]) == 4
        previous_lab = lab
    assert len(videos) * data["vod_minutes"] == 1080
    assert len(videos) * data["vod_units"] + len(weeks) * data["lab_units"] == 60
    assert len(weeks) * data["lab_units"] * data["lab_unit_minutes"] == 1200
    for file in root.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules"} for part in file.parts):
            continue
        for target in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            dest = (file.parent / target.split("#", 1)[0]).resolve()
            assert dest.exists(), f"Broken link in {file.relative_to(root)}: {target}"
    return f"Validated 9 VODs, 24 lab slots, 15 weekdays, 60 recognized units, and local Markdown links."


if __name__ == "__main__":
    print(check(Path(__file__).resolve().parent.parent))
