#!/usr/bin/env python3
"""Run the pulls on a clock inside one long GitHub Actions job.

GitHub's own cron schedule never fired for this repo, so .github/workflows/loop.yml
runs this script for ~5.5 hours and then starts the next loop run itself.

Pulls are timed to feed the scheduled Claude tasks (all ET). VSiN was dropped on Nov 14, 2026
(it doesn't allow scripted access); lines now come from ESPN's public scoreboard feed
(DraftKings open + current, espn_lines.py), which runs here on GitHub's servers. Every lines
pull is followed by dk_splits.py (DK Network handle/bets for every NFL and CFB game, joined to
those lines, with the rubric flags; written to data/splits/latest/).
  9:09 AM daily          lines + scores: morning baseline; finals for recent NFL/CFB/NBA games
  12:39 PM daily         (also scores: second finals pass)
  9:59 AM Sat/Sun        lines: for the 10:13 AM weekend final check
  12:39 PM daily         lines: midday point on the path
  3:29 PM daily          lines + TeamRankings: for the 3:45 PM NFL & CFB scan
  5:39 PM daily          lines: for the 5:52 PM evening analysis
  7:44 PM daily          lines + books + CBB + tomorrow's CBB preview (for the 8:13 PM bets run)
  10:41 AM, 1:44 PM, 3:29 PM, 5:44 PM, 7:44 PM, 10:41 PM  CBB model slate (cbb_pull.py). The extra
                         afternoon/evening snapshots give every tip window a pre-tip line + splits read
                         (the last snapshot before tip is the close used for grading).
Edit SLOTS below to change them.

After each pull it refreshes data/latest/ (publish_gist.py --write-dir), commits
and pushes. A failed pull or push is logged and the loop carries on.
Set LOOP_MINUTES to change how long one run lasts (default 330).
"""
import glob, os, shutil, subprocess, sys, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
# (hour, minute, weekdays or None for every day, kinds); weekday 5 = Sat, 6 = Sun
SLOTS = [
    (9, 9, None, ["lines", "scores"]),     # + finals for yesterday's games (data/results/)
    (9, 59, {5, 6}, ["lines"]),
    (12, 39, None, ["lines", "scores"]),   # second finals pass (late West Coast games, ESPN lag)
    (13, 44, None, ["cbb", "picks"]),        # CBB snapshot before the early-afternoon tips (weekend noon-3 PM games)
    (15, 29, None, ["lines", "tr", "books", "cbb"]),   # + books (FD/Novig/Pinnacle) + CBB before 4-6 PM tips
    (17, 39, None, ["lines"]),
    (7, 4, None, ["lines", "books_cbb", "cbb", "picks"]),   # read by the 7:15 AM CBB scan: lines, DK splits, FanDuel/Novig, picks, injuries
    (10, 41, None, ["books_cbb", "cbb", "picks"]),   # picks = free articles + player news from RSS feeds
    (17, 44, None, ["cbb", "picks"]),        # after the 5:39 lines pull; read by the 5:57 PM CBB pre-tip task
    (19, 44, None, ["lines", "books", "cbb", "cbb_tomorrow"]),   # + tomorrow's CBB preview for the 8:13 PM bets scan  # last read before the 9 PM tips (lines + DK splits + books + CBB)
    (22, 41, None, ["lines", "cbb", "cbb_tomorrow", "picks"]),   # read by the 11 PM CBB scan:  # closing lines for grading + tomorrow's CBB openers
]
RUN_FOR = timedelta(minutes=int(os.environ.get("LOOP_MINUTES", "330")))


def slots_after(now):
    """Next scheduled (time, kinds) after `now`, scanning minute by minute (cheap: <= 2 days)."""
    t = now.replace(second=0, microsecond=0) + timedelta(minutes=1)
    for _ in range(2 * 24 * 60 + 1):
        for hour, minute, days, kinds in SLOTS:
            if (t.hour, t.minute) == (hour, minute) and (days is None or t.weekday() in days):
                return t, kinds
        t += timedelta(minutes=1)
    raise RuntimeError("no slot found")


def sh(*cmd):
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd).returncode


# WebFetch (the cloud tasks' reader) caches a fixed URL for days and ignores ?t=, so a task asking
# for data/splits/latest/status.json can get last week's copy. Each slot also writes the small
# status/brief files to a path that is new every pull: data/snap/<date>/<HHMM of the slot>/.
SNAP = {"data/splits/latest/status.json": "splits_status.json", "data/cbb/latest/status.json": "cbb_status.json",
        "data/cbb/latest/brief.md": "cbb_brief.md", "data/cbb/latest/calibration.md": "cbb_calibration.md",
        "data/lines_status.json": "lines_status.json", "data/tr_status.json": "tr_status.json",
        "data/results/status.json": "results_status.json", "data/books/status.json": "books_status.json",
        "data/cbb/latest/brief_tomorrow.md": "cbb_brief_tomorrow.md",
        "data/picks/latest/CBB.md": "picks_CBB.md", "data/picks/latest/status.json": "picks_status.json",
        "data/picks/latest/CBB_tomorrow.md": "picks_CBB_tomorrow.md", "data/picks/latest/status_tomorrow.json": "picks_status_tomorrow.json",
        "data/injuries/latest/CBB.md": "injuries_CBB.md", "data/injuries/latest/CBB_tomorrow.md": "injuries_CBB_tomorrow.md"}


def snapshot(when, kinds):
    out = os.path.join("data", "snap", when.strftime("%Y-%m-%d"), when.strftime("%H%M"))
    os.makedirs(out, exist_ok=True)
    srcs = dict(SNAP)
    for p in glob.glob("data/splits/latest/brief_*.md"):
        srcs[p] = "splits_" + os.path.basename(p)
    for p in glob.glob("data/books/latest/board_*.md"):
        srcs[p] = "books_" + os.path.basename(p)
    n = 0
    for src, name in srcs.items():
        fresh = os.path.exists(src) and os.path.getmtime(src) >= when.timestamp() - 60
        if fresh:                      # only files this slot actually rewrote
            shutil.copyfile(src, os.path.join(out, name)); n += 1
    with open(os.path.join(out, "README.md"), "w") as f:
        f.write(f"Snapshot of slot {when:%Y-%m-%d %H:%M} ET ({'+'.join(kinds)}): {n} files.\n")


def save(label):
    """Commit + push via save_pull.py: own files first, then rebuild data/latest/ on top of
    the newest main, so overlapping jobs can't conflict (see save_pull.py)."""
    sh(sys.executable, "save_pull.py", label)


# The loop reads SLOTS once at start, but save_pull.py pulls the newest main after every slot, so
# an edit to this file pushed mid-run lands on disk while the old schedule keeps running (Dec 2:
# the 4:54 PM upload added cbb_tomorrow to 7:44 PM, but the run that started earlier skipped it).
# After each save, restart this script if it changed on disk, keeping the same end time.
HERE = os.path.abspath(__file__)


def file_hash(path):
    import hashlib
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


LOADED_HASH = file_hash(HERE)


def restart_if_changed(deadline):
    try:
        if file_hash(HERE) == LOADED_HASH:
            return
    except OSError:
        return
    print("loop_pull.py changed on disk (new code pulled): restarting with the new schedule", flush=True)
    os.environ["LOOP_DEADLINE"] = deadline.isoformat()
    os.execv(sys.executable, [sys.executable, HERE] + sys.argv[1:])


def main():
    carried = os.environ.pop("LOOP_DEADLINE", None)   # set by restart_if_changed: keep the run's end time
    deadline = datetime.fromisoformat(carried) if carried else datetime.now(ET) + RUN_FOR
    print(f"loop until {deadline:%H:%M} ET", flush=True)
    while True:
        when, kinds = slots_after(datetime.now(ET))
        if when > deadline:
            # Sleep out the rest of this run before handing off, so overnight gaps
            # don't turn into a burst of back-to-back short runs.
            rest = (deadline - datetime.now(ET)).total_seconds()
            print(f"next slot {when:%H:%M} ET is after this run ends; sleeping {max(rest, 0) / 60:.0f} min, then handing off", flush=True)
            time.sleep(max(0, rest))
            return 0
        wait = (when - datetime.now(ET)).total_seconds()
        print(f"sleeping {wait / 60:.0f} min until {when:%H:%M} ET for {'+'.join(kinds)}", flush=True)
        time.sleep(max(0, wait))
        if "lines" in kinds:
            sh(sys.executable, "espn_lines.py")
            sh(sys.executable, "dk_splits.py")       # DK Network splits for every NFL/CFB game, joined to these lines
        if "scores" in kinds:
            sh(sys.executable, "scores_pull.py", "8")   # NFL/CFB/NBA finals + closes for the last 8 days
        if "tr" in kinds:
            sh(sys.executable, "teamrankings_pull.py")
        if "books" in kinds:
            sh(sys.executable, "books_pull.py", "NFL", "CFB", "CBB")   # The Odds API, 2 credits per sport
        if "books_cbb" in kinds:
            sh(sys.executable, "books_pull.py", "CBB")
        if "cbb" in kinds:
            sh(sys.executable, "cbb_pull.py")        # exit 2 = no slate possible; logged, loop continues
        if "cbb_tomorrow" in kinds:
            sh(sys.executable, "cbb_pull.py", "--tomorrow")   # tomorrow's openers -> data/cbb/<date>/0000_slate.csv
        if "picks" in kinds:                         # after cbb: needs today's slate
            sh(sys.executable, "picks_pull.py")      # outside picks + player news; never stops the loop
        try:
            snapshot(when, kinds)
        except Exception as e:
            print(f"snapshot failed: {e}", flush=True)
        names = {"lines": "Lines pull", "scores": "Scores pull", "books_cbb": "Books pull", "tr": "TeamRankings pull", "cbb": "CBB pull", "picks": "Picks pull"}
        save("Pipeline pull" if len(kinds) > 1 else names[kinds[0]])
        restart_if_changed(deadline)


if __name__ == "__main__":
    sys.exit(main())
