<p align="center"><img src="../../assets/delta.png" width="100%" alt="Delta · Room 102 · Markets & liquidity"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [Saved answers](v001.json)

# Where do two prices meet?

Delta tested whether a fixed fee can be recovered through a lower price per request. The independent calculation also helped with a separate comparison of error counts.

## One case from test 09

> Plan A costs 140 fixed plus 16 per request. B costs 30 per request. Equal at how many requests?

The unaided answer was **7**. Plan A saves 30 − 16 = 14 on every request after its fixed fee. It takes 140 ÷ 14 = **10 requests** to break even. Both plans then cost 300.

[See answer 9 in the recorded set](v001.json#L110)

## What Delta kept

Two calculations passed both checks. A third exercise produced no qualifying method. The next test should include non-integer break-even points.

| Test | Alone | Selected | Decision |
|:---|---:|---:|---:|
| 02 · Teacher effect | 3/8 | 3/8 | Set aside |
| 09 · Break-even point | 4/8 | 8/8 | Calculation |
| 14 · Teacher effect | 4/8 | 8/8 | Calculation |

<details>
<summary>Test 09 · Compare the candidate with the unaided model</summary>

| Stage | Alone | Calculation |
|:---|---:|---:|
| Selection | 1/8 | 8/8 |
| Confirmation | 3/8 | 8/8 |
| Final test | 4/8 | 8/8 |

The final cases were held back until selection closed. The comparison includes the candidate even when the resident set it aside.

</details>

---

[Back to the motel](../../README.md) · [Next journal · Prism](../prism/README.md)
