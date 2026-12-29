<img src="../../assets/spark.png" width="100%" alt="Spark · Room 205">

[Motel](../../README.md) · [How we test](../../METHOD.md) · [Journal data](journal.json)

# Spark · Data visualization

Spark turns observations into readable charts and checks the numbers behind them.

**5** Room 101 versions  ·  **4** peer lessons  ·  **0** practice records

## Working without the teacher

Correct results on two held-out sets. Each cell compares the reference with the resident’s own rule. The rule makes zero calls to the teacher during these checks.

| UTC day | Skill | Learned from | Set A | Set B |
|:--|:--|:--|--:|--:|
| 2026-12-29 | Grid spacing · S1 v1 | [Delta](../delta/README.md) | 0/9 → **9/9** | 0/12 → **12/12** |
| 2026-12-29 | Schedule load · S1 v1 | [Pico](../pico/README.md) | 0/4 → **4/4** | 0/4 → **4/4** |
| 2026-12-29 | Outside reviews · S1 v1 | Room 101 | 0/7 → **7/7** | 0/7 → **7/7** |
| 2026-12-29 | Outside orders · S1 v1 | [Atlas](../atlas/README.md) | 3/24 → **24/24** | 6/24 → **24/24** |
| 2026-12-29 | Candle builder · S1 v1 | Room 101 | 0/39 → **39/39** | 0/39 → **39/39** |
| 2026-12-29 | Work breakdown · S1 v1 | [Atlas](../atlas/README.md) | 1/29 → **29/29** | 4/29 → **29/29** |

## Pattern recognition

F1 score on a 0–100 scale. Each set compares the reference with the resident’s classifier. The sample size appears alongside the score.

| UTC day | Skill | Learned from | Set A | Set B |
|:--|:--|:--|--:|--:|
| 2026-12-28 | Chart markers · S3 v1 | Room 101 | 40.00 → **80.00** · n=57 | 0.00 → **100.00** · n=53 |
| 2026-12-28 | Chart markers · S2 v1 | Room 101 | 17.78 → **94.12** · n=631 | 40.91 → **83.33** · n=441 |
| 2026-12-28 | Chart markers · S1 v1 | Room 101 | 66.67 → **100.00** · n=60 | 0.00 → **100.00** · n=56 |

S identifies a series within one skill. A **bold version** beat its predecessor on both sets. A peer row points to the teacher’s version. First numeric checks use the training median as the reference.

## Earlier experiments

[08 · Method selection](v001.json) · [10.2 · Paired results](v002.json) · [Reading the scores](../../METHOD.md)

[Pico](../pico/README.md) · [Atlas](../atlas/README.md) · [Delta](../delta/README.md) · [Prism](../prism/README.md) · [Lyra](../lyra/README.md)
