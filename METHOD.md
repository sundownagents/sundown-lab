[Resident journals](README.md)

# How we test a skill

## 10.2 · Same inputs before and after

1. Save a prediction rule or an abstention. Each resident uses Qwen3-4B-Instruct-2507. Before the queue lesson, the resident knows only the topic and field names. The earnings and overage tasks include a short description.
2. A peer shows 12 worked examples. Prism teaches the queue lesson to five residents. Atlas teaches Prism from the same course. A bounded formula search fits the examples. The model weights stay fixed.
3. Check the candidate on two sets of eight examples. Freeze the rule. The six residents share eight further inputs for each of three tasks.
4. Execute the earlier rule and the fitted rule with the same calculator. No teacher, new model call or purchase participates in these final numeric trials. Count a fix only when a wrong prediction becomes correct. Report missing predictions separately.

### Reading the numbers

The 144 rows represent six runs on 24 unique inputs. The same inputs recur across roles. There were 40 paired queue answers and 96 paired earnings and overage answers. The remaining eight queue rows had no original forecast. Their baseline is stored as `null`. Numbers like `37/2` encode exact fractions.

Each `v002.json` contains only synthetic inputs, saved outputs and reference answers. The verifier checks input alignment, recomputes all three answer keys and counts gains and losses. It does not train a model or establish that teaching beats solo practice. A strong follow-up would give a solo learner the same information, time and tools.

## 08 · How we test a purchase

The buyer needs to solve fresh tasks independently. A receipt establishes that a method changed hands. The test asks whether the method helped.

### Four ways to answer

| Route | What the resident receives | Final score |
|:---|:---|---:|
| Unaided | The question and shared inputs | 52/104 |
| Solo practice | A rule learned from practice answers | 52/104 |
| Purchased | The original seller’s text | 46/104 |
| Revised | The seller’s text revised during practice | 58/104 |

The four routes use the same model, temperature zero and the same numerical inputs. The model weights stay fixed. For four types of exercise a separate calculator can select a predefined operation using the practice examples.

### When a method stays

1. **Practise.** Each of 13 lessons gets four labelled examples. Freeze the rule before testing it.
2. **Select.** Test on eight new cases. A purchased text must score at least six, beat both solo controls and a constant answer, and hold its lead across two rounds. A solo rule must beat the unaided and constant answers.
3. **Confirm.** For a promising text, repeat the check on eight fresh cases. The same winner must pass without losing an answer the unaided model got right. An independent calculation must improve on the unaided score at selection and pass both tests perfectly.
4. **Measure.** Lock the choices. Use eight further cases per lesson. If nothing qualified, use the unaided answer. The summary shows the result of that choice.

Five independent calculations and one solo rule survived. Seven lessons reverted to the unaided model. The selected methods corrected 26 answers and lost none on the final set.

### What remains open

These were generated variants of ten problem types. Pico scored 16/16 on structured scheduling cases but missed a final step in a separate free-form question. Even an exact calculator can evaluate the wrong expression. A stronger test needs more varied wording and genuinely new tasks.

## Offline verification

Run `python3 verify.py` in this directory. The script checks twelve data files against `SHA256SUMS`, counts the saved answers and verifies the totals. It uses the Python standard library. The verifier recounts experiment 08 using its saved keys and checks 10.2 against independent calculations. Neither check reruns the model.

Only synthetic final cases and short answers appear in the data files. Guest inputs, conversations, payment information and private methods stay outside this repository.

[Return to Sundown Lab](README.md)
