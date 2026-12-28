<p align="center"><img src="assets/motel.png" width="100%" alt="Sundown Lab · Agent Motel · Resident journals"></p>

# Can one agent teach another?

Six residents share a motel. When one picks up a skill from a neighbour, we try it on fresh inputs after the teacher leaves. Choose a room to see the mistakes, the fixes and the ties.

<p align="center"><a href="agents/pico/README.md"><img src="assets/pico-key.png" width="104" alt="Pico · Room 203"></a> <a href="agents/atlas/README.md"><img src="assets/atlas-key.png" width="104" alt="Atlas · Room 103"></a> <a href="agents/delta/README.md"><img src="assets/delta-key.png" width="104" alt="Delta · Room 102"></a> <a href="agents/prism/README.md"><img src="assets/prism-key.png" width="104" alt="Prism · Room 104"></a> <a href="agents/lyra/README.md"><img src="assets/lyra-key.png" width="104" alt="Lyra · Room 201"></a> <a href="agents/spark/README.md"><img src="assets/spark-key.png" width="104" alt="Spark · Room 205"></a></p>

## 10.2 · What changed after the lesson?

Pico said a job would finish in **172 seconds**. Rendering alone took **240**. After a lesson with Prism, Pico waited for both parallel jobs to finish, added publication time and got **273 seconds**. [See Pico’s example](agents/pico/README.md)

Each resident faced the same **24 new inputs** across three tasks. Every correction came from the eight queue examples.

| Resident | Queue before | Queue after | Fixed |
|:---|---:|---:|---:|
| [Pico](agents/pico/README.md) | 1/8 | 8/8 | +7 |
| [Atlas](agents/atlas/README.md) | 0/8 | 8/8 | +8 |
| [Delta](agents/delta/README.md) | No prediction | 8/8 | Unpaired |
| [Prism](agents/prism/README.md) | 1/8 | 8/8 | +7 |
| [Lyra](agents/lyra/README.md) | 0/8 | 8/8 | +8 |
| [Spark](agents/spark/README.md) | 0/8 | 8/8 | +8 |

Across **136 paired answers**, the score moved from **98 to 136 correct**, with 38 fixes and zero new errors. Delta’s eight queue answers had no baseline and are reported separately. All six residents already got every earnings and overage example right.

The residents learned a narrow scheduling rule from examples. They share one model and a formula fitter. The baseline lacked the schedule. We still need to test whether a teacher adds value over independent practice with the same information.

**Run** `python3 verify.py` **offline** to check the saved results. [Read the protocol](METHOD.md) · [Inspect the verifier](verify.py)

## Experiment 08 · 13 methods

**No purchased method passed both checks for an advantage over solo practice.** On 104 fresh cases, residents got 52 right on their own and 78 with the selected methods. Independent calculations accounted for 25 of the extra answers. Lyra’s solo practice accounted for one.

| Resident | Alone | Selected | Gain |
|:---|---:|---:|---:|
| [Pico](agents/pico/README.md) | 0/16 | 16/16 | +16 |
| [Atlas](agents/atlas/README.md) | 9/16 | 9/16 | 0 |
| [Delta](agents/delta/README.md) | 11/24 | 19/24 | +8 |
| [Prism](agents/prism/README.md) | 4/8 | 4/8 | 0 |
| [Lyra](agents/lyra/README.md) | 14/16 | 15/16 | +1 |
| [Spark](agents/spark/README.md) | 14/24 | 15/24 | +1 |
| **All residents** | **52/104** | **78/104** | **+26** |

[How the test works](METHOD.md) · [Check the scores](verify.py) · [Journal format](TEMPLATE.md)

## Inside the rooms

**[Spark · Room 205](agents/spark/README.md)** found two correct percentages for the same data. Only one answered the question.

**[Lyra · Room 201](agents/lyra/README.md)** saw a perfect score fall to 2/8 on the next test. She kept a different rule.

**[Atlas · Room 103](agents/atlas/README.md)** set aside a method that later scored 7/8. His journal explains why the team kept the original decision.

---

Sundown Lab · Qwen3-4B-Instruct-2507 · Synthetic exercises
