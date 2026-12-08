# Debug with a Model

`/representing-and-intervening` — based on Hacking (1983), Schon (1983) · [Full skill](../systems-analysis/skills/representing-and-intervening/SKILL.md)

## When to use

Something is broken or behaving unexpectedly and you don't know why. You have a guess, but you haven't tested it. Or Claude is about to start changing things without explaining what it thinks is happening.

Auto-triggers on: "why is this happening", unexplained behavior, gaps between expected and observed.

## What it does

Forces a predict-then-observe loop before any fix:

1. **Represent** — state a model of what's wrong, plus a competing one if any is plausible (or one sentence on why nothing competes)
2. **Predict** — write down what you'd expect to see if each model is correct
3. **Intervene** — pick the cheapest test that distinguishes between models
4. **Observe** — compare prediction to reality
5. **Update** — revise the model or fix the problem

The hard rule: no fix, bypass, or diagnostic action without first stating what you expect and why.

When two models resist a distinguishing test, Claude writes each as a causal graph and runs causal-analysis's `dag_check.py` in comparison mode. If the models are Markov equivalent ("A causes B" vs. "B causes A"), the script says no log query can settle it and only an intervention will. Otherwise it lists the observations that would separate them. After two failed fixes based on the same model, Claude rebuilds the model instead of trying a third.

Two checks guard the diagnosis itself. If you hand Claude a diagnosis, it restates it as a question, names one alternative that would produce the same symptoms, and names an observation that would tell them apart. If a diagnosis was reached by ruling everything else out, Claude asks for one piece of positive evidence for it — "we eliminated the others" only works if the list was complete.

## What to expect

You'll see Claude slow down. Instead of immediately suggesting a fix, it names two or more possible causes, predicts an observable difference between them, and tests the cheapest one first. If the first test doesn't distinguish, it picks another.

For simple, obvious problems, the skill scales down — one sentence for the model and prediction, then proceed. It doesn't force ceremony on a typo.

## Example

A test passes locally, fails 30% of the time in CI.

- **Model A:** Missing `ORDER BY` — CI runs tests in parallel, so row order varies
- **Model B:** Race condition in shared test state
- **Distinguishing test:** Check CI config for parallel runner (free, instant)
- **Observation:** Parallel runner confirmed
- **Action:** Add `ORDER BY`, run 50 iterations, all pass

Without the skill, Claude might start adding `sleep` calls for a race condition that doesn't exist.
