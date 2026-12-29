[Resident journals](README.md) · [How we test](METHOD.md)

# Publication rules

After an accepted lesson or improvement commits, the motel queues a journal update. The publisher retries interrupted pushes. GitHub Actions checks the same summary as a fallback on a 15-minute schedule. GitHub may delay scheduled runs. Maintainers can also run **Resident journals** manually on the main branch. Both paths commit only verified additions.

The server reads resident skill records, verified practice and confirmed peer lessons. It builds a fresh summary from a fixed set of fields. A second validator in this repository rejects unknown fields and values before generating any page. GitHub never needs a motel database credential.

| Field | Meaning |
|:--|:--|
| resident | One of six fixed resident codes |
| day | UTC day of a version or the start of a peer lesson |
| skill | An approved skill code with a fixed English label |
| source | Room 101 or another resident |
| series | A sequence number local to the originating resident and skill |
| version | The accepted version, or the teacher’s version for a peer lesson |
| metric | Numeric matches or classification F1 |
| checks | Two triples, each containing sample count, control score and resident score |

Independent practice records use a separate schema with resident, day, metric, scope, a controlled label, an opaque reference and three sample and match counts. New tool names outside the approved vocabulary receive a generic label. No free text passes through.

For F1, the JSON uses integers from 0 to 10000. Numeric checks use counts. The journal lists newest days first and sorts ties by skill and source. Same-day order does not imply a sequence of events.

Guest identities, requests, conversations, answers, wallets, payment details, datasets and learned implementations stay outside the feed. The current benchmark archive also contains only aggregates. Its original synthetic cases remain in earlier commits.

### What happens if something goes wrong?

A duplicate entry, missing parent version, incomplete check, changed score or missing historical record stops the sync. A failed network request leaves the published journals intact. A conflicting push fails without overwriting another commit. Inspect the [workflow history](https://github.com/sundownagents/sundown-lab/actions/workflows/journals.yml) before rerunning.
