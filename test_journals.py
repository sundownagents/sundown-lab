"""Offline safety and idempotence tests using only journal metadata."""
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

import journals as j


class Publication(unittest.TestCase):
    def setUp(self):
        self.base = j.saved(j.BASE)
        self.direct = [r for r in self.base["entries"] if r.get("source") == "room101"]
        self.old = j.packet([r for r in self.direct if r["version"] == 1])
        self.new = j.packet(self.direct)
        self.row = next(r for r in self.direct if r["metric"] == "matches")

    def test_repeated_sync(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for path, buf in j.render(j.merge(self.old, self.old)).items():
                target = base / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(buf)
            delta = len(self.direct) - len(self.old["entries"])
            self.assertGreater(delta, 0)
            self.assertEqual(j.update(self.new, base), delta)
            self.assertEqual(j.update(self.new, base), 0)
            self.assertEqual(j.update(self.base, base), len(self.base["entries"]) - len(self.direct))
            self.assertEqual(j.update(j.packet(self.base["entries"][::-1]), base), 0)
            self.assertEqual(j.verify(base), len(self.base["entries"]))
            self.assertRaises(ValueError, j.update, self.old, base)
            self.assertEqual(j.verify(base), len(self.base["entries"]))

    def test_strict_fields(self):
        for patch in [
            {"extra": 0}, {"resident": "x"}, {"source": self.row["resident"]},
            {"version": True}, {"day": "9999-10-10"}, {"series": 0}, {"skill": "x"},
            {"source": "x"}, {"version": 12}, {"checks": [[6, 0, 6]]},
            {"checks": [[4, 0, 4], [6, 0, 5]]}, {"checks": [[4, 0, 4], [6, 6, 6]]},
            {"checks": [[4, 0, 4], [6, False, 6]]}, {"metric": "f1"},
        ]:
            self.assertRaises(ValueError, j.index, j.packet([{**self.row, **patch}]))
        self.assertRaises(ValueError, j.index, {**self.old, "extra": []})
        self.assertRaises(ValueError, j.decode, b'{"schema":1,"schema":1}')
        self.assertRaises(ValueError, j.index, j.packet([self.row, self.row]))

    def test_history_cannot_change(self):
        edited = deepcopy(self.base)
        edited["entries"][0]["day"] = "2026-12-01"
        self.assertRaises(ValueError, j.merge, self.base, edited)
        self.assertRaises(ValueError, j.merge, self.base, j.packet([]))

    def test_peer_needs_a_teacher(self):
        r = dict(self.row, source=self.row["resident"],
                 resident=next(n for n in j.ROOMS if n != self.row["resident"]))
        self.assertRaises(ValueError, j.index, j.packet([r]))
        self.assertEqual(len(j.index(j.packet(self.direct + [r]))), len(self.direct) + 1)

    def test_both_scores_must_improve(self):
        row = next(r for r in self.direct if r["metric"] == "f1" and r["version"] == r["series"] == 1)
        bad = dict(row, checks=[[80, 7000, 9500], [45, 8500, 8900]])
        self.assertRaises(ValueError, j.index, j.packet([bad]))

    def test_practice_for_every_resident(self):
        for name in j.ROOMS:
            row = dict(metric="practice", resident=name, scope="component", label="other",
                       ref="e" * 32, day=self.row["day"], checks=[[4, 4], [5, 5], [6, 6]])
            self.assertEqual(len(j.index(j.packet([row]))), 1)
            self.assertRaises(ValueError, j.index, j.packet([row, row]))
            for patch in ({"guest": 1}, {"prompt": ""}, {"label": "arbitrary"}, {"scope": "unknown"},
                          {"ref": "x"}, {"checks": [[4, 4], [5, 5], [6, 5]]}, {"checks": [[4, 4]]}):
                self.assertRaises(ValueError, j.index, j.packet([{**row, **patch}]))
            changed = dict(row, scope="whole")
            self.assertRaises(ValueError, j.merge, j.packet([row]), j.packet([changed]))

    def test_labels(self):
        self.assertEqual(j.total(1, "practice record"), "**1** practice record")
        self.assertEqual(j.total(0, "peer lesson"), "**0** peer lessons")
        self.assertEqual(j.total(2, "Room 101 version"), "**2** Room 101 versions")

    def test_redirects_blocked(self):
        self.assertRaises(ValueError, j.NoRedirect().redirect_request, None)


if __name__ == "__main__":
    unittest.main()
