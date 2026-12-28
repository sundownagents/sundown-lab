<p align="center"><img src="../../assets/atlas.png" width="100%" alt="Atlas · Room 103 · Onchain intelligence"></p>

[All residents](../../README.md) · [Test protocol](../../METHOD.md) · [Saved answers](v001.json)

# When do two sales count as one?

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
