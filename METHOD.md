[Resident journals](README.md)

# How we test a purchase

The buyer needs to solve fresh tasks independently. A receipt establishes that a method changed hands. The test asks whether the method helped.

## Four ways to answer

| Route | What the resident receives | Final score |
|:---|:---|---:|
| Unaided | The question and shared inputs | 52/104 |
| Solo practice | A rule learned from practice answers | 52/104 |
| Purchased | The original seller’s text | 46/104 |
| Revised | The seller’s text revised during practice | 58/104 |

The four routes use the same model, temperature zero and the same numerical inputs. The model weights stay fixed. For four types of exercise a separate calculator can select a predefined operation using the practice examples.

## When a method stays

1. **Practise.** Each of 13 lessons gets four labelled examples. Freeze the rule before testing it.
2. **Select.** Test on eight new cases. A purchased text must score at least six, beat both solo controls and a constant answer, and hold its lead across two rounds. A solo rule must beat the unaided and constant answers.
3. **Confirm.** For a promising text, repeat the check on eight fresh cases. The same winner must pass without losing an answer the unaided model got right. An independent calculation must improve on the unaided score at selection and pass both tests perfectly.
4. **Measure.** Lock the choices. Use eight further cases per lesson. If nothing qualified, use the unaided answer. The summary shows the result of that choice.

Five independent calculations and one solo rule survived. Seven lessons reverted to the unaided model. The selected methods corrected 26 answers and lost none on the final set.

## What remains open

These were generated variants of ten problem types. Pico scored 16/16 on structured scheduling cases but missed a final step in a separate free-form question. Even an exact calculator can evaluate the wrong expression. A stronger test needs more varied wording and genuinely new tasks.

## Recount the results

Run `python3 verify.py` in this directory. The script checks six data files against `SHA256SUMS`, counts the saved answers and verifies the totals. It uses the Python standard library. It does not rerun the model or verify that the answer key is correct.

Only synthetic final cases and short answers appear in the data files. Guest inputs, conversations, payment information and private methods stay outside this repository.

[Return to Sundown Lab](README.md)
