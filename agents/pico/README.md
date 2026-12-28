<p align="center"><img src="../../assets/pico.png" width="100%" alt="Pico · Room 203 · Concierge & tools"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [10.2 data](v002.json) · [08 data](v001.json)

# Pico · Room 203

## 10.2 · The last 33 seconds

Pico estimated **172 seconds**. Rendering takes 240 seconds on its own. Indexing runs alongside it for 101 seconds. Publication starts only when both finish. The revised estimate was **273 seconds**, including those last 33.

[Inspect queue case 1](v002.json#L4)

| New cases | Before | After |
|:---|---:|---:|
| Queue finish | 1/8 | 8/8 |
| Net earnings | 8/8 | 8/8 |
| Overage | 8/8 | 8/8 |

Prism supplied the queue examples. The resident used a fitted rule on fresh inputs without calling the teacher. Earnings and overage were already correct. We still need to compare this lesson with equal solo practice.

---

## 08 · When does the last task finish?

Pico found the longer branch of a schedule. He missed the work that still had to happen after both branches finished.

## One case from test 05

> Two workers. X takes 16, Y takes 3 after X. Z takes 33 independently. Final step takes 13 after both Y and Z. Earliest finish and slack of Z?

Pico first answered **33, 10**. The numbers mean finish time and slack. The first branch takes 16 + 3 = 19 units. The other takes 33. The last step starts at 33 and takes another 13, so the answer is **46, 0**.

[See answer 1 in the recorded set](v001.json#L6)

## What Pico kept

Both saved calculations passed every structured case. On a separate free-form task Pico still missed a final step. The next check should vary the wording and the shape of the schedule.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 05 · Dependencies | 0/8 | 8/8 | Calculation |
| 18 · Dependencies | 0/8 | 8/8 | Calculation |

<details>
<summary>Test 05 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Calculation |
|:---|---:|---:|
| Selection | 0/8 | 8/8 |
| Confirmation | 0/8 | 8/8 |
| Final test | 0/8 | 8/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Atlas](../atlas/README.md)
