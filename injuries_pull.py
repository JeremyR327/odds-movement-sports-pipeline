#!/usr/bin/env python3
"""College basketball injury report from Covers' public injuries page (one page, every Division I team).

picks_pull.py runs this after the picks, with the same polite reader: it says who it is, follows
robots.txt, reads the page once, and stops if the site refuses.

The page prints how many injuries each team has. That count is checked against the rows read, so a
layout change shows up as "count mismatch" or "layout not recognised" instead of a false "healthy".
A team missing from the report is "not found", never "no injuries".
"""
import re

import team_match as tm

URL = "https://www.covers.com/sport/basketball/ncaab/injuries"
FIELDS = ["pulled_et", "espn_id", "team", "player", "pos", "status", "injury", "reported", "note"]
MIN_TEAMS = 250
STATUS = r"(Out(?: For (?:The )?Season| Indefinitely)?|Doubtful|Questionable|Probable|Day[- ]To[- ]Day|Suspended|Game[- ]Time Decision|GTD)"
ROW = re.compile(r"(?P<name>[A-Z][^\n]{1,40}?)\s+(?P<pos>(?:[GFC]|PG|SG|SF|PF)(?:[-/][GFC])?)\s+(?P<status>" + STATUS[1:-1]
                 + r")\s*(?:-\s*(?P<what>[^\n(]*?))?\s*\(\s*(?P<date>(?:\w{3},? )?\w{3} \d{1,2})\s*\)\s*(?P<note>[^\n]*)", re.I)
# Covers headings that no reviewed spelling covers -> ESPN name.
COVERS_NAMES = {"University at Albany Great Danes": "UAlbany", "Central Connecticut State Blue Devils": "Central Connecticut",
                "Delaware Fightin' Blue Hens": "Delaware", "FDU Knights": "Fairleigh Dickinson",
                "North Carolina State Wolfpack": "NC State"}
COUNT = re.compile(r"\((\d{1,2})\)\s*$")
NONE = re.compile(r"no injuries to report", re.I)


def text_of(raw):
    import html
    t = re.sub(r"(?is)<(script|style|svg|noscript)\b.*?</\1>", " ", raw)
    t = re.sub(r"(?i)</?(p|br|li|h[1-6]|div|tr|td|th|ul|ol|table|tbody|thead|section|a)\b[^>]*>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("–", "-").replace("\xa0", " ")
    return "\n".join(x for x in (re.sub(r"\s+", " ", ln).strip() for ln in t.split("\n")) if x)


def all_names():
    """tm.key(name) -> ESPN team id for every reviewed spelling."""
    out = {}
    for src, names in tm._load().items():
        if src != "espn_abbr":
            for k, tid in names.items():
                out.setdefault(k, tid)
    for covers, espn in COVERS_NAMES.items():
        out[tm.key(covers)] = tm.team_id("espn", espn)
    return out


def parse(raw):
    """-> ({team_id: {"count": n or None, "rows": [...]}}, text headings that look like teams but didn't match)"""
    names, lines = all_names(), text_of(raw).split("\n")
    heads, unknown = [], []
    for i, ln in enumerate(lines):
        c = COUNT.search(ln)
        bare = COUNT.sub("", ln).strip()
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        alone = re.fullmatch(r"\((\d{1,2})\)", nxt)             # the count on its own line
        n = int(c[1]) if c and bare else int(alone[1]) if alone else None
        if n is None:                                            # only a name followed by its count is a heading
            continue
        options = [bare]
        if i and not c:
            options.append(lines[i - 1] + " " + bare)            # "Alabama" / "Crimson Tide" on two lines
        elif i:
            options.append(lines[i - 1] + " " + bare)
        tid = next((names[tm.key(o)] for o in reversed(options) if tm.key(o) in names), None)
        if tid is None:                                          # "Akron Zips": longest school name that starts it
            k = tm.key(bare)
            hit = max((a for a in names if k.startswith(a + " ") and len(k.split()) - len(a.split()) <= 2), key=len, default=None)
            rest = k[len(hit):].split() if hit else []
            if hit and not set(rest) & {"st", "tech", "a", "m", "central", "southern", "northern", "eastern", "western", "upstate"}:
                tid = names[hit]
        if tid is None:
            unknown.append(bare)
        heads.append((i, tid, n))
    out = {}
    for j, (i, tid, n) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        if tid is None:
            continue
        block = "\n".join(lines[i + 1:end])
        rows = [{"player": m["name"].strip(), "pos": m["pos"].upper(), "status": m["status"].strip(),
                 "injury": (m["what"] or "").strip(), "reported": m["date"], "note": m["note"].strip()[:140]}
                for m in ROW.finditer(block)]
        out[tid] = {"count": n, "rows": rows}
    return out, unknown


def run(get, teams_by_slate, stamp):
    """teams_by_slate: {espn team id: ESPN name} for the games asked about.
    -> (rows, {team name: 'ok' | 'none listed' | problem}, status dict)"""
    try:
        rep, unknown = parse(get(URL))
    except Exception as e:
        return [], {t: "not checked" for t in teams_by_slate.values()}, {"state": str(e)[:120] or type(e).__name__}
    if len(rep) < MIN_TEAMS:
        return [], {t: "not checked" for t in teams_by_slate.values()}, {
            "state": f"layout not recognised ({len(rep)} teams read)", "unknown": unknown[:10]}
    rows, per, bad = [], {}, []
    for tid, name in teams_by_slate.items():
        r = rep.get(tid)
        if not r:
            per[name] = "not found"
            continue
        if len(r["rows"]) != r["count"]:
            per[name] = f"count mismatch (page says {r['count']}, read {len(r['rows'])})"
            bad.append(name)
        else:
            per[name] = "ok" if r["rows"] else "none listed"
        rows += [{"pulled_et": stamp, "espn_id": tid, "team": name, **x} for x in r["rows"]]
    total, read = sum(r["count"] for r in rep.values()), sum(len(r["rows"]) for r in rep.values())
    return rows, per, {"state": "ok" if read >= 0.95 * total else f"partial ({read} of {total} rows read)",
                       "teams_on_page": len(rep), "injuries_on_page": total, "rows_read": read,
                       "slate_teams_not_found": [n for n, v in per.items() if v == "not found"],
                       "slate_teams_mismatch": bad, "unknown_headings": unknown[:15]}
