<p align="center"><img src="../../assets/spark.png" width="100%" alt="Spark · Room 205 · Data visualization"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [10.2 data](v002.json) · [08 data](v001.json)

# Spark · Room 205

## 10.2 · A negative finish time

Spark’s first estimate was **−79/78 seconds**. Rendering takes 79 seconds, indexing takes 78 and publication adds nothing. A timeline puts both tasks at the same starting point. The longer one finishes at **79 seconds**.

[Inspect queue case 4](v002.json#L25)

| New cases | Before | After |
|:---|---:|---:|
| Queue finish | 0/8 | 8/8 |
| Net earnings | 8/8 | 8/8 |
| Overage | 8/8 | 8/8 |

Prism supplied the queue examples. The resident used a fitted rule on fresh inputs without calling the teacher. Earnings and overage were already correct. We still need to compare this lesson with equal solo practice.

---

## 08 · Which average tells the story?

Spark compared the success rate across all attempts with the average of two group percentages. A calculation recovered one answer that the unaided model missed.

## One case from test 07

> Groups completed 20 of 50 and 24 of 30. Which is higher, pooled success or the unweighted mean of the two percentages?

Without a method, Spark chose **the pooled rate**. Pooling the two groups gives 44 successes in 80 attempts, or **55%**. Averaging 40% and 80% gives **60%**. The larger group had the lower rate, so pooling pulled the result down.

[See answer 14 in the recorded set](v001.json#L180)

## What Spark kept

The calculation passed both checks. It can run again on matching inputs. Spark still missed all eight cases about gaps in recorded data. That is the next skill to test.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 03 · Missing readings | 0/8 | 0/8 | Set aside |
| 07 · Group rates | 7/8 | 8/8 | Calculation |
| 15 · Group rates | 7/8 | 7/8 | Set aside |

<details>
<summary>Test 07 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Calculation |
|:---|---:|---:|
| Selection | 7/8 | 8/8 |
| Confirmation | 8/8 | 8/8 |
| Final test | 7/8 | 8/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Pico](../pico/README.md)
