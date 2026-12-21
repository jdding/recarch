"""Selection tests for the home carousel (pure Python) + writes HTML fixtures for tests/carousel.test.js.
Run: python3 tests/carousel_fixture.py /tmp/car-fixtures"""
import datetime, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import build

TODAY = "2026-10-30"
def day(n): return (datetime.date.fromisoformat(TODAY) - datetime.timedelta(days=n)).isoformat()
def card(i, added, upd=None):
    return {"id": f"c{i:02d}", "name": f"Card {i}", "company": "Co", "era": ["classic", "deep", "generative"][i % 3], "tldr": f"tldr {i}", "added_on": day(added),
            "updates": [{"date": day(d), "note": f"note {i}"} for d in (upd or [])]}
def scenario(name, cards, expect_ids, expect_recent_n):
    sel = build.carousel_select(cards, TODAY, 6, 7)
    ids = [x["card"]["id"] for x in sel]
    assert ids == expect_ids, (name, ids, expect_ids)
    assert sum(x["recent"] for x in sel) == expect_recent_n, (name, [x["recent"] for x in sel])
    return sel

def _write_fixture(out, name, text):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name):
        raise SystemExit("fixture name must be a single path segment")
    root = os.path.abspath(out)
    dest = os.path.abspath(os.path.join(root, name))
    if os.path.commonpath([root, dest]) != root:
        raise SystemExit("fixture path escapes the output directory")
    os.makedirs(root, exist_ok=True)
    open(dest, "w").write(text)

def main(out):
    build.SITE = {"carousel_size": 6, "carousel_window_days": 7}
    sc = {}
    # 0 recent: everything older than 7 days -> pure backfill, newest activity first (an old update counts)
    c0 = [card(i, 20 + i) for i in range(8)]; c0[5]["updates"] = [{"date": day(9), "note": "n"}]
    sc["recent0"] = (c0, ["c05", "c00", "c01", "c02", "c03", "c04"], 0)
    # 3 recent (one via an update on an old card) + backfill 3
    c3 = [card(0, 1), card(1, 30, [2]), card(2, 6)] + [card(i, 10 + i) for i in range(3, 12)]
    sc["recent3"] = (c3, ["c00", "c01", "c02", "c03", "c04", "c05"], 3)
    # 10 recent -> capped at 6, newest first; ties: updated before added, then id desc-stable
    c10 = [card(i, i % 7) for i in range(10)]
    ids10 = ["c07", "c00", "c08", "c01", "c09", "c02"]  # days 0,0,1,1,2,2; ties broken by id descending
    sc["recent10"] = (c10, ids10, 6)
    sc["few4"] = ([card(i, i) for i in range(4)], ["c03", "c02", "c01", "c00"][::-1], 4)
    # window boundary: exactly 7 days old is NOT recent (strictly within last 7 days)
    meta = {}
    for name, (cards, ids, nrec) in sc.items():
        sel = build.carousel_select(cards, TODAY, 6, 7)
        if name == "few4": ids = [x["card"]["id"] for x in sel]; assert len(ids) == 4
        scenario(name, cards, ids, nrec)
        html = build.strip([], "", TODAY, cards)
        _write_fixture(out, name + ".html", f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/static/style.css"><body style="max-width:900px;margin:20px auto">{html}<script src="/static/carousel.js"></script>')
        meta[name] = {"ids": ids, "recent": nrec, "kinds": [x["kind"] for x in sel]}
    assert build.carousel_select([card(0, 7)], TODAY)[0]["recent"] is False and build.carousel_select([card(0, 6)], TODAY)[0]["recent"] is True
    assert build.carousel_select([], TODAY) == []
    updates = [card(i, 30, [0]) for i in range(1, 8)]
    scenario("same-day addition", [card(0, 0), *updates], ["c07", "c06", "c05", "c04", "c03", "c00"], 6)
    scenario("older addition", [card(0, 1), *updates], ["c07", "c06", "c05", "c04", "c03", "c02"], 6)
    _write_fixture(out, "meta.json", json.dumps(meta))
    print("python selection tests: ALL PASS", {k: v["ids"] for k, v in meta.items()})

def pill_tests():
    """The launch batch is a baseline: the "this week" pill counts only events after launch_batch_until, and is absent when there are none."""
    build.load_ui() if hasattr(build, "load_ui") else None
    cards = [card(i, i) for i in range(3)]
    ev = lambda kind, n: {"date": day(n), "kind": kind, "id": "x", "title": "t"}
    for lang in ("zh", "en"):
        build.set_lang(lang)
        build.SITE = {"carousel_size": 6, "carousel_window_days": 7, "launch_batch_until": day(2)}
        pill = lambda events: build.strip(events, "", TODAY, cards).count('class="pill"')
        assert pill([ev("added", 3), ev("updated", 2)]) == 0, "events on or before the baseline are not counted"
        assert pill([ev("added", 1)]) == 1 and pill([ev("added", 3), ev("updated", 0)]) == 1, "events after the baseline are counted"
        h = build.strip([ev("added", 3), ev("added", 1), ev("added", 0), ev("updated", 0)], "", TODAY, cards)
        txt = h.split('class="pill">')[1].split("</span>")[0]
        assert "2" in txt and "1" in txt and "4" not in txt, (lang, txt)   # 2 added and 1 updated: the baseline add is left out
        build.SITE = {"carousel_size": 6, "carousel_window_days": 7}
        assert pill([ev("added", 3)]) == 1, "no baseline configured: everything counts"
        topics = [{"slug": "example-topic", "title": "专题" if lang == "zh" else "Topic"}]
        event = dict(ev("site", 6), topics=["example-topic"])
        notice = build.strip([event], "", TODAY, cards, topics)
        assert f'href="topics/example-topic/">{topics[0]["title"]}</a>' in notice
        assert 'class="pill"' not in notice, "site events do not count as added system cards"
        expired = build.strip([dict(event, date=day(7))], "", TODAY, cards, topics)
        assert 'class="car-topics"' not in expired
        same_day = {"events": [
            {"date": TODAY, "title": "Z earlier", "title_zh": "早前发布", "topics": ["earlier-topic"]},
            {"date": TODAY, "title": "A later", "title_zh": "新发布", "topics": ["example-topic"]},
        ]}
        notices = build.events([], build.loc_site(same_day, lang), [])
        latest = build.strip(notices, "", TODAY, cards, [*topics, {"slug": "earlier-topic", "title": "Earlier topic"}])
        assert 'href="topics/example-topic/"' in latest and "earlier-topic" not in latest
        same_day["events"].append({"date": TODAY, "title": "New card", "title_zh": "新增卡片", "cards": ["c00"]})
        notices = build.events([], build.loc_site(same_day, lang), [])
        latest = build.strip(notices, "", TODAY, cards, topics)
        announcement = latest.split('<p class="car-topics">', 1)[1].split("</p>", 1)[0]
        assert f'href="systems/c00/">{cards[0]["name"]}</a>' in announcement
        assert ("新增卡片" if lang == "zh" else "New card") in announcement
        assert "topics/example-topic/" not in latest
    build.set_lang("zh"); build.SITE = {"carousel_size": 6, "carousel_window_days": 7}
    print("pill baseline tests: ALL PASS")

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/car-fixtures"); pill_tests()
