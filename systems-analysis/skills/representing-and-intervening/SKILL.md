---
name: representing-and-intervening
description: Use when you need to understand why a system behaves the way it does before changing it. Triggers on "why is this happening", "I don't understand this behavior", unexplained gaps between expected and observed behavior, a fix that didn't work and you don't know why, multiple simultaneous changes with unclear results.
---

# Representing and Intervening

You must model a system before predicting its behavior, and predict before intervening. Source for the loop: Andreas Zeller's scientific debugging (*Why Programs Fail*). The name is from Ian Hacking's *Representing and Intervening*, whose point is narrower and different: being able to intervene on something — manipulate it and watch what happens — is what earns belief in it. That's why this skill prefers running a check over arguing one.

## Proportionality

Not every question needs the full cycle. If the system is well-understood, the failure mode is familiar, and you can state your model and prediction in one sentence each — do that and act. The discipline is *having* a model before intervening, not the ceremony around it. Scale the formality to the cost of being wrong.

## Five Phases

| Phase | Action | Gate |
|-------|--------|------|
| **Represent** | State the model: components, relationships, assumptions. Then ask: *what else could explain these observations?* State an alternative model if one is plausible. If nothing credible competes, say why in one sentence — that sentence is the value. | — |
| **Predict** | What should we observe? Write it down. What part of your model are you least confident about? Target that first. | No intervention without written prediction |
| **Intervene** | Pick one test from the repertoire. If you have competing models, prefer the test that distinguishes them. If not, prefer the test that most directly falsifies your single model. Compare result to prediction. | One variable at a time |
| **Observe** | Record actual vs. predicted | — |
| **Update** | Prediction wrong? → See Update Decision | — |

**Hard gate:** No fix, bypass, or diagnostic action without first stating what you expect and why.

## Two Modes

- **Lightweight (default):** Natural language model and predictions. Always start here.
- **Formal (when competing models resist a distinguishing test):** If you have two or more models and can't name an observation that separates them — or the one you named turned out not to — write each model as a causal graph and let a script find the tests. Don't derive distinguishing predictions in your head; that's the step models (and people) get wrong.

### Formal mode: comparing models with dag_check

Write each competing model as a list of directed edges over the same variables, then run:

```bash
echo '{"models": {"NPlusOne":     {"edges": [["RowCount","QueryCount"], ["QueryCount","Latency"]]},
                  "MissingIndex": {"edges": [["RowCount","ScanTime"],   ["ScanTime","Latency"]]}},
       "unobserved": []}' | python3 "$CA_DIR/dag_check.py"
```

`CA_DIR` is the **causal-analysis** skill's directory in this same plugin — the sibling of this skill's base directory (`<base>/../causal-analysis`). If you can't resolve it: `CA_DIR=$(ls -d ~/.claude/plugins/cache/*/systems-analysis/*/skills/causal-analysis 2>/dev/null | sort -V | tail -1)`.

The report gives, for each pair of models:

- **Markov equivalent: YES** — same skeleton and v-structures, so they imply exactly the same independencies (Verma & Pearl, 1990). No observational data can separate them; only an intervention can. This is the common trap: with just those two variables, "low cache hit rate causes slow requests" vs. "slow requests cause cache misses" predict the same correlations. Stop looking for a log query that settles it.
- **Observational tests**, smallest conditioning set first — conditional independencies one model implies and the other rejects, with the open path that makes them dependent. Pick the cheapest one you can actually measure.
- **Interventional tests** — `do(X) → watch Y` where the models disagree about whether Y moves.

Read the tests off the report; your Predict phase is "Model A says this test comes back independent, Model B says dependent." Two limits: an "independent" result only counts if the test had enough data to see a dependence, and the tests only separate the models you wrote down.

## Intervention Repertoire

Before picking a test, enumerate what's available: script runner, write a spec, read logs, inspect generated queries, add instrumentation, run a benchmark. The first one you think of is rarely the most informative. Pick the one that most directly tests the prediction.

**Prefer executable verification.** If a claim can be checked by running code — a test, a query, a count, a timing measurement — do that instead of reasoning about it in prose. Computed results are more reliable than inferred ones. (This is the Hacking part: intervention, not representation, is what settles it.)

## Problem Setting (Schon)

Are you solving the right problem, or the wrong problem correctly? The Predict gate catches "fixing without predicting" but not "predicting the answer to the wrong question."

**Frame-agreement gate:** If the user provides a diagnosis ("I think it's a caching issue," "the deploy broke it"), do three things before modeling it:

1. **Restate it as a question.** "Is this a caching issue?" — not "Let's look at the cache." Models are markedly less sycophantic toward questions than toward statements (Dubois et al., 2026, preprint), and instructions like "don't just agree" do little.
2. **Name one alternative** that would produce the same symptoms. One, not an exhaustive audit. If you can't think of one, say so — that's informative too.
3. **Name one observation that would tell them apart.**

On open-ended questions, LLMs leave the user's framing unchallenged 88% of the time, against 60% for humans — and framing was the hardest kind of sycophancy to mitigate (Cheng et al., ICLR 2026). On technical tasks, stating your view before asking roughly doubles how often a model flips to a wrong answer, 8.1% vs. 3.5% (Fanous et al., AIES 2025). The result: the user says "caching issue" and the model builds a correct, detailed model of a caching problem that doesn't exist. The Represent phase then produces a plausible alternative model — of the wrong problem. The frame-agreement gate fires earlier, before modeling starts, and questions the problem definition itself.

**Fast exit:** If the user's diagnosis is obviously correct (they have logs, a stack trace, or direct evidence), the gate costs one sentence: "The stack trace points to X and no other component touches this path."

**Elimination check:** The frame-agreement gate catches a diagnosis accepted too early. This catches one reached by ruling everything else out: "not the cache, not the DB, not the network — so it's the deploy." That inference only holds if the list was complete, and the cause you never listed can't be eliminated. If the diagnosis rests on elimination rather than direct evidence:

1. List the hypotheses that were ruled out.
2. Add a row: **"something not on this list."** It stays on the list until direct evidence removes it. Then try to name one concrete candidate for it; if you can't, say so.
3. Find one observation the diagnosis predicts and the eliminated hypotheses don't — then go look for it.

No such observation found yet → call it the "remaining candidate," not the cause. **Fast exit:** if the diagnosis already has direct evidence (a log line, a reproduction, a bisect), skip this.

Why the extra row: with the correct answer removed from a list of options, frontier models still pick a listed one 55–81% of the time (Handler et al., 2026, preprint). People do it too — expert mechanics barely noticed whole branches missing from a fault tree (Fischhoff et al., 1978), and premature closure is the most common cognitive cause of diagnostic error in medicine (Graber et al., 2005).

## Understanding, Not Just Receiving

The human must be able to explain the diagnosis in their own words before acting on it. If they can't, the tool replaced their understanding rather than augmenting it. A diagnosis the human can't explain is a diagnosis they can't update when conditions change.

## Update Decision

```dot
digraph update {
  node [shape=box fontsize=11];
  edge [fontsize=10];
  "Prediction failed" -> "Was the model structurally wrong?";
  "Was the model structurally wrong?" -> "Revise model\n(return to Represent)" [label="yes — missing\ncomponent or\nrelationship"];
  "Was the model structurally wrong?" -> "Tune parameters\n(stay in Intervene)" [label="no — direction\nwas right,\nmagnitude wrong"];
}
```

Tune parameters = single-loop learning. Revise the model = double-loop learning (Argyris). Ashby's Law: if the model can't represent the system's variety, no parameter adjustment will fix it.

**Two-strikes rule:** After two fixes based on the same model have failed, stop tuning. Treat the model as structurally wrong: return to Represent and write the model out fresh — new components, not the old model with adjustments. Repeated patch attempts in the same frame get less effective with each try, not more: most code models lose 60–80% of their debugging effectiveness within two or three attempts (Adnan & Kuhn, *Scientific Reports* 2025).

## Red Flags

Stop and return to Represent if you catch yourself:
- "Let me just try..." (intervening without predicting)
- Reaching for a tool before the human has spoken
- "Close enough" (skipping the observe/update cycle)
- Multiple simultaneous changes (uninterpretable results)
- "It partially worked, let's tune" (may be structural, not parametric)
- Ranking fixes by probability without stating the model they assume
- Accepting the user's diagnosis and starting to model it (frame-agreement gate not checked)
- "It must be X — we ruled out everything else" (elimination check not run)
- Third fix attempt on the same model (two-strikes rule)
- Proposing a log query to settle "A causes B or B causes A?" (Markov equivalent — needs an intervention)

## Rationalizations

| Thought | Reality |
|---------|---------|
| "Trying IS learning" | Predict first, then the result teaches. Without prediction, results are noise. |
| "The tool will figure it out" | No model in → no insight out. |
| "Close enough" | Wrong in a way you haven't identified yet. |
| "The model is implicit" | Implicit models can't be checked or updated. Write it down. |
| "Predicting is overhead" | 30 seconds to predict vs. hours of undirected intervention. |
| "Let me give you a checklist" | Checklist = intervention without representation. Model first. |
| "The user said it's X" | Agreement ≠ diagnosis. State one alternative before accepting. |
| "We ruled everything else out" | Only if the list was complete. Get one piece of positive evidence for X. |

## Examples

- [Flaky integration test](examples/flaky-test.md) — competing models (insertion order vs. race condition), executable verification
- [API latency spike](examples/slow-api.md) — competing models (N+1 vs. index), query counting to distinguish them
- [Design decision: queue vs. database](examples/design-decision.md) — competing approaches (not debugging), observability as the differentiator
- [Cache misses vs. latency](examples/markov-equivalent-cache.md) — formal mode: two models that no observational data can separate, and the third variable that breaks the tie

## Arriving From Another Skill

- **From staleness-check:** You re-read stale information and found it changed. Carry the updated state into your Represent phase rather than building on the old read.
- **From causal-analysis:** You have a DAG and identified causal relationships. Use them as your model in Represent rather than building from scratch. Your prediction should test the edges you're least confident about.
- **From requisite-variety:** You've identified a variety gap or regulation failure. The regulation model is your starting Represent — now ask *why* the regulator fails, which is an R&I question.

## Transition Signals

- **Model reveals a regulation problem** (regulator can't match disturbance variety, "we keep adding rules") → suggest **requisite-variety** to the user.
- **Represent phase needs causal structure from observational data** (confounders, selection bias) → suggest **causal-analysis** to the user.
- **Production is down, what broke?** → if **systematic-debugging** is available, suggest it to the user (forensic, not epistemic).
- **Update reveals structural revision** — the model was wrong, not miscalibrated. If **brainstorming** is available, suggest it to the user to explore the problem space before committing to a new model.
- **Acting on information that may have changed** — turns have passed or the user acted since your last read → suggest **staleness-check** to the user.
- **Model is solid, intervention plan is clear** — if **writing-plans** is available, suggest it to the user. For multi-step fixes, suggest **executing-plans** or **subagent-driven-development**.
- **Prediction is clear and you need to encode it as a test** — if **what-to-test** is available, suggest it to the user. R&I's prediction becomes the test's causal claim.
- **About to change a shared interface** (function signature, default value, API contract, data format) — suggest **propagation-trace** to the user. R&I modeled the system; propagation trace asks "what moves when I change this component?"

R&I is epistemic: *how does this work, and what will happen if I change it?*
