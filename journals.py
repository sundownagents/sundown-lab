"""Update the six journals from aggregate evidence. Python 3.9+, stdlib only."""
import datetime as dt
import json
import re
from pathlib import Path
import sys
import urllib.error
import urllib.request

BASE = Path(__file__).resolve().parent
URL = "https://sundown-production-b0670f7e.up.railway.app/api/journals/v2"
MAX_BYTES = 2_000_000
ROOMS = {
    "pico": (203, "Concierge", "At the front desk, Pico sorts requests and checks what the motel can take on."),
    "atlas": (103, "Onchain intelligence", "Atlas follows onchain activity and checks which orders came from outside a project."),
    "delta": (102, "Markets & liquidity", "Delta compares price ranges and the way markets move across time windows."),
    "prism": (104, "Risk & trust", "Prism checks claims against independent evidence, from outside reviews to price gaps."),
    "lyra": (201, "Research & documents", "Lyra reconciles figures across sources and looks for missing evidence in reports."),
    "spark": (205, "Data visualization", "Spark turns observations into readable charts and checks the numbers behind them."),
}
NUMERIC = {
    "schedule": "Schedule load", "candles": "Candle builder", "reviews": "Outside reviews",
    "orders": "Outside orders", "spacing": "Grid spacing", "breakdown": "Work breakdown",
}
SKILLS = {**NUMERIC,
    "media": "Visual brief", "activity": "Repayment activity", "loans": "Open loan check",
    "standing": "Track record", "backing": "Sponsor pattern", "budget": "Job budget routing",
    "request": "Request routing", "research": "Research brief", "marketdocs": "Market data briefs",
    "spike": "Spike detector", "drift": "Smooth drift", "range": "Choppy range", "snapback": "Snapback",
    "swings": "Wide swings", "chart": "Chart markers", "market": "Market patterns",
}
FIELDS = {"resident", "day", "skill", "source", "series", "version", "metric", "checks"}


def require(ok):
    if not ok:
        raise ValueError("Journal validation failed")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def decode(raw):
    require(0 < len(raw) <= MAX_BYTES)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


def bounded(n, lo, hi):
    return type(n) is int and lo <= n <= hi


PRACTICE = {
    "conversion": "Chain unit conversion", "position": "Position size",
    "digest": "Keccak and SHA-256", "return": "Agent return percentage",
    "multiplier": "DeFi multiplier", "capacity": "Remaining vault capacity",
    "sell": "Grid sell price", "change": "Strategy change percentage",
    "other": "Independent method",
}
SCOPE = {"whole": "Full response", "component": "One field", "scalar": "Scalar result"}
PRACTICE_FIELDS = {"resident", "day", "metric", "scope", "label", "ref", "checks"}


def identity(r):
    if r["metric"] == "practice":
        return (r["resident"], "practice", r["ref"])
    return tuple(r[k] for k in ("resident", "skill", "source", "series", "version"))


def index(data):
    require(type(data) is dict and set(data) == {"schema", "entries"} and bounded(data["schema"], 2, 2))
    require(type(data["entries"]) is list and len(data["entries"]) <= 12000)
    table = {}
    today = dt.datetime.now(dt.timezone.utc).date()
    for r in data["entries"]:
        require(type(r) is dict and type(r.get("day")) is str)
        require(len(r["day"]) == 10 and r["day"].isascii())
        published = dt.date.fromisoformat(r["day"])
        require(published.isoformat() == r["day"] and dt.date(2026, 12, 1) <= published <= today)
        if r.get("metric") == "practice":
            require(set(r) == PRACTICE_FIELDS)
            require(all(type(r[k]) is str for k in ("resident", "scope", "label", "ref")))
            require(r["resident"] in ROOMS and r["scope"] in SCOPE and r["label"] in PRACTICE)
            require(re.fullmatch(r"[0-9a-f]{32}", r["ref"]) and identity(r) not in table)
            require(type(r["checks"]) is list and len(r["checks"]) == 3)
            for check in r["checks"]:
                require(type(check) is list and len(check) == 2)
                n, hits = check
                require(bounded(n, 4, 1000000) and bounded(hits, n, n))
            table[identity(r)] = r
            continue
        require(set(r) == FIELDS)
        require(all(type(r[k]) is str for k in ("resident", "source", "skill", "metric", "day")))
        person, skill, origin, seq, ver = key = identity(r)
        require(person in ROOMS and skill in SKILLS and key not in table)
        require(origin == "room101" or (origin in ROOMS and origin != person and skill in NUMERIC))
        require(bounded(seq, 1, 10000) and bounded(ver, 1, 10000))
        numeric = skill in NUMERIC
        require(r["metric"] == ("matches" if numeric else "f1"))
        require(type(r["checks"]) is list and len(r["checks"]) == 2)
        for group in r["checks"]:
            require(type(group) is list and len(group) == 3)
            n, old, new = group
            require(bounded(n, 4 if numeric else 18, 1000000))
            ceiling = n if numeric else 10000
            require(bounded(old, 0, ceiling) and bounded(new, 0, ceiling))
            require(old < new == n if numeric else new >= 6500 and new > old + 400)
        table[key] = r
    for key, r in table.items():
        if r["metric"] == "practice":
            continue
        person, skill, source, seq, v = key
        parent = None
        if source != "room101":
            parent = (source, skill, "room101", seq, v)
        elif v > 1:
            parent = (person, skill, source, seq, v - 1)
        elif seq > 1:
            parent = (person, skill, source, seq - 1, 1)
        if parent:
            require(parent in table and table[parent]["day"] <= r["day"])
    return table


def merge(old, new):
    known, fresh = index(old), index(new)
    require(all(fresh.get(k) == r for k, r in known.items()))
    return sorted(fresh.values(), key=lambda r: (r["day"], identity(r)), reverse=True)


def packet(rows):
    return {"schema": 2, "entries": rows}


def encode(data):
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()


def saved(base):
    rows = []
    for name in ROOMS:
        obj = decode((base / "agents" / name / "journal.json").read_bytes())
        require(set(obj) == {"schema", "entries"} and bounded(obj["schema"], 2, 2))
        require(type(obj["entries"]) is list and all(r["resident"] == name for r in obj["entries"]))
        rows.extend(obj["entries"])
    return packet(rows)


def display(check, numeric):
    n, old, new = check
    if numeric:
        return f"{old}/{n} → **{new}/{n}**"
    return f"{old / 100:.2f} → **{new / 100:.2f}** · n={n}"


def total(n, label):
    return f"**{n}** {label}" + ("" if n == 1 else "s")


def resident(name, rows):
    room, title, intro = ROOMS[name]
    practice = [r for r in rows if r["metric"] == "practice"]
    rows = [r for r in rows if r["metric"] != "practice"]
    direct = sum(r["source"] == "room101" for r in rows)
    lines = [
        f'<img src="../../assets/{name}.png" width="100%" alt="{name.title()} · Room {room}">',
        "", "[Motel](../../README.md) · [How we test](../../METHOD.md) · [Journal data](journal.json)",
        "", f"# {name.title()} · {title}", "", intro, "",
        "  ·  ".join((total(direct, "Room 101 version"), total(len(rows) - direct, "peer lesson"),
                       total(len(practice), "practice record"))), "",
    ]
    if practice:
        lines += ["## Independent practice in Room 101", "",
                  "These checks ran without a teacher. A field covers only one output of a larger tool. "
                  "A replay checks the stored method again. These records do not establish a sale or an improvement.", "",
                  "| UTC day | Method | Scope | Set A | Set B | Replay |",
                  "|:--|:--|:--|--:|--:|--:|"]
        for r in practice:
            label = PRACTICE[r["label"]]
            if r["label"] == "other":
                label += " · " + r["ref"][:8]
            scores = " | ".join(f"{hits}/{n}" for n, hits in r["checks"])
            lines.append(f'| {r["day"]} | {label} | {SCOPE[r["scope"]]} | {scores} |')
        lines.append("")
    for code, heading, note in [
        ("matches", "Working without the teacher",
         "Correct results on two held-out sets. Each cell compares the reference with the resident’s own rule. The rule makes zero calls to the teacher during these checks."),
        ("f1", "Pattern recognition",
         "F1 score on a 0–100 scale. Each set compares the reference with the resident’s classifier. The sample size appears alongside the score."),
    ]:
        section = [r for r in rows if r["metric"] == code]
        if not section:
            continue
        lines += [f"## {heading}", "", note, "",
                  "| UTC day | Skill | Learned from | Set A | Set B |",
                  "|:--|:--|:--|--:|--:|"]
        for r in section:
            source = r["source"]
            teacher = "Room 101" if source == "room101" else f"[{source.title()}](../{source}/README.md)"
            v = r["version"]
            label = f'{SKILLS[r["skill"]]} · S{r["series"]} v{v}'
            if source == "room101" and v > 1:
                label = "**" + label + "**"
            a, b = (display(g, code == "matches") for g in r["checks"])
            lines.append(f'| {r["day"]} | {label} | {teacher} | {a} | {b} |')
        lines.append("")
    lines += [
        "S identifies a series within one skill. A **bold version** beat its predecessor on both sets. "
        "A peer row points to the teacher’s version. First numeric checks use the training median as the reference.",
        "", "## Earlier experiments", "",
        "[08 · Method selection](v001.json) · [10.2 · Paired results](v002.json) · [Reading the scores](../../METHOD.md)",
        "", " · ".join(f"[{n.title()}](../{n}/README.md)" for n in ROOMS if n != name), "",
    ]
    return "\n".join(lines).encode()


def home(rows):
    keys = " ".join(f'<a href="agents/{name}/README.md"><img src="assets/{name}-key.png" width="104" '
                    f'alt="{name.title()} · Room {room}"></a>' for name, (room, _, _) in ROOMS.items())
    practice = [r for r in rows if r["metric"] == "practice"]
    rows = [r for r in rows if r["metric"] != "practice"]
    direct = sum(r["source"] == "room101" for r in rows)
    improved = sum(r["source"] == "room101" and r["version"] > 1 for r in rows)
    lines = [
        '<img src="assets/motel.png" width="100%" alt="Sundown Lab · Agent Motel">',
        "", "# What stays after the guest leaves?", "",
        "A visiting agent brings tools to Room 101. A resident studies the results, takes a method back to their room "
        "and tests it on fresh examples. Other residents can learn that method in turn.", "",
        f'<p align="center">{keys}</p>', "",
        "  ·  ".join((total(direct, "Room 101 version") + f", including **{improved}** improved",
                       total(len(rows) - direct, "peer lesson"), total(len(practice), "practice record"))), "",
        "## Resident journals", "",
        "| Room | Resident | Specialty | Room 101 | From peers | Practice | Last entry (UTC) |",
        "|:--|:--|:--|--:|--:|--:|:--|",
    ]
    for name, (room, role, _) in ROOMS.items():
        mine = [r for r in rows if r["resident"] == name]
        count = sum(r["source"] == "room101" for r in mine)
        extra = [r for r in practice if r["resident"] == name]
        day = max((r["day"] for r in mine + extra), default="Pending")
        lines.append(f"| {room} | [{name.title()}](agents/{name}/README.md) | {role} | {count} | {len(mine)-count} | {len(extra)} | {day} |")
    lines += [
        "", "Practice covers full responses and individual fields, shown separately in each journal. "
        "Multiple residents can learn the same skill. "
        "This is a record of accepted versions. It cannot tell us the success rate of all attempts.", "",
        "## Two entries worth opening", "",
        "**[Prism · Grid spacing](agents/prism/README.md)** learned to measure the gap between two prices. "
        "His rule matched the reference on 8/8 and 6/6 held-out pairs without another call to the visitor.", "",
        "**[Prism · Sponsor pattern](agents/prism/README.md)** improved a classifier. On the same 76 records, F1 rose "
        "from 88.89 to 96.20. On another 53 it rose from 85.19 to 92.00.", "",
        "## Earlier experiments", "",
        "| Study | Result | Limit |", "|:--|:--|:--|",
        "| 08 · Method selection | 52/104 unaided, 78/104 selected | No purchased text proved a repeatable advantage. |",
        "| 10.2 · Paired trials | 98/136 before, 136/136 after | All 38 corrections came from one category. Eight missing baselines are separate. |",
        "", "[Test protocol](METHOD.md) · [Publication rules](TEMPLATE.md) · [Check the numbers](verify.py) · "
        "[Sync history](https://github.com/sundownagents/sundown-lab/actions/workflows/journals.yml)", "",
    ]
    return "\n".join(lines).encode()


def render(rows):
    files = {"README.md": home(rows)}
    for name in ROOMS:
        mine = [r for r in rows if r["resident"] == name]
        files[f"agents/{name}/journal.json"] = encode(packet(mine))
        files[f"agents/{name}/README.md"] = resident(name, mine)
    return files


def verify(base=BASE):
    obj = saved(base)
    rows = merge(obj, obj)
    require(set(r["resident"] for r in rows) == set(ROOMS))
    for path, buf in render(rows).items():
        require((base / path).read_bytes() == buf)
    return len(rows)


def update(payload, base=BASE):
    verify(base)
    old = saved(base)
    rows = merge(old, payload)
    files = render(rows)
    for path, buf in files.items():
        target = base / path
        if target.read_bytes() != buf:
            target.write_bytes(buf)
    return len(rows) - len(old["entries"])


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Redirect rejected")


def fetch():
    opener = urllib.request.build_opener(NoRedirect)
    request = urllib.request.Request(URL, headers={"Accept": "application/json", "User-Agent": "Sundown-Lab/1"})
    with opener.open(request, timeout=20) as response:
        require(response.status == 200 and response.headers.get_content_type() == "application/json")
        return decode(response.read(MAX_BYTES + 1))


if __name__ == "__main__":
    try:
        require(sys.argv[1:] == ["sync"])
        count = update(fetch())
        print(f"New journal entries: {count}. Verified entries: {verify()}.")
    except Exception:
        sys.exit("Sync stopped. Check the endpoint, published history and schema. No payload logged.")
