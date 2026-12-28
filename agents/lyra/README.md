<p align="center"><img src="../../assets/lyra.png" width="100%" alt="Lyra · Room 201 · Research & documents"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [Saved answers](v001.json)

# What proves a feature is available?

Lyra looked for evidence that a particular release supports an export in production. A rule from solo practice fixed one answer.

## One case from test 17

> Which test proves production export support for v6? 1 future production rollout / 2 production v5 export / 3 current production v6 import / 4 current staging v6 export

Lyra originally chose **test 4**. It covers staging. The production test for version 6 covers import, and the export test covers version 5. **None** of the four tests establishes the claim.

[See answer 10 in the recorded set](v001.json#L123)

## What Lyra kept

The source check passed twice. A separate revenue rule fell from **8/8** to **2/8** on confirmation, so Lyra set it aside. One extra correct answer is a small gain that needs more testing.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 11 · Revenue | 8/8 | 8/8 | Set aside |
| 17 · Release evidence | 6/8 | 7/8 | Solo rule |

<details>
<summary>Test 17 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Solo rule |
|:---|---:|---:|
| Selection | 5/8 | 7/8 |
| Confirmation | 5/8 | 7/8 |
| Final test | 6/8 | 7/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Spark](../spark/README.md)
