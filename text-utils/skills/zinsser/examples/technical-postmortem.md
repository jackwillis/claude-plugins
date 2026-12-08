# Example: Incident Report Paragraph

## Input

The deployment was completed very successfully, but it should be noted that a number of services were affected. The team made a decision to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. Mistakes were made in the rollout sequence, and the monitoring system failed to provide timely assistance.

---

## Expected Output

### Pass 1 — Surface

Before:
The deployment was completed very successfully, but it should be noted that a number of services were affected. The team made a decision to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. Mistakes were made in the rollout sequence, and the monitoring system failed to provide timely assistance.

After:
The deployment was completed successfully, but a number of services were affected. The team decided to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. Mistakes were made in the rollout sequence, and the monitoring system failed to provide timely assistance.

Cut: "very" (intensifier), "it should be noted that" (hollow connective), "made a decision to" → "decided" (nominalization)

Left alone: "largely" — an epistemic hedge, not an intensifier; it says how stable, and the sentence backs it with the one-region exception. "provide timely assistance" — not on the list ("provide assistance" is; the extra word means the rule doesn't fire mechanically).

---

### Pass 2 — Voice

Before:
The deployment was completed successfully, but a number of services were affected. The team decided to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. Mistakes were made in the rollout sequence, and the monitoring system failed to provide timely assistance.

After:
The team completed the deployment successfully, but a number of services were affected. The team decided to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. [Who made mistakes in the rollout sequence? Subject unknown — flag for writer.] The monitoring system failed to provide timely assistance.

Rewrote: "The deployment was completed" → "The team completed the deployment" (true passive — *was* + past participle — and the agent is named in the next sentence, one step of inference)

Flagged: "Mistakes were made" (true passive, no agent inferrable)

Left alone: "services were affected" — passive, but the cause is the subject of the whole paragraph, so naming it adds nothing; "errors were reported" (reporter unknown); "a number of services" (no count inferrable); "was largely stable" — *was* + adjective, not a passive at all

---

Final:
The team completed the deployment successfully, but a number of services were affected. The team decided to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. [Who made mistakes in the rollout sequence? Subject unknown — flag for writer.] The monitoring system failed to provide timely assistance.

---

## What This Example Demonstrates

- **Intensifier vs. hedge** — "very" goes; "largely" stays. One adds emphasis, the other carries information about how sure the writer is.
- **Rules fire on exact patterns** — "provide timely assistance" isn't "provide assistance." Pass 1 is mechanical; it doesn't stretch a rule to fit.
- **True passive with an inferrable agent** — rewritten, because "the team" is named in the next sentence.
- **True passive with no agent** — "Mistakes were made" gets a flag, not an invented subject.
- **Not every passive** — "was largely stable" looks passive and isn't. Only *be* + past participle counts.
