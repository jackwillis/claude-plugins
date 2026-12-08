---
name: what-to-test
description: Use when designing tests for a feature, bugfix, or acceptance criterion — especially when asking "what tests do I need?", "how do I test this?", "what should I assert?". Triggers on writing implementation code that needs tests, acceptance criteria that need verification, test design decisions.
---

# What to Test

Predict how the code will break before writing the test. Sources: DeMillo, Lipton & Sayward (1978), Hoare (1969).

## Proportionality

Not every test needs the full sequence. If the guard is obvious, the causal claim is a single assertion, and the failure mode has one plausible shape — answer the three questions in one sentence each and write the test. Run the mutation gate if the test guards something non-trivial. Scale the ceremony to the cost of a missed regression.

## Three Questions

| Question | What it produces | Source |
|----------|-----------------|--------|
| **What are you guarding against?** | The specific regression or acceptance criterion — a thing that could go wrong, not a vague "it should work." | — |
| **What's the causal claim?** | "If [condition], then [behavior]." The test's contract — its reason to exist. | Inspired by Hoare (1969): a test assertion is not a formal postcondition, but the discipline of stating the contract before writing the test is the same. |
| **How does it most likely break?** | The predicted failure mode. Determines test placement (unit vs integration), assertion shape, and what negative cases matter. Ask about omission first: what guard, branch, or error handler could be *missing*? Errors that survive late into large projects are predominantly omitted logic (Glass, 1981), and missing code is what mutation can't reach — you can't mutate code that isn't there. 17% of real faults in one study coupled to no simple mutant (Just et al., 2014). | DeMillo et al. (1978) conjectured that real faults are small deviations from correct programs (Competent Programmer Hypothesis). This is a motivating assumption for mutation testing, not a proven result. |

## Where the Expected Value Comes From

Write the expected value from the causal claim (question 2) **before** running the code. Never copy it from the code's current output. A test that asserts whatever the code returns today will pass the mutation gate and guard the bug, if there is one — the gate proves the test is sensitive to change, not that the asserted value is right.

If the test fails against the current code, that's a finding, not a reason to loosen the assertion. Decide which is wrong — the code or the claim — and say so. Never edit an assertion just to make the gate pass.

## Mutate and Verify

After writing the test, verify it guards what you claimed:

0. **Run the unmutated test twice.** If it doesn't pass both times, it's flaky and the gate below means nothing. Fix that first.
1. **State the mutation** in plain English. This is the failure mode from question 3, made concrete: "delete the nil check", "remove the `else` branch", "move the notification call from the elsif branch to the if branch", "swap the comparison operator." Prefer a deletion when question 3 found an omission risk.
2. **Introduce the mutation.** Make the edit.
3. **Run the test.** Show the output.
4. **Confirm failure.** If the test fails: the guard works. Revert and move on. If the test passes: first check the mutation actually changed observable behavior (some mutations are equivalent — the program does the same thing either way). If it did, the test doesn't guard what you claimed — fix the test or revise your failure prediction. The equivalence check matters more for LLM-written mutations: about 20% of surviving ones were equivalent in one study, against 5% for a rule-based tool (Tip et al., LLMorpheus, TSE 2025).
5. **Revert the mutation.**

Don't reason about whether the test *would* catch the mutation. Introduce it and run the test.

This is targeted mutation testing (DeMillo et al., 1978): one predicted mutation, one verification. DeMillo et al. also conjectured a Coupling Effect — that tests catching simple mutations tend to catch complex ones. Later work on real projects largely supports it: 73% of 357 real faults were coupled to simple mutants (Just et al., 2014), and at Google's scale mutants were coupled with real faults (Petrović et al., 2021). The minority that aren't are often missing or algorithmic logic — which is why question 3 asks about omission first.

## Red Flags

- **Can't name what breaks.** If you can't state the regression, you can't test for it. Return to question 1.
- **Test mirrors implementation, not behavior.** The causal claim should describe what the user/caller observes, not how the code is structured internally. Implementation-mirroring tests break on refactor and guard nothing.
- **Happy path only.** Question 3 asks how it breaks. If your tests only cover the success path, you skipped the question.
- **Mutation gate skipped.** "I'm sure it works" is not verification. Run it.
- **Test passes with the mutation.** The test doesn't guard what you think. This is the most important signal the skill produces.
- **Expected value came from running the code.** The test records current behavior, bugs included. Derive it from the causal claim.
- **Loosening an assertion to get green.** The test was telling you something. Decide whether the code or the claim is wrong.

## Rationalizations

| Thought | Reality |
|---------|---------|
| "Obviously it needs a test for X" | Obvious tests often test the framework, not the behavior. State the causal claim. |
| "I'll add more tests later" | Often means never, or means after the regression ships. Guard the predicted failure now. |
| "High coverage means it's tested" | Coverage measures execution, not falsification. A test that runs code but asserts nothing has 100% coverage and 0% value. |
| "The mutation gate is overkill" | One edit + one test run. If your test suite is fast, this costs seconds. If it's slow, target the mutation gate at non-trivial guards — the proportionality section applies here too. |
| "I know this test works" | You know it passes. You don't know it *guards*. Mutate and verify. |

## Honest Limitation

Testing shows the presence, not the absence of bugs (Dijkstra, NATO Software Engineering Techniques conference, 1969). This skill guards against *predicted* failures. The most dangerous bugs are the ones nobody anticipated. For systematic exploration of the failure space beyond prediction, use `is-it-tested`.

## Examples

- [Notification branch guard](examples/notification-branch-guard.md) — predicted branch-move regression, two negative assertions, mutation confirmed
- [Auth token expiry guard](examples/auth-token-expiry-guard.md) — boundary-value test for grace period, clock stub trade-off, two mutations tested

## Arriving From Another Skill

- **From representing-and-intervening:** R&I's Predict phase identified what should happen. The prediction is your causal claim — carry it directly into question 2. The failure mode R&I was least confident about is your priority for question 3.
- **From staleness-check:** A re-read revealed something changed since you last looked. The thing that changed is context for question 1 (what you're guarding against) — if the code moved, your old test target may be wrong.
- **From propagation-trace:** Each breaking consumer from the trace is your answer to question 1 (what you're guarding against). The behavioral break — structurally compatible but semantically wrong — is the predicted failure mode for question 3.

## Transition Signals

- **Need to understand the system before you can predict failures** — suggest **representing-and-intervening** to the user. You need a model before you can predict how it breaks.
- **Want to evaluate the whole suite, not just this change** — suggest **is-it-tested** to the user.
- **Ready to write the test using TDD's red-green cycle** — if **test-driven-development** is available, suggest it to the user. `what-to-test` decides *what*; TDD executes *how*.
- **The predicted failure mode reveals a design problem** — the code is structured in a way that makes the failure likely. Suggest **representing-and-intervening** to the user to model the design before testing around it.
- **The feature feels heavy after writing tests** — suggest **subtraction-audit** to the user. The tests you just wrote give you the safety net to try deletions. The subtraction audit inverts this skill's logic: instead of "introduce a fault, confirm the test catches it," it's "remove the component, confirm something breaks."

what-to-test is predictive: *what will break, and does the test catch it?*
