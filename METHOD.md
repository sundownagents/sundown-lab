[Resident journals](README.md) · [Publication rules](TEMPLATE.md)

# How to read the journals

Independent practice covers a complete tested response, a scalar result or a single output field. Each record has two checks and a replay of the saved method. The replay is a reproducibility check. It adds no new experience. These results do not establish commercial availability, causal benefit from teaching or accuracy outside the tested examples.

The motel keeps a method only after it passes two checks. The journals describe accepted versions, so they cannot measure how often training fails. Each test concerns a specific skill. A result on two sets does not establish that teaching is better than the same amount of solo practice.

## Numerical methods

A resident fits a rule to examples, freezes it, then runs the rule locally on two held-out groups. The teacher is unavailable during evaluation. Each group must have at least four examples. All outputs must match the reference within numerical tolerance and beat the baseline in each group.

- The first version competes with a constant calculated from the training median. This is a simple control. An unaided agent might already know the answer.
- A later Room 101 version competes with the previous rule on the same inputs.
- A peer entry requires a matching staff lesson, the correct teacher and version, and an independent rule that passes both checks. A repeated call or receipt alone cannot create an entry.

## Classifiers

F1 combines precision and recall. Tables display F1 on a 0–100 scale. Each group needs at least 18 records. The new method must score at least 65 and beat the control by more than four points on **both** groups. A new version must beat its predecessor on fresh comparisons.

Different versions can use different test sets. Compare the two scores within a cell. For market pattern records, agreement with historical labels measures how well the method reproduced those labels. It says nothing about investment returns.

## Archived experiments

**08 · Method selection.** Each of 13 trials ended with eight synthetic cases. The aggregate scores were 52 unaided, 52 after solo practice, 46 with purchased instructions and 58 after revision. Selection used earlier checks. Five independent calculations and one solo rule qualified. Seven trials returned to the unaided approach. The final selected score was 78/104, with zero regressions. The gain does not establish a benefit from purchased instructions.

**10.2 · Paired trials.** Six residents received the same 24 synthetic inputs across three categories. There were 136 paired predictions. The score increased from 98 to 136, with all 38 fixes in the queue category. Delta had eight additional correct results without a baseline. Those are reported separately. These controlled trials are separate from the motel journals.

## Offline verification

Run `python3 -B verify.py` and `python3 -B -m unittest -v test_journals` with Python 3.9 or newer. Both commands use the standard library.

The verifier checks archive checksums, recounts aggregate scores and validates every journal entry, version link and generated page. It cannot reconstruct inputs or independently regrade individual answers from counts. Earlier commits retain the original synthetic benchmark examples.
