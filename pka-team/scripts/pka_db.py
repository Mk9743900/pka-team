#!/usr/bin/env python3
"""
pka_db.py - the small database behind your Personal Knowledge Assistant.

Uses only Python's standard library (sqlite3, json, argparse), so it works
on macOS and Windows with nothing to install.

Every command takes --root, the path of your PKA folder. The database lives
at <root>/data/pka.db.

Commands
  init                         create folders + database (safe to re-run)
  add-item     --file x.json   add one indexed document
  add-contact  --file x.json   add a person
  add-project  --file x.json   add a project
  add-journal  --file x.json   add a journal entry
  update-project --name N [--phase P] [--status S] [--notes T] [--plan-path F]
  search       --query "text"  search everything
  list         --table items   list rows (items|contacts|projects|journal|log)
  stats                        counts per table and per category
  log          --agent A --task "..." [--status done] [--project P]
  post         --from A --to B --kind update --text "..." [--project P]
  messages     [--to B] [--project P] [--unread] [--short]
  request-approval --step "..." [--details] [--est-cost] [--by] [--project]
  approvals    [--status pending|approved|rejected|changes|all] [--project]
  decide       --id N --status approved|rejected|changes [--note "..."]
  export-project --slug S       zip a project for handover
  estimate     --agent A --task T [--model haiku|sonnet|opus] [--inputs f1 f2] [--project P]
  track        --id N --tokens 18.4k --duration "1m 40s" [--tool-uses 12]
  usage-report [--by agent|project] [--project P]
  dashboard                    write <root>/dashboard.html (open in a browser)

JSON input comes from a file (not the command line) because quoting JSON
in Windows terminals is painful.
"""
import argparse
import datetime as dt
import html
import json
import os
import sqlite3
import sys

FOLDERS = ["inbox", "library", "data", "team", "outputs", "projects",
           "company", "handover", "inbox/_failed"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    category    TEXT,
    path        TEXT,
    original_name TEXT,
    summary     TEXT,
    tags        TEXT,
    people      TEXT,
    item_date   TEXT,
    added_at    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS contacts (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL,
    role      TEXT,
    email     TEXT,
    phone     TEXT,
    notes     TEXT,
    added_at  TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS projects (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL,
    track     TEXT,
    client    TEXT,
    phase     TEXT,
    status    TEXT DEFAULT 'planning',
    goal      TEXT,
    plan_path TEXT,
    notes     TEXT,
    added_at  TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS journal (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    entry_date  TEXT NOT NULL,
    text        TEXT NOT NULL,
    mood        TEXT,
    tags        TEXT,
    added_at    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS log (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    agent     TEXT NOT NULL,
    task      TEXT NOT NULL,
    status    TEXT DEFAULT 'done',
    project   TEXT,
    at        TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    project     TEXT,
    from_agent  TEXT NOT NULL,
    to_agent    TEXT NOT NULL,
    kind        TEXT DEFAULT 'update',
    text        TEXT NOT NULL,
    is_read     INTEGER DEFAULT 0,
    at          TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS usage (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    project         TEXT,
    agent           TEXT NOT NULL,
    task            TEXT NOT NULL,
    model           TEXT,
    est_tokens      INTEGER,
    est_minutes     REAL,
    est_basis       TEXT,
    actual_tokens   INTEGER,
    actual_minutes  REAL,
    tool_uses       INTEGER,
    status          TEXT DEFAULT 'estimated',
    at              TEXT NOT NULL,
    done_at         TEXT
);
CREATE TABLE IF NOT EXISTS read_marks (
    agent    TEXT PRIMARY KEY,
    last_id  INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS approvals (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    project       TEXT,
    step          TEXT NOT NULL,
    details       TEXT,
    est_cost      TEXT,
    requested_by  TEXT NOT NULL,
    status        TEXT DEFAULT 'pending',
    ceo_note      TEXT,
    requested_at  TEXT NOT NULL,
    decided_at    TEXT
);
"""

FIELDS = {
    "items": ["title", "category", "path", "original_name", "summary",
              "tags", "people", "item_date"],
    "contacts": ["name", "role", "email", "phone", "notes"],
    "projects": ["name", "track", "client", "phase", "status", "goal",
                 "plan_path", "notes"],
    "journal": ["entry_date", "text", "mood", "tags"],
}
REQUIRED = {"items": "title", "contacts": "name", "projects": "name",
            "journal": "text"}
SEARCH_COLS = {
    "items": ["title", "category", "summary", "tags", "people", "original_name"],
    "contacts": ["name", "role", "email", "notes"],
    "projects": ["name", "track", "client", "goal", "notes"],
    "journal": ["text", "tags"],
}


def now():
    return dt.datetime.now().isoformat(timespec="seconds")


def connect(root):
    os.makedirs(os.path.join(root, "data"), exist_ok=True)
    con = sqlite3.connect(os.path.join(root, "data", "pka.db"))
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    # upgrade older databases (column added in v1.1)
    cols = [r[1] for r in con.execute("PRAGMA table_info(log)")]
    if "project" not in cols:
        con.execute("ALTER TABLE log ADD COLUMN project TEXT")
    return con


def out(obj):
    sys.stdout.write(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def as_text(value):
    if isinstance(value, (list, tuple)):
        return ", ".join(str(v) for v in value)
    return value


def cmd_init(a):
    for f in FOLDERS:
        os.makedirs(os.path.join(a.root, f), exist_ok=True)
    connect(a.root).close()
    out({"ok": True, "root": os.path.abspath(a.root), "folders": FOLDERS,
         "database": os.path.join("data", "pka.db")})


def cmd_add(table):
    def run(a):
        with open(a.file, encoding="utf-8") as fh:
            data = json.load(fh)
        rows = data if isinstance(data, list) else [data]
        con = connect(a.root)
        ids = []
        for row in rows:
            if not row.get(REQUIRED[table]):
                out({"ok": False, "error": f"'{REQUIRED[table]}' is required",
                     "row": row})
                sys.exit(1)
            if table == "journal" and not row.get("entry_date"):
                row["entry_date"] = dt.date.today().isoformat()
            cols = [c for c in FIELDS[table] if c in row]
            vals = [as_text(row[c]) for c in cols]
            cols.append("added_at")
            vals.append(now())
            cur = con.execute(
                f"INSERT INTO {table} ({', '.join(cols)}) "
                f"VALUES ({', '.join('?' * len(cols))})", vals)
            ids.append(cur.lastrowid)
        con.commit()
        con.close()
        out({"ok": True, "table": table, "ids": ids})
    return run


def cmd_update_project(a):
    con = connect(a.root)
    sets, vals = [], []
    for col in ("phase", "status", "notes", "plan_path"):
        v = getattr(a, col)
        if v is not None:
            sets.append(f"{col} = ?")
            vals.append(v)
    if not sets:
        out({"ok": False, "error": "nothing to update"})
        sys.exit(1)
    cur = con.execute(f"UPDATE projects SET {', '.join(sets)} WHERE name = ?",
                      vals + [a.name])
    con.commit()
    con.close()
    out({"ok": cur.rowcount > 0, "updated": cur.rowcount})


def cmd_search(a):
    con = connect(a.root)
    q = f"%{a.query}%"
    results = {}
    for table, cols in SEARCH_COLS.items():
        where = " OR ".join(f"{c} LIKE ?" for c in cols)
        rows = con.execute(
            f"SELECT * FROM {table} WHERE {where} ORDER BY id DESC LIMIT ?",
            [q] * len(cols) + [a.limit]).fetchall()
        if rows:
            results[table] = [dict(r) for r in rows]
    con.close()
    out({"query": a.query, "results": results,
         "total": sum(len(v) for v in results.values())})


def cmd_list(a):
    if a.table not in ("items", "contacts", "projects", "journal", "log",
                       "messages", "approvals", "usage"):
        out({"ok": False, "error": "unknown table"})
        sys.exit(1)
    con = connect(a.root)
    rows = con.execute(f"SELECT * FROM {a.table} ORDER BY id DESC LIMIT ?",
                       [a.limit]).fetchall()
    con.close()
    out([dict(r) for r in rows])


def cmd_stats(a):
    con = connect(a.root)
    counts = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("items", "contacts", "projects", "journal", "log",
                        "messages")}
    counts["approvals_pending"] = con.execute(
        "SELECT COUNT(*) FROM approvals WHERE status = 'pending'").fetchone()[0]
    cats = {r[0] or "uncategorised": r[1] for r in con.execute(
        "SELECT category, COUNT(*) FROM items GROUP BY category ORDER BY 2 DESC")}
    con.close()
    inbox = os.path.join(a.root, "inbox")
    waiting = 0
    if os.path.isdir(inbox):
        waiting = len([f for f in os.listdir(inbox)
                       if os.path.isfile(os.path.join(inbox, f))
                       and not f.startswith(".")])
    out({"counts": counts, "items_by_category": cats,
         "inbox_waiting": waiting})


def cmd_log(a):
    con = connect(a.root)
    con.execute("INSERT INTO log (agent, task, status, project, at) "
                "VALUES (?,?,?,?,?)", [a.agent, a.task, a.status, a.project, now()])
    con.commit()
    con.close()
    out({"ok": True})


MSG_KINDS = ("update", "question", "blocker", "handoff", "decision", "review")


def cmd_post(a):
    if a.kind not in MSG_KINDS:
        out({"ok": False, "error": f"kind must be one of {MSG_KINDS}"})
        sys.exit(1)
    con = connect(a.root)
    cur = con.execute(
        "INSERT INTO messages (project, from_agent, to_agent, kind, text, at) "
        "VALUES (?,?,?,?,?,?)",
        [a.project, a.sender, a.to, a.kind, a.text.strip()[:600], now()])
    con.commit()
    con.close()
    out({"ok": True, "id": cur.lastrowid})


def cmd_messages(a):
    """Read messages. --to X --unread returns only X's new mail (direct + 'all')
    since X last read, then moves X's read marker forward."""
    con = connect(a.root)
    where, vals = [], []
    if a.to:
        where.append("(to_agent = ? OR to_agent = 'all')")
        vals.append(a.to)
    if a.project:
        where.append("project = ?")
        vals.append(a.project)
    if a.unread and a.to:
        mark = con.execute("SELECT last_id FROM read_marks WHERE agent = ?",
                           [a.to]).fetchone()
        where.append("id > ?")
        vals.append(mark[0] if mark else 0)
    sql = "SELECT * FROM messages"
    if where:
        sql += " WHERE " + " AND ".join(where)
    rows = [dict(r) for r in con.execute(sql + " ORDER BY id DESC LIMIT ?",
                                         vals + [a.limit])]
    if a.unread and a.to and rows:
        con.execute("INSERT INTO read_marks (agent, last_id) VALUES (?, ?) "
                    "ON CONFLICT(agent) DO UPDATE SET last_id = excluded.last_id",
                    [a.to, max(r["id"] for r in rows)])
        con.commit()
    con.close()
    rows.reverse()  # oldest first reads like a chat
    if a.short:
        for r in rows:
            sys.stdout.write(f"#{r['id']} [{r['kind']}] {r['from_agent']} -> "
                             f"{r['to_agent']}: {r['text']}\n")
        if not rows:
            sys.stdout.write("(no messages)\n")
    else:
        out(rows)


def cmd_request_approval(a):
    con = connect(a.root)
    cur = con.execute(
        "INSERT INTO approvals (project, step, details, est_cost, requested_by, "
        "requested_at) VALUES (?,?,?,?,?,?)",
        [a.project, a.step, a.details, a.est_cost, a.by, now()])
    con.commit()
    con.close()
    out({"ok": True, "approval_id": cur.lastrowid, "status": "pending"})


def cmd_approvals(a):
    con = connect(a.root)
    sql, vals = "SELECT * FROM approvals", []
    conds = []
    if a.status != "all":
        conds.append("status = ?")
        vals.append(a.status)
    if a.project:
        conds.append("project = ?")
        vals.append(a.project)
    if conds:
        sql += " WHERE " + " AND ".join(conds)
    rows = [dict(r) for r in con.execute(sql + " ORDER BY id LIMIT ?",
                                         vals + [a.limit])]
    con.close()
    out(rows)


def cmd_decide(a):
    if a.status not in ("approved", "rejected", "changes"):
        out({"ok": False, "error": "status must be approved, rejected or changes"})
        sys.exit(1)
    con = connect(a.root)
    cur = con.execute("UPDATE approvals SET status = ?, ceo_note = ?, decided_at = ? "
                      "WHERE id = ?", [a.status, a.note, now(), a.id])
    con.commit()
    con.close()
    out({"ok": cur.rowcount > 0, "id": a.id, "status": a.status})


def cmd_export_project(a):
    """Zip a project for handover: its folder + its database rows as JSON."""
    import zipfile
    slug = a.slug
    proj_dir = os.path.join(a.root, "projects", slug)
    if not os.path.isdir(proj_dir):
        out({"ok": False, "error": f"projects/{slug} not found"})
        sys.exit(1)
    con = connect(a.root)
    name = a.name or slug
    data = {
        "exported_at": now(),
        "project": [dict(r) for r in con.execute(
            "SELECT * FROM projects WHERE name = ? OR plan_path LIKE ?",
            [name, f"%projects/{slug}/%"])],
        "messages": [dict(r) for r in con.execute(
            "SELECT * FROM messages WHERE project IN (?, ?) ORDER BY id", [name, slug])],
        "approvals": [dict(r) for r in con.execute(
            "SELECT * FROM approvals WHERE project IN (?, ?) ORDER BY id", [name, slug])],
        "activity": [dict(r) for r in con.execute(
            "SELECT * FROM log WHERE project IN (?, ?) ORDER BY id", [name, slug])],
        "token_usage": [dict(r) for r in con.execute(
            "SELECT * FROM usage WHERE project IN (?, ?) ORDER BY id", [name, slug])],
    }
    con.close()
    os.makedirs(os.path.join(a.root, "handover"), exist_ok=True)
    stamp = dt.date.today().isoformat()
    dest = os.path.join(a.root, "handover", f"{slug}-handover-{stamp}.zip")
    count = 0
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _dirs, files in os.walk(proj_dir):
            for f in files:
                full = os.path.join(base, f)
                rel = os.path.relpath(full, proj_dir)
                z.write(full, os.path.join(slug, rel))
                count += 1
        z.writestr(os.path.join(slug, "history.json"),
                   json.dumps(data, indent=2, ensure_ascii=False))
        # make the package self-sufficient for another team or AI tool
        extras = [(os.path.join(a.root, "AGENTS.md"), "AGENTS.md"),
                  (os.path.join(a.root, "company", "org-chart.md"), "org-chart.md"),
                  (os.path.abspath(__file__), os.path.join("scripts", "pka_db.py"))]
        agents_dir = os.path.join(a.root, ".claude", "agents")
        if os.path.isdir(agents_dir):
            extras += [(os.path.join(agents_dir, f), os.path.join("roles", f))
                       for f in os.listdir(agents_dir) if f.endswith(".md")]
        for src, rel in extras:
            if os.path.isfile(src):
                z.write(src, os.path.join(slug, rel))
                count += 1
    out({"ok": True, "zip": os.path.abspath(dest), "files": count + 1,
         "messages": len(data["messages"]), "approvals": len(data["approvals"])})


# ---------- token + time tracker ----------
# Starting guesses per model tier (tokens per task, minutes per task).
# These are only used until an agent has 3+ finished tasks; after that the
# estimator uses that agent's own history (median), which is far more accurate.
BASE = {"haiku": (15000, 1.5), "sonnet": (30000, 3.0), "opus": (45000, 5.0)}


def _median(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def _input_tokens(paths):
    total = 0
    for p in paths or []:
        if os.path.isfile(p):
            total += os.path.getsize(p) // 4  # ~4 bytes per token for text
    return total


def cmd_estimate(a):
    con = connect(a.root)
    model = (a.model or "sonnet").lower()
    hist = con.execute(
        "SELECT actual_tokens, actual_minutes FROM usage WHERE agent = ? "
        "AND actual_tokens IS NOT NULL ORDER BY id DESC LIMIT 20",
        [a.agent]).fetchall()
    inp = _input_tokens(a.inputs)
    if len(hist) >= 3:
        tok = _median([h[0] for h in hist])
        mins = _median([h[1] or 0 for h in hist])
        basis = f"median of {a.agent}'s last {len(hist)} tasks"
    else:
        tok, mins = BASE.get(model, BASE["sonnet"])
        basis = f"starting guess for {model} ({len(hist)} past tasks)"
    # reading inputs costs tokens; very large inputs also take longer
    tok = int(tok + inp)
    mins = round(mins + inp / 50000, 1)
    cur = con.execute(
        "INSERT INTO usage (project, agent, task, model, est_tokens, est_minutes, "
        "est_basis, at) VALUES (?,?,?,?,?,?,?,?)",
        [a.project, a.agent, a.task, model, tok, mins, basis, now()])
    con.commit()
    con.close()
    out({"ok": True, "usage_id": cur.lastrowid, "agent": a.agent,
         "est_tokens": tok, "est_minutes": mins, "input_tokens": inp,
         "basis": basis})


def _parse_tokens(v):
    v = str(v).lower().replace(",", "").replace("tokens", "").strip()
    if v.endswith("k"):
        return int(float(v[:-1]) * 1000)
    if v.endswith("m"):
        return int(float(v[:-1]) * 1000000)
    return int(float(v))


def _parse_minutes(v):
    v = str(v).lower().replace(" ", "")
    if "m" in v and not v.endswith("min"):
        m, _, rest = v.partition("m")
        secs = float(rest.rstrip("s") or 0)
        return round(float(m or 0) + secs / 60, 2)
    if v.endswith("s"):
        return round(float(v[:-1]) / 60, 2)
    return round(float(v.replace("min", "")), 2)


def _parse_duration(v):
    """'1m 34s' / '94s' / '2m' / '1h 5m' -> minutes. A bare number is refused,
    so seconds can never be mistaken for minutes again."""
    import re
    v = str(v).lower().strip()
    parts = re.findall(r"([\d.]+)\s*(h|m|s)", v)
    if not parts or re.sub(r"[\d.\s]*(h|m|s)", "", v).strip():
        out({"ok": False, "error": f"duration '{v}' needs units, e.g. '94s' or '1m 34s'"})
        sys.exit(1)
    mult = {"h": 60, "m": 1, "s": 1 / 60}
    return round(sum(float(n) * mult[u] for n, u in parts), 2)


def cmd_track(a):
    con = connect(a.root)
    tok = _parse_tokens(a.tokens)
    if a.duration:
        mins = _parse_duration(a.duration)
    else:
        mins = _parse_minutes(a.minutes) if a.minutes else None
    if a.id:
        cur = con.execute(
            "UPDATE usage SET actual_tokens = ?, actual_minutes = ?, tool_uses = ?, "
            "status = 'done', done_at = ? WHERE id = ?",
            [tok, mins, a.tool_uses, now(), a.id])
        row_id = a.id if cur.rowcount else None
    else:
        if not a.agent or not a.task:
            out({"ok": False, "error": "give --id, or --agent and --task"})
            sys.exit(1)
        cur = con.execute(
            "INSERT INTO usage (project, agent, task, model, actual_tokens, "
            "actual_minutes, tool_uses, status, at, done_at) "
            "VALUES (?,?,?,?,?,?,?,'done',?,?)",
            [a.project, a.agent, a.task, a.model, tok, mins, a.tool_uses, now(), now()])
        row_id = cur.lastrowid
    con.commit()
    r = con.execute("SELECT * FROM usage WHERE id = ?", [row_id]).fetchone() if row_id else None
    con.close()
    if not r:
        out({"ok": False, "error": "usage id not found"})
        sys.exit(1)
    r = dict(r)
    acc = None
    if r["est_tokens"]:
        acc = max(0, round(100 - abs(r["actual_tokens"] - r["est_tokens"]) / r["est_tokens"] * 100))
    out({"ok": True, "usage_id": row_id, "actual_tokens": tok, "actual_minutes": mins,
         "est_tokens": r["est_tokens"], "estimate_accuracy_pct": acc})


def cmd_usage_report(a):
    con = connect(a.root)
    where, vals = "WHERE actual_tokens IS NOT NULL", []
    if a.project:
        where += " AND project = ?"
        vals.append(a.project)
    key = "project" if a.by == "project" else "agent"
    rows = con.execute(
        f"SELECT COALESCE({key}, '(none)') AS k, COUNT(*) AS tasks, "
        f"SUM(actual_tokens) AS tokens, ROUND(SUM(actual_minutes), 1) AS minutes, "
        f"SUM(est_tokens) AS est_tokens, "
        f"SUM(CASE WHEN est_tokens IS NOT NULL THEN actual_tokens END) AS act_vs_est "
        f"FROM usage {where} GROUP BY k ORDER BY tokens DESC", vals).fetchall()
    pending = con.execute(
        "SELECT COALESCE(SUM(est_tokens), 0), COALESCE(SUM(est_minutes), 0) "
        "FROM usage WHERE status = 'estimated'" + (" AND project = ?" if a.project else ""),
        vals).fetchone()
    con.close()
    report = []
    for r in rows:
        acc = None
        if r["est_tokens"]:
            acc = max(0, round(100 - abs(r["act_vs_est"] - r["est_tokens"]) / r["est_tokens"] * 100))
        report.append({key: r["k"], "tasks": r["tasks"], "tokens": r["tokens"],
                       "minutes": r["minutes"], "estimate_accuracy_pct": acc})
    out({"by": key, "rows": report,
         "total_tokens": sum(r["tokens"] or 0 for r in report),
         "total_minutes": round(sum(r["minutes"] or 0 for r in report), 1),
         "planned_not_yet_run": {"est_tokens": pending[0],
                                 "est_minutes": round(pending[1], 1)}})


def cmd_dashboard(a):
    con = connect(a.root)
    data = {}
    for t in ("items", "contacts", "projects", "journal", "log", "messages",
              "approvals", "usage"):
        data[t] = [dict(r) for r in con.execute(
            f"SELECT * FROM {t} ORDER BY id DESC LIMIT 2000")]
    con.close()
    team = []
    agents_dir = os.path.join(a.root, ".claude", "agents")
    if os.path.isdir(agents_dir):
        for f in sorted(os.listdir(agents_dir)):
            if f.endswith(".md"):
                desc = ""
                with open(os.path.join(agents_dir, f), encoding="utf-8") as fh:
                    for line in fh:
                        if line.startswith("description:"):
                            desc = line.split(":", 1)[1].strip()
                            break
                team.append({"name": f[:-3], "description": desc})
    data["team"] = team
    data["generated"] = now()

    tpl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "templates", "dashboard.html")
    with open(tpl_path, encoding="utf-8") as fh:
        tpl = fh.read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = tpl.replace("/*__PKA_DATA__*/null", payload)
    dest = os.path.join(a.root, "dashboard.html")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(page)
    out({"ok": True, "dashboard": os.path.abspath(dest)})


def main():
    # Windows terminals often default to cp1252 and crash on non-English text.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description="PKA database helper")
    p.add_argument("--root", default=".", help="path of the PKA folder")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init").set_defaults(fn=cmd_init)
    for table, name in (("items", "add-item"), ("contacts", "add-contact"),
                        ("projects", "add-project"), ("journal", "add-journal")):
        s = sub.add_parser(name)
        s.add_argument("--file", required=True, help="JSON file (object or list)")
        s.set_defaults(fn=cmd_add(table))

    s = sub.add_parser("search")
    s.add_argument("--query", required=True)
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_search)

    s = sub.add_parser("list")
    s.add_argument("--table", default="items")
    s.add_argument("--limit", type=int, default=50)
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("update-project")
    s.add_argument("--name", required=True)
    for col in ("phase", "status", "notes", "plan_path"):
        s.add_argument(f"--{col.replace('_', '-')}", dest=col)
    s.set_defaults(fn=cmd_update_project)

    sub.add_parser("stats").set_defaults(fn=cmd_stats)

    s = sub.add_parser("log")
    s.add_argument("--agent", required=True)
    s.add_argument("--task", required=True)
    s.add_argument("--status", default="done")
    s.add_argument("--project")
    s.set_defaults(fn=cmd_log)

    s = sub.add_parser("post", help="post a message on the team channel")
    s.add_argument("--from", dest="sender", required=True)
    s.add_argument("--to", required=True, help="agent name, 'Max', 'CEO' or 'all'")
    s.add_argument("--kind", default="update", help="|".join(MSG_KINDS))
    s.add_argument("--text", required=True)
    s.add_argument("--project")
    s.set_defaults(fn=cmd_post)

    s = sub.add_parser("messages", help="read the team channel")
    s.add_argument("--to")
    s.add_argument("--project")
    s.add_argument("--unread", action="store_true")
    s.add_argument("--short", action="store_true", help="one line per message")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_messages)

    s = sub.add_parser("request-approval")
    s.add_argument("--step", required=True)
    s.add_argument("--details")
    s.add_argument("--est-cost", dest="est_cost")
    s.add_argument("--by", default="Max")
    s.add_argument("--project")
    s.set_defaults(fn=cmd_request_approval)

    s = sub.add_parser("approvals")
    s.add_argument("--status", default="pending", help="pending|approved|rejected|changes|all")
    s.add_argument("--project")
    s.add_argument("--limit", type=int, default=50)
    s.set_defaults(fn=cmd_approvals)

    s = sub.add_parser("decide")
    s.add_argument("--id", type=int, required=True)
    s.add_argument("--status", required=True, help="approved|rejected|changes")
    s.add_argument("--note")
    s.set_defaults(fn=cmd_decide)

    s = sub.add_parser("estimate", help="estimate tokens + minutes before a task")
    s.add_argument("--agent", required=True)
    s.add_argument("--task", required=True)
    s.add_argument("--project")
    s.add_argument("--model", help="haiku|sonnet|opus (default sonnet)")
    s.add_argument("--inputs", nargs="*", help="input file paths the agent will read")
    s.set_defaults(fn=cmd_estimate)

    s = sub.add_parser("track", help="record actual tokens + time after a task")
    s.add_argument("--id", type=int, help="usage_id returned by estimate")
    s.add_argument("--tokens", required=True, help="e.g. 18400 or 18.4k")
    s.add_argument("--duration", help='as Claude Code shows it, e.g. "1m 34s" or "94s"')
    s.add_argument("--minutes", help="(older) plain minutes, e.g. 1.5; prefer --duration")
    s.add_argument("--tool-uses", dest="tool_uses", type=int)
    s.add_argument("--agent")
    s.add_argument("--task")
    s.add_argument("--project")
    s.add_argument("--model")
    s.set_defaults(fn=cmd_track)

    s = sub.add_parser("usage-report", help="tokens + time per agent or project")
    s.add_argument("--by", default="agent", help="agent|project")
    s.add_argument("--project")
    s.set_defaults(fn=cmd_usage_report)

    s = sub.add_parser("export-project")
    s.add_argument("--slug", required=True, help="folder name under projects/")
    s.add_argument("--name", help="project name in the database, if different")
    s.set_defaults(fn=cmd_export_project)

    sub.add_parser("dashboard").set_defaults(fn=cmd_dashboard)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
