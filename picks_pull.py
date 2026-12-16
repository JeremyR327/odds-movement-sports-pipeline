#!/usr/bin/env python3
"""Collect today's free college basketball picks and player news from sites' own public RSS feeds.

Feeds are published for programs to read, so nothing here tries to get around a block: the script
says who it is, follows robots.txt (including crawl delays), and if a site answers 401/403/429 it
stops asking that site for the run and writes "blocked" in status.json. VSiN is left out on purpose
(no scripted access); the Claude scans read its free articles themselves.

This repo is public, so only the link, title, time, the pick and a one-line excerpt are saved,
never the article text.

Each run covers today's games and, once cbb_pull.py --tomorrow has written it, tomorrow's slate.
It also reads the Covers injury report for both (injuries_pull.py).

Writes  data/picks/<date>/<HHMM>_CBB.csv   one row per article per game (00<HH>_ = pulled the night before)
        data/picks/latest/CBB.csv, CBB.md, status.json                              today
        data/picks/latest/CBB_tomorrow.csv, CBB_tomorrow.md, status_tomorrow.json   tomorrow
        data/injuries/latest/CBB.csv, CBB.md, status.json and CBB_tomorrow.* the same way
Usage:  python3 picks_pull.py              (needs data/cbb/latest/slate.csv from cbb_pull.py)
Exit 0 = at least one feed was read, 2 = none was, or there is no slate for today.

A pick is marked "clear" only when the article labels it ("Pick: Clemson +3.5") and names one side.
Everything else is "check": open the link before counting it.
"""
import csv, glob, html, json, os, re, sys, time
import urllib.error, urllib.request, urllib.robotparser
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import injuries_pull
import team_match as tm

TZ = ZoneInfo("America/New_York")
AGENT = "cbb-picks-reader"
UA = f"{AGENT}/1.0 (personal RSS reader; github.com/JeremyR327/odds-movement-sports-pipeline)"
OUT = os.path.join("data", "picks")
INJ = os.path.join("data", "injuries", "latest")
SLATE = os.path.join("data", "cbb", "latest", "slate.csv")
# (site, feed, kind). ?paged=N is the standard WordPress way to ask a feed for older items.
FEEDS = [
    ("Pick Dawgz", "https://pickdawgz.com/feed/", "picks"),
    ("Sports Gambling Podcast", "https://www.sportsgamblingpodcast.com/feed/", "picks"),
    ("DK Network", "https://dknetwork.draftkings.com/feed/", "picks"),
    ("Predictem", "https://www.predictem.com/college-basketball/feed/", "picks"),
    ("Bang the Book", "https://bangthebook.com/feed/", "picks"),
    ("YouWager", "https://blog.youwager.lv/feed/", "picks"),
    ("RotoWire", "https://www.rotowire.com/rss/news.php?sport=CBB", "news"),
]
MAX_AGE_H = 36          # ignore anything older
MAX_PAGES = 4           # feed pages per site
MAX_BYTES = 6_000_000
BUDGET_S = 240          # the 10:41 slot feeds a 10:57 scan: stop and save after this long
FIELDS = ["date", "pulled_et", "kind", "espn_id", "away", "home", "site", "published_et", "pick_type",
          "pick_side", "pick_team", "pick_line", "clarity", "title", "url", "excerpt"]


class Blocked(Exception):
    pass


class Fetcher:
    """Polite reader: robots.txt, crawl delay, one refusal ends that host for the run."""
    def __init__(self):
        self.robots, self.last, self.dead, self.seen = {}, {}, {}, {}
        self.start = time.monotonic()

    def over_budget(self):
        return time.monotonic() - self.start > BUDGET_S

    def _open(self, url):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/html"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read(MAX_BYTES).decode(r.headers.get_content_charset() or "utf-8", "replace")

    def get(self, url):
        """One request per address per run: today's and tomorrow's tables share it."""
        if url not in self.seen:
            self.seen[url] = self._get(url)
        return self.seen[url]

    def _get(self, url):
        host = urlsplit(url).netloc
        if host in self.dead:
            raise Blocked(self.dead[host])
        if host not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                rp.parse(self._open(f"https://{host}/robots.txt").splitlines())
            except urllib.error.HTTPError as e:
                if e.code in (401, 403, 429):
                    self.dead[host] = f"blocked (HTTP {e.code} on robots.txt)"
                    raise Blocked(self.dead[host])
                if e.code >= 500:
                    raise
                rp.parse([])                 # 404: no rules published
            self.robots[host] = rp
            self.last[host] = time.monotonic()
        rp = self.robots[host]
        if not rp.can_fetch(AGENT, url):
            raise Blocked("robots.txt says no")
        delay = float(rp.crawl_delay(AGENT) or 1.0)
        wait = self.last[host] + delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        try:
            return self._open(url)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):
                self.dead[host] = f"blocked (HTTP {e.code})"
                raise Blocked(self.dead[host])
            raise
        finally:
            self.last[host] = time.monotonic()


# ---------------------------------------------------------------- feed parsing
def parse_date(s):
    s = (s or "").strip()
    m = re.match(r"\w+, (\d+ \w+ \d+ \d+:\d+:\d+ [AP]M) P[SD]T$", s)      # RotoWire's format
    try:
        if m:
            return datetime.strptime(m[1], "%d %b %Y %I:%M:%S %p").replace(tzinfo=ZoneInfo("America/Los_Angeles")).astimezone(TZ)
        d = parsedate_to_datetime(s)
        return (d if d.tzinfo else d.replace(tzinfo=ZoneInfo("UTC"))).astimezone(TZ)
    except (TypeError, ValueError):
        return None


def plain(h):
    """HTML -> text, one line per block, so a 'Pick:' heading stays next to its pick."""
    h = re.sub(r"(?is)<(script|style|figure)\b.*?</\1>", " ", h or "")
    h = re.sub(r"(?i)</?(p|br|li|h[1-6]|div|tr|ul|ol|table)\b[^>]*>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h)).replace("−", "-").replace("–", "-").replace("½", ".5")
    return "\n".join(x for x in (re.sub(r"\s+", " ", ln).strip() for ln in t.split("\n")) if x)


def parse_feed(xml):
    out = []
    for it in ET.fromstring(xml.strip()).iter("item"):
        g = lambda t: (it.findtext(t) or "").strip()
        body = it.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or ""
        out.append({"title": html.unescape(g("title")), "url": g("link"), "when": parse_date(g("pubDate")),
                    "cats": " ".join(c.text or "" for c in it.iter("category")),
                    "desc": plain(g("description")), "body": plain(body)})
    return out


# ---------------------------------------------------------------- matching
OTHER = re.compile(r"\b(nfl|nba|nhl|mlb|wnba|mma|ufc|cfb|football|baseball|hockey|soccer|women'?s?|bowl|fantasy|props?)\b", re.I)
NOT_MENS = re.compile(r"\bwomen'?s?\b|\bwncaa|\bfootball\b|\bcfb\b", re.I)
CBB = re.compile(r"college[ -]basketball|\bncaa[bm]\b|\bcbb\b|ncaa basketball", re.I)
MONTHS = "january february march april may june july august september october november december".split()


def is_cbb(it):
    """True / False / None (the item doesn't say: accept only if its title is a game on today's slate)."""
    head = " ".join((it["title"], it["cats"], urlsplit(it["url"]).path.replace("-", " ").replace("/", " ")))
    if NOT_MENS.search(head):
        return False
    if CBB.search(head):
        return True
    return False if OTHER.search(head) else None


def names_day(title, day):
    return not other_day(title, day) and other_day(title, day + timedelta(days=200))


def other_day(title, day):
    """True if the title names a date that isn't today."""
    found = [(int(a), int(b)) for a, b in re.findall(r"\b(\d{1,2})/(\d{1,2})(?:/\d{2,4})?\b", title)]
    found += [(int(a), int(b)) for a, b in re.findall(r"\b20\d\d-(\d\d)-(\d\d)\b", title)]
    for mo, d in re.findall(r"\b([A-Za-z]{3,9})\.? (\d{1,2})(?:st|nd|rd|th)?\b", title):
        i = next((n for n, m in enumerate(MONTHS, 1) if m.startswith(mo.lower())), None)
        if i:
            found.append((i, int(d)))
    return bool(found) and (day.month, day.day) not in found


# Spellings the sites use that aren't in the alias table (tm.key() form -> ESPN name).
EXTRA = {"north carolina st": "NC State", "north carolina st wolfpack": "NC State", "illinois chicago": "UIC"}
# "North Carolina" followed by one of these is some other school: no match beats the wrong team.
QUALIFIER = "st|tech|a and m|a and t|central|southern|northern|eastern|western|upstate|asheville|greensboro|wilmington|international|atlantic|gulf coast|chicago|martin|corpus christi|san antonio|arlington|rio grande valley"


class Teams:
    """Finds slate teams in text with the reviewed alias table. Longest name wins, over ALL Division I
    names, so 'North Carolina Central' is never read as North Carolina."""
    def __init__(self, games):
        A = tm._load()
        self.game = {}
        for g in games:
            for side in ("away", "home"):
                tid = tm.team_id("espn", g[side])
                if tid:
                    self.game[tid] = (g, side)
        self.alias = {}
        for src, names in A.items():
            if src != "espn_abbr":
                for k, tid in names.items():
                    if len(k) > 2:
                        self.alias.setdefault(k, tid)
        for ab, tid in A["espn_abbr"].items():       # UNC, UNCG, VCU: only for teams playing today
            if len(ab) >= 3 and tid in self.game:
                self.alias.setdefault("=" + ab, tid)
        for k, school in EXTRA.items():
            tid = tm.team_id("espn", school)
            if tid:
                self.alias[k] = tid
        words = sorted((k for k in self.alias if k[0] != "="), key=len, reverse=True)
        self.rx = re.compile(r"(?<![a-z0-9])(" + "|".join(map(re.escape, words)) + r")(?![a-z0-9])(?! (?:" + QUALIFIER + r")\b)")
        abbr = sorted((k[1:] for k in self.alias if k[0] == "="), key=len, reverse=True)
        self.ab = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(map(re.escape, abbr)) + r")(?![A-Za-z0-9])") if abbr else None

    def find(self, text):
        """[(start, end, team_id)] in tm.key(text) coordinates."""
        if self.ab:                                  # spell abbreviations out before lower-casing
            rep = {k[1:]: self.name(v) for k, v in self.alias.items() if k[0] == "="}
            # leave 'UNC Greensboro' alone: only swap when the longer alias doesn't start here
            def sub(m):
                rest = tm.key(text[m.start():m.start() + 60])
                hit = self.rx.match(rest)
                return m[0] if hit and len(hit[0]) > len(m[0]) else rep[m[0]]
            text = self.ab.sub(sub, text)
        k = tm.key(text)
        return k, [(m.start(), m.end(), self.alias[m[1]]) for m in self.rx.finditer(k)]

    def name(self, tid):
        g, side = self.game[tid]
        return g[side]

    def title_game(self, title):
        ids = [t for _, _, t in self.find(title)[1]]
        for a in ids:
            if a in self.game:
                g = self.game[a][0]
                if any(b != a and b in self.game and self.game[b][0] is g for b in ids):
                    return g
        return None


# ---------------------------------------------------------------- picks
LABEL = re.compile(r"\b(?:final |free |top |our |my |the |official |expert |spread |ats |total |moneyline |winner )*"
                   r"(?:pick|best bet|bet|play|lean|prediction|selection)s?(?: against the spread| ats)?\s*(?::|-(?=\s)|\bis\b)", re.I)
HEAD = re.compile(r"^(?:\w+ ){0,2}(?:pick|best bet)s?:?$", re.I)       # "BTB Pick" on a line of its own
WINNER = re.compile(r"\s*(?:$|[;!(]|to (win|cover)\b)")                 # "Winner pick: UIC Flames."
VERB = re.compile(r"\b(?:take|taking|back|backing|lay|laying|lean|leaning|bet on|betting|give me|i like|i'm on|rolling with)\b", re.I)
NUM = r"([+~] ?\d{1,2}(?:_5|_0)?(?![\d_])|pk|pick'?em|moneyline|\bml\b|to win)"
TOT = re.compile(r"\b(over|under)\s*\(?\s*(\d{3}(?:\.5|\.0)?)\b", re.I)


def read_picks(text, teams, game=None):
    """[{espn_id, type, side, team, line, label, excerpt}] for picks stated next to a cue word."""
    out = []
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        cues = [(m.end(), True) for m in LABEL.finditer(ln)] + [(m.end(), False) for m in VERB.finditer(ln)]
        if HEAD.match(ln) and i + 1 < len(lines):
            cues = [(len(ln), True)]
        for at, label in cues:
            seg = ln[at:at + 110]
            if label and len(seg.strip()) < 4 and i + 1 < len(lines):   # 'Pick:' alone on its line
                seg = lines[i + 1][:110]
            seg = re.split(r"(?<=[a-z0-9])[.!?] (?=[A-Z])", seg)[0]
            k, hits = teams.find(re.sub(r"(?<=\d)\.(?=\d)", "_", re.sub(r"(?<!\d)-\s?(?=\d)", "~", seg)))   # tm.key() drops "." and "-"
            got = None
            for s, e, tid in hits[:1]:                                 # the pick is the first team named
                m = re.match(r"[ ,(]*(?:to cover |at |the )?\(?" + NUM, k[e:e + 30])
                if tid in teams.game and m and (game is None or teams.game[tid][0] is game):
                    g, side = teams.game[tid]
                    v = m[1].replace(" ", "").replace("_", ".").replace("~", "-")
                    ml = not v[0] in "+-"
                    got = {"espn_id": g["espn_id"], "type": "moneyline" if ml else "spread", "side": side,
                           "team": g[side], "line": "" if ml else v}
                elif label and tid in teams.game and (game is None or teams.game[tid][0] is game):
                    w = WINNER.match(k[e:e + 30])                     # a labelled pick with no number
                    if w:
                        g, side = teams.game[tid]
                        got = {"espn_id": g["espn_id"], "type": "spread" if w[1] == "cover" else "moneyline",
                               "side": side, "team": g[side], "line": ""}
            t = TOT.search(seg)
            if not got and t and game:
                got = {"espn_id": game["espn_id"], "type": "total", "side": t[1].lower(), "team": "", "line": t[2]}
            if got:
                out.append({**got, "label": label, "excerpt": re.sub(r"\s+", " ", seg).strip()[:140]})
    return out


def settle(picks):
    """One article's picks on one game -> (pick, clarity). Labelled picks beat sentence picks."""
    if not picks:
        return None, ""
    lab = [p for p in picks if p["label"]]
    sides = {("side" if p["type"] != "total" else "total", p["side"]) for p in lab}
    if lab and len({s for k, s in sides if k == "side"}) <= 1 and len({s for k, s in sides if k == "total"}) <= 1:
        order = {"spread": 0, "moneyline": 1, "total": 2}
        return min(reversed(lab), key=lambda p: order[p["type"]]), "clear"
    return (lab or picks)[-1], "check"


def rows_for(it, site, kind, teams, day, stamp, ahead=False):
    base = {"date": day.isoformat(), "pulled_et": stamp, "kind": kind, "site": site, "title": it["title"],
            "url": it["url"], "published_et": f"{it['when']:%Y-%m-%d %H:%M}"}
    blank = {"pick_type": "", "pick_side": "", "pick_team": "", "pick_line": "", "clarity": "", "excerpt": ""}
    game_cols = lambda g: {"espn_id": g["espn_id"], "away": g["away"], "home": g["home"]}
    text = it["body"] or it["desc"]
    if kind == "news":
        _, hits = teams.find(it["title"] + " . " + it["desc"])
        ids = list(dict.fromkeys(t for _, _, t in hits if t in teams.game))[:2]
        return [{**base, **blank, **game_cols(teams.game[t][0]), "pick_team": teams.name(t),
                 "excerpt": it["desc"].replace("\n", " ")[:140]} for t in ids]
    cols = lambda p, c: {"pick_type": p["type"], "pick_side": p["side"], "pick_team": p["team"],
                         "pick_line": p["line"], "clarity": c, "excerpt": p["excerpt"]}
    g = teams.title_game(it["title"])
    if g:
        p, c = settle(read_picks(text, teams, g))
        return [{**base, **game_cols(g), **(cols(p, c) if p else {**blank, "clarity": "check"})}]
    if is_cbb(it) is not True or (ahead and not names_day(it["title"], day)):
        return []                                                      # tomorrow: a roundup must name the date
    by = {}                                                            # a roundup: several games
    for p in read_picks(text, teams):
        by.setdefault(p["espn_id"], []).append(p)
    games = {v[0]["espn_id"]: v[0] for v in teams.game.values()}
    return [{**base, **game_cols(games[e]), **cols(*settle(ps))} for e, ps in by.items()]


# ---------------------------------------------------------------- run
def collect(feeds, teams, fetch, now, day=None):
    day = day or now.date()
    rows, status = [], {}
    for site, url, kind in feeds:
        st = status[site] = {"state": "ok", "items": 0, "matched": 0}
        seen = set()
        try:
            for page in range(1, (MAX_PAGES if kind == "picks" else 1) + 1):
                if fetch.over_budget():
                    st["state"] = "partial (time limit)"
                    break
                try:
                    items = parse_feed(fetch.get(url if page == 1 else f"{url}?paged={page}"))
                except (urllib.error.HTTPError, Blocked):
                    if page == 1:
                        raise
                    break                                              # no older page
                fresh = [i for i in items if i["when"] and i["url"] not in seen and now - i["when"] <= timedelta(hours=MAX_AGE_H)]
                for it in fresh:
                    seen.add(it["url"])
                    if kind == "picks" and (is_cbb(it) is False or other_day(it["title"], day)):
                        continue
                    if kind == "picks" and not it["body"] and teams.title_game(it["title"]) and not fetch.over_budget():
                        try:                                           # feed has only a summary: read the page once
                            it["body"] = plain(fetch.get(it["url"]))
                        except (Blocked, OSError):
                            pass
                    got = rows_for(it, site, kind, teams, day, f"{now:%Y-%m-%dT%H:%M}", day != now.date())
                    st["matched"] += len(got)
                    rows += got
                st["items"] += len(fresh)
                if not fresh or len(fresh) < len(items):
                    break                                              # reached yesterday's items
        except Blocked as e:
            st["state"] = str(e)
        except (OSError, ET.ParseError, ValueError) as e:
            st["state"] = f"error: {type(e).__name__} {str(e)[:80]}"
    return rows, status


ML_MAX = 4.0            # "X to win" counts as a vote on the spread only in games this close


def brief(rows, status, stamp, margins=None, day=None):
    out = [f"# College basketball outside picks{f' for {day}' if day else ''}, pulled {stamp} ET", "",
           "One vote per site per game. 'To win' picks don't count on spreads over 4. 'Check' = the script found the article but not a clearly labelled pick: open it.", "",
           "Sites: " + "; ".join(f"{s} {v['state']} ({v['matched']})" for s, v in status.items()), "",
           "| Game | Away side | Home side | Over / Under | Check these | Player news |", "|---|---|---|---|---|---|"]
    by = {}
    for r in rows:
        by.setdefault(r["espn_id"], []).append(r)
    link = lambda r, extra="": f"[{r['site']}{extra}]({r['url']})"
    def cell(rs):
        return f"**{len({r['site'] for r in rs})}** " + ", ".join(link(r, f" {r['pick_line'] or 'to win'}") for r in rs) if rs else "0"
    for rs in sorted(by.values(), key=lambda v: -len({r["site"] for r in v})):
        big = abs((margins or {}).get(rs[0]["espn_id"], 0)) > ML_MAX
        ok = [r for r in rs if r["kind"] == "picks" and r["clarity"] == "clear"]
        win = [r for r in ok if big and r["pick_type"] == "moneyline"]
        ok = [r for r in ok if r not in win]
        side = {s: [r for r in ok if r["pick_side"] == s] for s in ("away", "home")}
        split = {r["site"] for r in side["away"]} & {r["site"] for r in side["home"]}
        for s in side:                                                 # a site on both sides is no vote
            side[s] = [r for r in side[s] if r["site"] not in split]
        tot = [r for r in ok if r["pick_type"] == "total"]
        chk = [r for r in rs if r["kind"] == "picks" and r["clarity"] != "clear"]
        news = [r for r in rs if r["kind"] == "news"]
        out.append(f"| {rs[0]['away']} @ {rs[0]['home']} | {cell(side['away'])} | {cell(side['home'])} | "
                   + (", ".join(link(r, f" {r['pick_side']} {r['pick_line']}") for r in tot) or "0") + " | "
                   + (", ".join([link(r) for r in chk] + [link(r, f" {r['pick_team']} to win only") for r in win]) + ("; split: " + ", ".join(sorted(split)) if split else "") or "") + " | "
                   + "; ".join(f"[{r['title'].replace('|', '/')}]({r['url']}) {r['published_et'][5:]}" for r in news) + " |")
    return "\n".join(out) + "\n"


def write_csv(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)


def slate_for(day, today):
    """Games on `day`: cbb_pull.py's latest slate for today, its newest night-before preview for tomorrow."""
    paths = [SLATE] if day == today else sorted(glob.glob(os.path.join("data", "cbb", day.isoformat(), "00[0-9][0-9]_slate.csv")))[-1:]
    for p in paths:
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return [g for g in csv.DictReader(f) if g["date"] == day.isoformat()]
    return []


def write_json(path, d):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1)


def injuries(games, fetch, now, day, tag):
    """Covers report for these games -> data/injuries/latest/."""
    os.makedirs(INJ, exist_ok=True)
    stamp = f"{now:%Y-%m-%d %H:%M}"
    ids, missing = {}, []
    for g in games:
        for s in ("away", "home"):
            t = tm.team_id("espn", g[s])
            if t:
                ids[t] = g[s]
            else:
                missing.append(g[s])
    rows, per, st = injuries_pull.run(fetch.get, ids, stamp)
    per.update({m: "not Division I / not matched" for m in missing})
    with open(os.path.join(INJ, f"CBB{tag}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, injuries_pull.FIELDS)
        w.writeheader()
        w.writerows(rows)
    def side(name):
        mine = [f"{r['player']} ({r['pos']}) **{r['status']}**, {r['injury'] or 'no detail'}, {r['reported']}" for r in rows if r["team"] == name]
        return "; ".join(mine) + ("" if per[name] == "ok" else f" [{per[name]}]") if mine else per[name]
    out = [f"# College basketball injuries for {day}, pulled {stamp} ET", "", f"Source: {injuries_pull.URL} ({st['state']})", "",
           "'none listed' = Covers lists no injuries for that team. 'not found' or 'not checked' = unknown, look it up.", "",
           "| Game | Away | Home |", "|---|---|---|"]
    out += [f"| {g['away']} @ {g['home']} {g['tip_et']} | {side(g['away'])} | {side(g['home'])} |" for g in games]
    with open(os.path.join(INJ, f"CBB{tag}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    write_json(os.path.join(INJ, f"status{tag}.json"), {"pulled_et": stamp, "date": day.isoformat(), "games": len(games), **st})
    return st


def one_day(day, fetch, now):
    today = now.date()
    tag = "" if day == today else "_tomorrow"
    stamp, latest = f"{now:%Y-%m-%d %H:%M}", os.path.join(OUT, "latest")
    os.makedirs(latest, exist_ok=True)
    games = slate_for(day, today)
    if not games:
        write_json(os.path.join(latest, f"status{tag}.json"), {"pulled_et": stamp, "date": day.isoformat(), "error": "no slate for this date"})
        return None
    rows, status = collect(FEEDS, Teams(games), fetch, now, day)
    old, prev = [], os.path.join(latest, f"CBB{tag}.csv")              # keep what earlier pulls for this date found
    if os.path.exists(prev):
        with open(prev, encoding="utf-8") as f:
            old = [r for r in csv.DictReader(f) if r["date"] == day.isoformat()]
    merged = {(r["url"], r["espn_id"], r["pick_team"] if r["kind"] == "news" else ""): r for r in old + rows}
    write_csv(os.path.join(OUT, day.isoformat(), (f"{now:%H%M}" if not tag else f"00{now:%H}") + "_CBB.csv"), rows)
    write_csv(prev, list(merged.values()))
    with open(os.path.join(latest, f"CBB{tag}.md"), "w", encoding="utf-8") as f:
        f.write(brief(list(merged.values()), status, stamp, {g["espn_id"]: float(g["cur_home_margin"] or 0) for g in games}, day))
    try:
        inj = injuries(games, fetch, now, day, tag)
    except Exception as e:                                             # injuries must never cost us the picks
        inj = {"state": f"error: {type(e).__name__} {str(e)[:100]}"}
        write_json(os.path.join(INJ, f"status{tag}.json"), {"pulled_et": stamp, "date": day.isoformat(), **inj})
    write_json(os.path.join(latest, f"status{tag}.json"),
               {"pulled_et": stamp, "date": day.isoformat(), "games_on_slate": len(games), "articles": len(merged),
                "games_with_articles": len({r["espn_id"] for r in merged.values()}), "sites": status, "injuries": inj["state"]})
    print(day, json.dumps(status, indent=1), "injuries:", json.dumps(inj))
    return any(v["state"].startswith(("ok", "partial")) for v in status.values())


def main(fetch=None, now=None):
    now, fetch = now or datetime.now(TZ), fetch or Fetcher()
    done = [one_day(now.date() + timedelta(days=n), fetch, now) for n in (0, 1)]
    return 0 if any(done) else 2


if __name__ == "__main__":
    sys.exit(main())
