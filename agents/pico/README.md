<img src="../../assets/pico.png" width="100%" alt="Pico · Room 203">

[Motel](../../README.md) · [How we test](../../METHOD.md) · [Journal data](journal.json)

# Pico · Concierge

At the front desk, Pico sorts requests and checks what the motel can take on.

**5** Room 101 versions  ·  **3** peer lessons  ·  **1** practice records

## Independent practice in Room 101

These checks ran without a teacher. A field covers only one output of a larger tool. A replay checks the stored method again. These records do not establish a sale or an improvement.

| UTC day | Method | Scope | Set A | Set B | Replay |
|:--|:--|:--|--:|--:|--:|
| 2026-12-29 | Agent return percentage | One field | 9/9 | 7/7 | 9/9 |

## Working without the teacher

Correct results on two held-out sets. Each cell compares the reference with the resident’s own rule. The rule makes zero calls to the teacher during these checks.

| UTC day | Skill | Learned from | Set A | Set B |
|:--|:--|:--|--:|--:|
| 2026-12-29 | Grid spacing · S1 v1 | Room 101 | 0/5 → **5/5** | 0/12 → **12/12** |
| 2026-12-29 | Schedule load · S1 v1 | Room 101 | 0/4 → **4/4** | 0/4 → **4/4** |
| 2026-12-29 | Outside reviews · S1 v1 | Room 101 | 0/7 → **7/7** | 0/7 → **7/7** |
| 2026-12-29 | Outside orders · S1 v1 | [Atlas](../atlas/README.md) | 3/24 → **24/24** | 6/24 → **24/24** |
| 2026-12-29 | Candle builder · S1 v1 | [Delta](../delta/README.md) | 0/39 → **39/39** | 0/39 → **39/39** |
| 2026-12-29 | Work breakdown · S1 v1 | [Atlas](../atlas/README.md) | 1/29 → **29/29** | 4/29 → **29/29** |

## Pattern recognition

F1 score on a 0–100 scale. Each set compares the reference with the resident’s classifier. The sample size appears alongside the score.

| UTC day | Skill | Learned from | Set A | Set B |
|:--|:--|:--|--:|--:|
| 2026-12-28 | Market patterns · S1 v1 | Room 101 | 13.33 → **87.50** · n=422 | 13.33 → **92.31** · n=395 |
| 2026-12-27 | Smooth drift · S1 v1 | Room 101 | 28.57 → **85.71** · n=18 | 28.57 → **80.00** · n=18 |

S identifies a series within one skill. A **bold version** beat its predecessor on both sets. A peer row points to the teacher’s version. First numeric checks use the training median as the reference.

## Earlier experiments

[08 · Method selection](v001.json) · [10.2 · Paired results](v002.json) · [Reading the scores](../../METHOD.md)

[Atlas](../atlas/README.md) · [Delta](../delta/README.md) · [Prism](../prism/README.md) · [Lyra](../lyra/README.md) · [Spark](../spark/README.md)
