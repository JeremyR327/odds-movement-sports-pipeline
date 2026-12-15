"""Offline checks for picks_pull.py (no network). Run: python3 tests/test_picks_pull.py"""
import os, sys, urllib.error
from datetime import datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import picks_pull as pp

NOW = datetime(2026, 12, 15, 10, 41, tzinfo=pp.TZ)
GAMES = [dict(espn_id=str(i), away=a, home=h) for i, (a, h) in enumerate([
    ("North Carolina", "NC State"), ("Clemson", "South Carolina"), ("UNC Greensboro", "Seton Hall"),
    ("North Carolina Central", "High Point"), ("Delaware State", "UConn"), ("Delaware", "Duquesne"),
    ("East Texas A&M", "Central Arkansas"), ("Stony Brook", "Ohio State"), ("Siena", "Monmouth"),
    ("Indiana State", "UIC"), ("North Carolina A&T", "Towson")])]
T = pp.Teams(GAMES)


def item(title, body="", url="https://x.com/college-basketball/a/", when="Tue, 15 Dec 2026 12:00:00 +0000", cat="", desc=""):
    return (f"<item><title><![CDATA[{title}]]></title><link>{url}</link><pubDate>{when}</pubDate><category>{cat}</category>"
            f"<description><![CDATA[{desc}]]></description><content:encoded><![CDATA[{body}]]></content:encoded></item>")


def feed(*items):
    return '<?xml version="1.0"?><rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>' + "".join(items) + "</channel></rss>"


class Fake:
    def __init__(self, pages): self.pages = pages
    def over_budget(self): return False
    def get(self, url):
        v = self.pages.get(url)
        if v is None: raise urllib.error.HTTPError(url, 404, "x", {}, None)
        if isinstance(v, Exception): raise v
        return v


def run(*items, kind="picks", extra=None):
    return pp.collect([("S", "f", kind)], T, Fake({"f": feed(*items), **(extra or {})}), NOW)


def test_titles():
    for title, want in [("North Carolina Tar Heels vs. NC State Wolfpack prediction", "0"), ("UNC vs NC State odds", "0"),
                        ("UNC Greensboro vs Seton Hall Prediction", "2"), ("UNCG at Seton Hall", "2"),
                        ("North Carolina Central vs High Point", "3"), ("Delaware State vs UConn", "4"), ("Delaware at Duquesne", "5"),
                        ("East Texas A&M Lions vs Central Arkansas Bears Prediction & Odds", "6"), ("North Carolina vs South Carolina", None)]:
        g = T.title_game(title)
        assert (g and g["espn_id"]) == want, (title, g)


def test_picks():
    cases = [("<p>South Carolina is -3.5.</p><h3>Pick: Clemson +3.5</h3>", ("away", "+3.5", "clear")),
             ("<h3>Best Bet:</h3><p>Clemson Tigers +3.5 (-110)</p>", ("away", "+3.5", "clear")),
             ("<p>I'll take the Gamecocks. Take South Carolina −3.5 here.</p>", ("home", "-3.5", "check")),
             ("<p>Prediction: South Carolina moneyline</p>", ("home", "", "clear")),
             ("<p>Pick: Clemson +13</p>", ("away", "+13", "clear")),
             ("<p>Pick: Under 139.5</p>", ("under", "139.5", "clear")),
             ("<p>South Carolina -3.5 opened at -4.5. Clemson +3.5 is available.</p>", ("", "", "check")),
             ("<p>Pick: Clemson +3.5</p><p>Best bet: South Carolina -3.5</p>", ("home", "-3.5", "check"))]
    for body, want in cases:
        rows, _ = run(item("Clemson vs South Carolina Prediction 12/15/2026 College Basketball", body))
        assert len(rows) == 1, (body, rows)
        assert (rows[0]["pick_side"], rows[0]["pick_line"], rows[0]["clarity"]) == want, (body, rows[0])


def test_real_wording():
    """Pick lines as the sites printed them on Dec 15, 2026."""
    for title, body, want in [
        ("Clemson vs South Carolina Prediction 12/15/2026 Today's College Basketball Picks", "<h2>THE BOTTOM LINE</h2><p>John Ryan's Pick: South Carolina-3.5 and OVER the first half total</p>", ("South Carolina", "-3.5", "spread")),
        ("Siena vs Monmouth Prediction: Tuesday CBB Odds", "<p>The Pick: Monmouth +6.5 (-115)</p>", ("Monmouth", "+6.5", "spread")),
        ("Indiana State Sycamores vs UIC Flames Prediction & Odds", "<div>BTB Pick</div><div>UIC Flames to win Moneyline -770</div><p>Our pick: UIC Flames to win.</p><p>Winner pick: UIC Flames.</p>", ("UIC", "", "moneyline")),
        ("North Carolina Tar Heels vs. North Carolina State Wolfpack prediction, pick for NCAAM on Tuesday 12/15/26", "<p><b>Best Bet:</b> <b>North Carolina State ML (-122)</b></p>", ("NC State", "", "moneyline")),
        ("Clemson vs South Carolina", "<p>Score prediction: Clemson 70, South Carolina 68</p>", ("", "", ""))]:
        rows, _ = run(item(title, body))
        assert len(rows) == 1 and (rows[0]["pick_team"], rows[0]["pick_line"], rows[0]["pick_type"]) == want, (title, rows)
    rows, _ = run(item("College Basketball Preview, Picks and Best Bets for December 15", "<p>Best Bet: Indiana State +11.5</p><p>Best Bet: NC State -1.5</p><p>Best Bet: East Texas A&amp;M +12.5</p><p>The moneyline selection is Monmouth.</p>"))
    assert {(r["pick_team"], r["pick_line"]) for r in rows} == {("Indiana State", "+11.5"), ("NC State", "-1.5"), ("East Texas A&M", "+12.5"), ("Monmouth", "")}
    rows, st = run(item("Indiana State vs UIC", "<p>Winner pick: UIC Flames.</p>"))
    assert "UIC to win only" in pp.brief(rows, st, "x", {rows[0]["espn_id"]: 11.5}) and "**1**" in pp.brief(rows, st, "x", {rows[0]["espn_id"]: 2})


def test_filters():
    ok = "<p>Pick: Clemson +3.5</p>"
    assert not run(item("Clemson vs South Carolina College Football Picks", ok, url="https://x.com/college-football/a"))[0]
    assert not run(item("Clemson vs South Carolina Prediction 12/18/2026", ok))[0]
    assert not run(item("Clemson vs South Carolina", ok, when="Sun, 13 Dec 2026 12:00:00 +0000"))[0]
    assert not run(item("Clemson vs South Carolina women's college basketball", ok, url="https://x.com/womens/a", cat="Women's"))[0]
    assert run(item("Clemson Tigers vs South Carolina Gamecocks Prediction - December 15, 2026", ok, url="https://x.com/clemson-prediction/"))[0]


def test_roundup():
    rows, _ = run(item("College Basketball Picks For December 15th", "<p>Pick: Stony Brook +19.5</p><p>Pick: NC State -1.5</p><p>Siena gets 4.5 points.</p>"))
    assert {(r["home"], r["pick_line"]) for r in rows} == {("Ohio State", "+19.5"), ("NC State", "-1.5")}


def test_news_and_failures():
    rows, _ = run(item("Joe Smith: Out Tuesday", desc="Smith won't play against Siena, per the Monmouth radio crew.", when="Tue, 15 Dec 2026 6:54:00 AM PST"), kind="news")
    assert rows and rows[0]["published_et"] == "2026-12-15 09:54"
    for err, txt in ((pp.Blocked("blocked (HTTP 403)"), "blocked"), (TimeoutError("slow"), "error")):
        rows, st = pp.collect([("S", "f", "picks")], T, Fake({"f": err}), NOW)
        assert not rows and st["S"]["state"].startswith(txt)
    rows, st = pp.collect([("S", "f", "picks")], T, Fake({"f": "<html>not a feed"}), NOW)
    assert st["S"]["state"].startswith("error")


def test_brief():
    rows, st = run(item("Clemson vs South Carolina", "<p>Pick: Clemson +3.5</p>"))
    assert "| Clemson @ South Carolina | **1** [S +3.5]" in pp.brief(rows, st, "x")


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)
