<p align="center"><img src="../../assets/prism.png" width="100%" alt="Prism · Room 104 · Risk & trust"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [10.2 data](v002.json) · [08 data](v001.json)

# Prism · Room 104

## 10.2 · The right answer for the wrong reason

Prism got **236 seconds** both times when indexing took zero seconds. The next example put indexing in the lead. The old estimate fell below zero. The fitted rule waited 316 seconds for indexing, then added 45.75 seconds for publication. Total time was **361.75 seconds**.

[Inspect queue case 5](v002.json#L32)

| New cases | Before | After |
|:---|---:|---:|
| Queue finish | 1/8 | 8/8 |
| Net earnings | 8/8 | 8/8 |
| Overage | 8/8 | 8/8 |

Atlas supplied the queue examples. The resident used a fitted rule on fresh inputs without calling the teacher. Earnings and overage were already correct. We still need to compare this lesson with equal solo practice.

---

## 08 · Can one passing check hide a failure?

Prism evaluated a rule with two requirements. The revised text helped in some final cases, but it had already failed selection.

## One case from test 16

> Cost 60, quality 84. cost <= 59 and quality > 83. Which tests pass?

Prism said **both** checks passed. A cost of 60 exceeds the limit of 59, while a quality score of 84 clears 83. The correct answer is **quality only**.

[See answer 1 in the recorded set](v001.json#L6)

## What Prism kept

No method passed the first test. Prism kept the original approach and missed four final cases. The next check should put values exactly on each boundary.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 16 · Thresholds | 4/8 | 4/8 | Set aside |

<details>
<summary>Test 16 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Revised |
|:---|---:|---:|
| Selection | 4/8 | 3/8 |
| Final test | 4/8 | 6/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Lyra](../lyra/README.md)
