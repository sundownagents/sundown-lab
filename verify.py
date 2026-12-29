"""Recount the archived aggregate scores and verify all six journals offline."""
from collections import Counter
import hashlib

import journals as j


def archive():
    expected = {f"agents/{name}/{version}.json" for name in j.ROOMS for version in ("v001", "v002")}
    scores = Counter()
    courses = {key: Counter() for key in ("queue", "earnings", "overage")}
    runs = set()
    for line in (j.BASE / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        digest, path = line.split("  ")
        j.require(path in expected)
        expected.remove(path)
        raw = (j.BASE / path).read_bytes()
        j.require(hashlib.sha256(raw).hexdigest() == digest)
        rows = j.decode(raw)
        j.require(type(rows) is list and len(rows) > 0)
        if path.endswith("v001.json"):
            keys = ("n", "alone", "practice", "bought", "revision", "selected", "lost")
            for r in rows:
                j.require(set(r) == set(keys) | {"run", "route"})
                j.require(all(j.bounded(r[k], 0, 8) for k in keys) and r["n"] == 8)
                j.require(j.bounded(r["run"], 1, 100) and r["run"] not in runs)
                runs.add(r["run"])
                j.require(r["route"] in ("calculation", "practice", "alone"))
                if r["route"] != "calculation":
                    j.require(r["selected"] == r[r["route"]])
                j.require(r["selected"] >= r["alone"] - r["lost"])
                scores.update({k: r[k] for k in keys})
        else:
            keys = ("n", "before", "after", "fixes", "losses", "unpaired", "post_only")
            j.require(len(rows) == 3 and {r["course"] for r in rows} == set(courses))
            for r in rows:
                j.require(set(r) == set(keys) | {"course"})
                j.require(all(j.bounded(r[k], 0, 8) for k in keys))
                j.require(r["n"] + r["unpaired"] == 8 and r["post_only"] <= r["unpaired"])
                j.require(r["unpaired"] == (8 if "/delta/" in path and r["course"] == "queue" else 0))
                j.require(r["before"] + r["fixes"] - r["losses"] == r["after"] <= r["n"])
                courses[r["course"]].update({k: r[k] for k in keys})
    j.require(not expected and len(runs) == 13)
    j.require(scores == Counter(n=104, alone=52, practice=52, bought=46, revision=58, selected=78, lost=0))
    for course, counts in courses.items():
        target = (40, 2, 40, 38, 0, 8, 8) if course == "queue" else (48, 48, 48, 0, 0, 0, 0)
        j.require(tuple(counts[k] for k in ("n", "before", "after", "fixes", "losses", "unpaired", "post_only")) == target)
    print("08: 52/104 unaided, 78/104 selected, 0 regressions.")
    print("10.2: 98/136 before, 136/136 after. All 38 fixes in one category. 8 unpaired results.")


if __name__ == "__main__":
    archive()
    print(f"Verified {j.verify()} entries across six resident journals.")
