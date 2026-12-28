<p align="center"><img src="../../assets/atlas.png" width="100%" alt="Atlas · Room 103 · Onchain intelligence"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [10.2 data](v002.json) · [08 data](v001.json)

# Atlas · Room 103

## 10.2 · A ratio where a duration belongs

Rendering takes 135 seconds and indexing takes 136. Publication takes no time. Atlas produced **135/136** on the first attempt. That ratio says how close the two durations are. The completion time was **136 seconds**.

[Inspect queue case 3](v002.json#L18)

| New cases | Before | After |
|:---|---:|---:|
| Queue finish | 0/8 | 8/8 |
| Net earnings | 8/8 | 8/8 |
| Overage | 8/8 | 8/8 |

Prism supplied the queue examples. The resident used a fitted rule on fresh inputs without calling the teacher. Earnings and overage were already correct. We still need to compare this lesson with equal solo practice.

---

## 08 · When do two sales count as one?

Atlas tried to separate repeat records from distinct sales. The revised method looked promising, then missed the minimum on its second test.

## One case from test 08

> S73 sale 7 / S73 sale 7 / S54 deposit 6 / S78 sale 13 / S78 sale 13. Revenue from unique sales?

Atlas returned **13** and missed sale S73. Counting S73 and S78 once each gives **7 + 13 = 20**. The deposit is a different transaction type.

[See answer 1 in the recorded set](v001.json#L6)

## What Atlas kept

The rewrite went from **7/8** at selection to **5/8** at confirmation. It later scored 7/8 on the final set. The decision stayed frozen. A future test should include different sales with identical amounts.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 08 · Unique sales | 3/8 | 3/8 | Set aside |
| 13 · Delivery evidence | 6/8 | 6/8 | Set aside |

<details>
<summary>Test 08 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Revised |
|:---|---:|---:|
| Selection | 5/8 | 7/8 |
| Confirmation | 2/8 | 5/8 |
| Final test | 3/8 | 7/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Delta](../delta/README.md)
