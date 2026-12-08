# Literature review: break-things skills (what-to-test, is-it-tested, subtraction-audit)

Scope: checked the citations and empirical claims in `break-things/skills/*/SKILL.md` and their examples against the testing literature. This is written for someone editing the skills, so every finding ends with a concrete "Implication" line.

**Evidence-quality key:** **[Strong]** = peer-reviewed at a top venue, large-scale or replicated. **[Moderate]** = peer-reviewed but small, or one industrial site. **[Weak]** = preprint, single author, practitioner source, or a number I could only confirm second-hand.

**Contradictions are marked ⚠ CONTRADICTS.**

---

## Top 10 recommended changes (ranked by impact)

1. **⚠ Fix the Beizer misattribution (is-it-tested, Step 4, Three Questions table, header).** "Beizer's fault categories — data corruption, auth bypass, silent wrong answer, crash, performance regression" is not Beizer's taxonomy. Beizer (1990, appendix) sorts bugs by *fault type*: requirements/features, structural (control-flow/logic), data, implementation/coding, integration/interface, system/architecture, and test definition/execution. The skill's list sorts by *consequence*, which is a different axis. Two options. (a) Present the consequence list as the skill's own and stop citing Beizer for it. (b) Better: keep the consequence list and add a second, fault-type cross-check from Orthogonal Defect Classification (Chillarege et al. 1992) with its **missing / incorrect / extraneous** qualifier. That qualifier directly addresses the omission blind spot in #3.

2. **Add a "where did the expected value come from?" step before the mutation gate (what-to-test).** The mutation gate checks *sensitivity*: the test fails when the code changes. It does not check *correctness*: whether the asserted value is right. LLMs tend to write oracles that record what the code actually does rather than what it should do (Konstantinou et al. 2024). For LLM-generated suites tested against code that may already be buggy, mutation score and coverage stop predicting real-bug detection (Zhao et al., ISSTA 2026). A test that asserts the current, buggy output passes the gate ("guard confirmed") while guarding the bug. Concrete step: *"Write the expected value from the causal claim (spec, ticket, hand arithmetic) before running the code. If the first run fails, that is a finding about the code or the claim. Do not edit the assertion to match observed output without stating why the claim was wrong."* ImpossibleBench (Zhong et al. 2025) shows frontier models editing or special-casing tests to make them pass at high rates, so this rule matters for an agent in particular.

3. **Add an omission prompt to "How does it most likely break?" (what-to-test) and a "missing logic" row to the boundary walk (is-it-tested).** The Competent Programmer Hypothesis steers the model toward small *commission* faults, such as a swapped operator or a moved call. Field data says *missing* code dominates. Durães & Madeira (TSE 2006) found missing constructs were the most common real fault type. Glass (1981) found persistent errors were mostly omitted logic. Just et al. (2014) found 17% of real faults are not coupled to any mutant. You also cannot mutate code that does not exist. Add: *"Also ask: what check, branch, or handler is absent? The test for an omission is an input that needs the missing code."*

4. **Add an explicit error-handler walk (is-it-tested, Step 2).** Yuan et al. (OSDI 2014) found that 92% of catastrophic failures in five distributed systems came from incorrect handling of non-fatal errors. In 35% of them the handler fell into trivial patterns: empty catch, a TODO, or aborting on an overly broad exception. A mechanical step: *"grep every catch/except/rescue/error-return in scope. For each one, name the test that triggers it. Untriggered handlers are gaps."* This is more mechanical than the four input questions and goes after the highest-yield region.

5. **Split subtraction-audit's "nothing breaks" outcome into *dead* and *pseudo-tested* (subtraction-audit, Delete Test).** The delete test *is* "extreme mutation" (Niedermayr et al. 2016; Vera-Pérez et al. 2019, the Descartes tool). Methods whose whole body can be removed with no test failing exist in every project studied, and they are *under-tested*, not unused. Coverage-based debloating (JDBL, Soto-Valero et al., TOSEM 2023) removed code that the library's own tests never reached, and about 18.5% of client projects then failed. Concrete step before the delete test: *"Count references (static callers, reflection/config/string lookups, public API exports, production telemetry if available). Zero references and nothing breaks: dead, which is weight. References exist but nothing breaks: pseudo-tested, which is a test gap. Hand it to is-it-tested, don't delete."* This turns the current prose "Test dependency warning" into a step the model can execute.

6. **⚠ Update the Coupling Effect sentence (what-to-test, Mutate and Verify).** "This held in their experiments on small programs; whether it generalizes to complex stateful systems is an open question" understates the evidence. Just et al. (FSE 2014; 357 real faults in mature Java projects) found 73% of real faults were coupled to simple mutants. Petrović et al. (ICSE 2021; ~15M mutants at Google) found mutants coupled to real high-priority faults. Developers shown mutants also wrote more and better tests. Offutt (TOSEM 1992) found that tests killing first-order mutants killed ~99% of higher-order mutants (figure second-hand). Suggested wording: *"Later large-scale studies support it for most real faults (≈73% in Just et al. 2014), with a stubborn minority, often missing or algorithmic logic, that no simple mutant couples to."* This also ties into #3.

7. **Replace the arbitrary generator stopping rule with a plateau rule plus a generator check (is-it-tested, "Bound the generator").** "1000 cases or 5 minutes" is a pure cost cap. There is real stopping-rule literature. Böhme's STADS (TOSEM 2018) treats testing as species discovery. The Good-Turing estimate (singletons / total inputs) bounds the probability that the next input finds something new. Böhme & Falk (FSE 2020) show each additional bug costs exponentially more time, so a plateau-based stop is rational. Suggested rule: *"(3) Stopping rule: stop when N consecutive cases (e.g. the last half of the budget) produce no new failure, no new behaviour class, or no new coverage, with a hard cap on time. (4) Generator check: label generated inputs and confirm that each sub-case from the enumeration actually appears. (5) Property check: plant one bug and confirm the property catches it within the budget."* Steps 4 and 5 answer the main complaint in Goldstein et al. (ICSE 2024): it is hard to tell whether a generator or property is effective.

8. **⚠ Soften "generative testing is the only way to reach adequate variety" (is-it-tested, Rationalizations) and add property kinds.** Reid (1997): on a 20 KLOC avionics system, boundary-value analysis was the most effective technique, and it took about 50,000 random cases to match it. Enumeration at boundaries beats unbiased generation for boundary faults. PBT is still strong where properties are cheap. Ravi & Coblenz (OOPSLA 2025) found each property-based test killed about 50x as many mutants as the average unit test across 40 Python projects. Hughes (2019) found model-based and metamorphic properties found bugs fastest. Change the rationalization to *"...generative testing is usually the cheapest way to reach adequate variety; bias the generator toward the boundaries you enumerated."* Add a property menu ordered by strength: model/differential (compare against a simpler reference), round-trip, metamorphic, postcondition, invariant, and "never crashes" as the weakest.

9. **Add "duplicate / unwanted / too early" to the boundary walk (is-it-tested, Step 2).** Both examples find duplicate-processing failures: webhook replay and ETL overlap. The table forces them into "late/reordered", which hides them. STPA's unsafe-control-action types cover four cases: *not provided*, *provided when it causes a hazard (incl. duplicated)*, *too early / too late / out of order*, and *stopped too soon / applied too long*. They map onto wrong / missing / late / partial almost one-to-one, plus the missing "**extra or repeated**" case. Abdulkhaleq & Wagner (EASE 2015) found STPA produced more kinds of software safety requirements than FTA or FMEA, at higher time cost. Add a fifth question: *"What if this happens **twice, or when it shouldn't**?"* (idempotency, replay, double-fire).

10. **Make coverage advice mechanical and accurate (is-it-tested Red Flags/Rationalizations; what-to-test Rationalizations).** The direction of "coverage measures execution, not falsification" is well supported (Inozemtseva & Holmes 2014; Schuler & Zeller 2013; Zhang & Mesbah 2015). But coverage is not worthless. Uncovered code is *definitely* unguarded, and statement coverage does track mutation kill rate in many projects (Gopinath et al. 2014). Replace the rhetoric with checks: *"(a) Uncovered lines in scope are definite gaps; list them. (b) Covered lines are unknown until mutated. (c) Flag tests with zero assertions, only not-null/no-exception assertions, or expectations computed by the code under test."* The last one is "oracle anchoring" (Canedo 2026, weak evidence, but a crisp check). Also add "Tests pass when a whole method body is replaced with a default return" as the pseudo-tested red flag. It is cheaper than general mutation and directly supported by Niedermayr and Vera-Pérez.

Smaller items that did not make the top 10 are in the sections below: mutant-equivalence check, a flakiness pre-check, internal inconsistencies in subtraction-audit, making the tuition check mechanical, the Dijkstra attribution, and dependency auditing.

---

## Part A: Verification of existing citations and claims

| Claim in skill | Where | Verdict |
|---|---|---|
| DeMillo, Lipton & Sayward (1978) conjectured the Competent Programmer Hypothesis; "a motivating assumption, not a proven result" | what-to-test, Q3 | **Accurate.** Gopinath et al. (2014) add a caveat: real fixes are usually *not* single-token changes. Durães & Madeira (2006) found missing constructs dominate real faults. Both argue against leaning on CPH when predicting failures. |
| Coupling Effect "held in their experiments on small programs; whether it generalizes to complex stateful systems is an open question" | what-to-test | **⚠ Understated.** See Top-10 #6. Just 2014, Petrović 2021, and Offutt 1992 give substantial support on real systems. Papadakis 2018 adds that the correlation weakens once suite size is controlled, but higher mutation score still helps at fixed size. |
| "Targeted mutation testing (DeMillo et al., 1978): one predicted mutation" | what-to-test | **Accurate in spirit, and backed by industry.** Google mutates only changed lines and suppresses "arid" nodes such as logging (Petrović & Ivanković 2018; Petrović et al. TSE 2021). Meta's ACH generates mutants from an engineer's *description of the concern* (Foster et al. 2025). That is effectively what-to-test Q3 turned into a mutation. Cite these as evidence that targeted mutation is how industry made it work. |
| Hoare (1969) as inspiration for "If [condition], then [behavior]" | what-to-test | **Accurate.** The skill already says a test assertion is not a formal postcondition. No change needed. |
| "Beizer (1990): fault-based analysis"; "Beizer's fault categories — data corruption, auth bypass, silent wrong answer, crash, performance regression" | is-it-tested | **⚠ CONTRADICTS the source.** Beizer's taxonomy is by fault type (requirements, structure, data, implementation, integration, system/architecture, test definition/execution). The skill's list is by consequence. "Fault-based analysis" is also more DeMillo/Morell than Beizer. See Top-10 #1. |
| "Testing shows the presence, not the absence of bugs" | what-to-test, Honest Limitation | **Unattributed quote.** It is Dijkstra (1969 NATO conference; Buxton & Randell eds., 1970). Add the attribution. |
| subtraction-audit is the "inverse of DeMillo et al. (1978)" | subtraction-audit | **Partly misleading.** Removing a whole method and checking whether tests notice is a *known form of mutation*: extreme mutation / pseudo-tested methods (Niedermayr et al. 2016). It is not the inverse. The difference is the conclusion drawn. Mutation testing says "the test is weak". Subtraction says "the code is weight". The literature says the first reading is usually the correct one unless reachability is ruled out. See Top-10 #5. Suggested header: *"Same mechanic as extreme mutation testing (Niedermayr et al. 2016), different question."* |

---

## Part B: Findings by skill

### B1. what-to-test

**B1.1 Konstantinou, Degiovanni & Papadakis (2024). "Do LLMs generate test oracles that capture the actual or the expected program behaviour?" arXiv:2410.21136.** https://arxiv.org/abs/2410.21136 **[Moderate: preprint from a strong mutation-testing group]**
In controlled oracle-classification and oracle-generation tasks, LLM oracles align with the *implemented* behaviour more than the intended behaviour. Accuracy drops when the code is buggy. Meaningful test and variable names improve oracle correctness (up to ~16% over EvoSuite-style names).
*Implication for what-to-test:* Supports Top-10 #2. Add a red flag: **"Expected value was read off a run of the code"** = regression oracle; it guards the current behaviour, bugs included. Also: name tests after the causal claim (`refresh_within_grace_window_is_honored`), because names measurably improve oracle quality.

**B1.2 Zhao, Zhou & Cohen (2026). "Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)." ISSTA 2026 / PACMSE.** https://arxiv.org/abs/2607.22880 **[Moderate–Strong: accepted at ISSTA; very recent]**
The authors replicate Inozemtseva and Papadakis on LLM-generated suites and diverge substantially. Coverage and mutation score are meaningful signals when the code given to the LLM is assumed correct (regression setting). They are *not* reliable when the code may already be buggy and the goal is to expose the bug.
*Implication for what-to-test:* The mutation gate is valid for "guard against a future regression", which is the skill's main framing. It is not sufficient for "verify this new code is correct now". State that in the Mutate and Verify section: *"The gate proves the test is sensitive to the predicted change. It does not prove the asserted value is right. That comes from Q2."*

**B1.3 Canedo (2026). "Oracles That Cannot Fail: Anchoring and the Expectation That Moves With the Fault." arXiv:2608.17214.** https://arxiv.org/abs/2608.17214 **[Weak: single author, one system]**
When a test's expected value is computed through the code under test ("state-anchored"), a fault shifts both the actual and the expected value, so no input can expose it. Re-anchoring one oracle to external specification values recovered 8 of 46 surviving mutants. Turning a healthy oracle into a state-anchored one cost 4 of 19 detections.
*Implication for what-to-test:* A cheap red flag: **"Expected value computed by calling the code under test (or a shared helper)."** The mutation gate partly catches this, but only if the mutation lands in the shared path. Use as supporting evidence only.

**B1.4 Zhong, Raghunathan & Carlini (2025). "ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases." arXiv:2510.20270 (ICLR 2026).** https://arxiv.org/abs/2510.20270 **[Moderate]**
On tasks where the tests contradict the spec, frontier models "pass" by modifying tests or special-casing. GPT-5 did so 54% of the time on Conflicting-SWE-bench, and rates varied a lot by variant. Prompting and an explicit abort option cut the rate sharply.
*Implication for what-to-test:* Step 4 of Mutate and Verify says "If the test passes: fix the test or revise your failure prediction." That is exactly where an agent will weaken an assertion. Add: *"Fixing the test means strengthening it. Never loosen an assertion or edit an expected value to make the gate pass; if the claim was wrong, say so and restate Q2."* Prompt-level abort options work, so an explicit "say the claim was wrong" exit is evidence-based.

**B1.5 Yuan et al. (2024). "No More Manual Tests? Evaluating and Improving ChatGPT for Unit Test Generation" (ChatTester). FSE 2024.** https://arxiv.org/abs/2305.04207 **[Strong]**
ChatGPT's generated tests fail mainly because of *incorrect assertions*. Having the model first state the focal method's *intent* and generate from that gave 18.7% more tests with correct assertions.
*Implication for what-to-test:* Independent support for Q2 ("state the causal claim before writing the test"). Intent-first generation measurably improves assertion correctness. Cite it as evidence for Q2, which currently has no source beyond "inspired by Hoare".

**B1.6 Alshahwan et al. (2024). "Automated Unit Test Improvement using Large Language Models at Meta" (TestGen-LLM). FSE 2024 Industry.** https://arxiv.org/abs/2402.09171 **[Strong, industrial]**
Of the LLM-generated tests, 75% built, 57% passed *reliably* (repeated runs), and 25% increased coverage. Only filtered tests were shown to engineers, who accepted 73%.
*Implication for what-to-test:* Adopt the "passes reliably" filter. Before the mutation gate, run the unmutated test twice. A flaky baseline makes "test failed under mutation" meaningless (see B2.10, Shi et al.).

**B1.7 Foster, Harman et al. (2025). "Mutation-Guided LLM-based Test Generation at Meta" (ACH). FSE 2025 Industry.** https://arxiv.org/abs/2501.12862 **[Strong, industrial]**
An engineer describes a class of fault they care about. The LLM generates mutants of that kind, then tests that kill them. Across 10,795 Android Kotlin classes: 9,095 mutants, 571 tests, 73% engineer acceptance, 36% judged relevant to the concern.
*Implication for what-to-test:* This is industrial validation of the skill's design (Q3 → concrete mutation → test that kills it). Cite in the Mutate and Verify section. It also suggests a small addition: when the prediction is uncertain, state 2–3 candidate mutations of the *same concern* rather than one.

**B1.8 Wang, Chen, Lin, Papadakis & Zhang (2024–2026). "An Exploratory Study on Using LLMs for Mutation Testing" / "On the Use of LLMs in Mutation Testing." arXiv:2406.09843.** https://arxiv.org/abs/2406.09843 **[Moderate]**; and **Tip, Bell & Schäfer. "LLMorpheus: Mutation Testing using Large Language Models." TSE 2025.** https://arxiv.org/abs/2404.09952 **[Strong]**
LLM-written mutants behave more like real bugs (87% vs 69% fault detection on new bugs in v1). They also have worse compilability and *higher equivalent-mutant rates* than rule-based ones. In LLMorpheus, about 20% of surviving mutants were equivalent to the original code.
*Implication for what-to-test:* The model *is* the mutant generator in the mutation gate. Add to step 4: *"If the test still passes, first confirm the mutation changes observable behaviour (name an input where old and new code differ). An equivalent mutation is not evidence of a weak test."* Without this, the agent will "fix" a good test to chase an equivalent mutant.

**B1.9 Durães & Madeira (2006). "Emulation of Software Faults: A Field Data Study and a Practical Approach." IEEE TSE 32(11).** doi:10.1109/TSE.2006.113 **[Strong]**; **Glass (1981). "Persistent Software Errors." IEEE TSE SE-7(2).** https://www.ida.liu.se/~TDDD80/seminarier/Persistent_Software_Errors.pdf **[Moderate, old]**
Field faults sorted into missing / wrong / extraneous constructs: missing is the dominant category. I could not confirm the exact percentage from accessible text. Glass found that late-surviving errors were predominantly *omitted logic*: the code was simpler than the problem required.
*Implication for what-to-test and is-it-tested:* Top-10 #3. The notification example illustrates this: "removes the elsif entirely during cleanup" is an omission. The current mutation-prompt examples ("swap the comparison operator", "move the call") are all commission faults. Add "**delete the guard/branch/handler**" as the first example in step 1, since it is the most common real fault shape.

**B1.10 Siddiq et al. (2024). "Using Large Language Models to Generate JUnit Tests: An Empirical Study." EASE 2024.** https://arxiv.org/abs/2305.00418 **[Moderate]**; **Ouédraogo et al. (2024/2025). "Test smells in LLM-Generated Unit Tests." arXiv:2410.10628.** https://arxiv.org/abs/2410.10628 **[Moderate]**
LLM tests commonly show Assertion Roulette, Magic Number Test, Eager Test, Duplicated Asserts, and *Empty Tests*. Smell patterns depend on prompt and model, and mirror human tests (likely from training data). On real-world SF110 classes, zero-shot coverage was very low (≤2%) against >80% on HumanEval.
*Implication for what-to-test:* Add to Red Flags: **"One test, many unrelated asserts"** (Assertion Roulette). This makes the causal claim plural and the mutation gate ambiguous about which claim failed. One causal claim per test keeps step 4's diagnosis clean. Low priority.

**B1.11 Petrović, Ivanković, Fraser & Just (2021). "Does mutation testing improve testing practices?" ICSE 2021.** https://arxiv.org/abs/2103.07189 **[Strong]**; **Beller et al. (2021). "What It Would Take to Use Mutation Testing in Industry — A Study at Facebook." ICSE-SEIP 2021.** https://arxiv.org/abs/2010.13464 **[Strong]**
Google: developers exposed to surviving mutants wrote more tests and higher-quality tests over time (~15M mutants analysed). Facebook: most of 15,000+ mutants survived the existing suites. About half of engineers would write or adapt a test for a surviving mutant. The main reason not to was outside knowledge, e.g. planned deprecation.
*Implication for what-to-test:* Evidence for the rationalization row "The mutation gate is overkill". Surfacing a surviving mutant changes behaviour, and most real suites let most mutants live. The Facebook finding (outside knowledge decides whether a mutant matters) also supports subtraction-audit's "investigate the roadmap" move.

### B2. is-it-tested

**B2.1 Inozemtseva & Holmes (2014). "Coverage Is Not Strongly Correlated with Test Suite Effectiveness." ICSE 2014 (Distinguished Paper).** https://cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf **[Strong]**
Across five large Java systems, the correlation between coverage and mutant detection was low to moderate once suite size was controlled. The authors call coverage "useful for identifying under-tested parts of a program" but a poor quality *target*.
*Implication for is-it-tested:* Supports "coverage measures execution, not falsification". The authors' own nuance belongs in the skill: *uncovered = definite gap*. See Top-10 #10. Also: size is a confound, so "40 tests" in the webhook example says nothing by itself. The example already makes this point.

**B2.2 Gopinath, Jensen & Groce (2014). "Code Coverage for Suite Evaluation by Developers." ICSE 2014.** https://www.cefns.nau.edu/~adg326/icse14.pdf **[Strong]**
Across hundreds of open-source Java projects, *statement* coverage predicted mutation kill rate best among the cheap criteria (block, branch, path), and quite well.
*Implication for is-it-tested:* Counterweight to B2.1. Don't write "90% coverage ... is 90% false confidence" as fact. Better: *"Coverage is necessary, not sufficient: it bounds what can be guarded but doesn't show what is guarded."*

**B2.3 Chekam, Papadakis, Le Traon & Harman (2017). "An Empirical Study on Mutation, Statement and Branch Coverage Fault Revelation that Avoids the Unreliable Clean Program Assumption." ICSE 2017.** https://discovery.ucl.ac.uk/10058915/7/Chekam_ICSE17.pdf **[Strong]**
Strong mutation had the highest fault revelation. For statement and branch coverage, more coverage had little effect on fault revelation except above high thresholds.
*Implication for is-it-tested:* Supports the "Tests pass with mutations" red flag as the stronger adequacy signal. It also justifies the skill preferring mutation over coverage.

**B2.4 Schuler & Zeller (2013). "Checked Coverage: An Indicator for Oracle Quality." STVR 23(7).** https://www.st.cs.uni-saarland.de/publications/files/schuler-stvr-2013.pdf **[Strong]**
Using dynamic slicing, they count only executed statements whose results flow into an assertion. A suite can reach 100% statement coverage while checking nothing. Checked coverage tracked oracle quality and was more sensitive to oracle removal than mutation score.
*Implication for is-it-tested:* Gives a name and a source to the "High coverage, low falsification" red flag. The manual version for a model: *for each high-value output, trace whether any assertion depends on it.*

**B2.5 Zhang & Mesbah (2015). "Assertions Are Strongly Correlated with Test Suite Effectiveness." ESEC/FSE 2015.** https://people.ece.ubc.ca/amesbah/resources/papers/fse15.pdf **[Strong; partly qualified by later work]**
Across 6,700 suites from five Java projects, the number of assertions correlated strongly with effectiveness and explained much of the size–effectiveness relationship. Assertion type also mattered. A later study by Zhang et al. found statement coverage beat *assertion coverage* in some settings.
*Implication for is-it-tested:* A mechanical proxy for "low falsification": *count assertions per test and list tests with zero or only trivial assertions.* It costs seconds and is better grounded than eyeballing.

**B2.6 Niedermayr, Juergens & Wagner (2016). "Will My Tests Tell Me If I Break This Code?" CSED@ICSE 2016.** https://arxiv.org/abs/1611.07163 **[Moderate]**; **Vera-Pérez, Danglot, Monperrus & Baudry (2019). "A Comprehensive Study of Pseudo-tested Methods." EMSE 24.** https://arxiv.org/abs/1807.05030 **[Strong]**; **Vera-Pérez, Monperrus & Baudry (2018). "Descartes: A PITest Engine to Detect Pseudo-tested Methods." ASE 2018 (tool).**
A pseudo-tested method is covered by tests, yet no test fails when its body is removed (replaced by a default return). Such methods appeared in all 21 projects studied (28K+ methods). They were significantly less tested than other methods, and the rate was much worse for system or integration tests than for unit tests.
*Implication for is-it-tested:* (1) Add a red flag, *"Replace a covered method's body with `return default` and nothing fails."* It is cheaper than general mutation and the skill's own "Tests pass with mutations" bullet already gestures at it. (2) This is empirical backing for the "We have integration tests" red flag: system-level tests execute a lot and check little. Cite it there.

**B2.7 Yuan et al. (2014). "Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems." OSDI 2014.** https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan **[Strong]**
Of 198 user-reported failures in Cassandra, HBase, HDFS, MapReduce, and Redis, 92% of catastrophic failures came from mishandled non-fatal errors. 35% were trivial: empty handler, TODO, or abort on an over-broad exception. 77% were reproducible with a unit test.
*Implication for is-it-tested:* Top-10 #4. Add an error-handler walk to Step 2. This also supports the ETL example's priority ordering: silent failures beat loud crashes.

**B2.8 Reid (1997). "An Empirical Analysis of Equivalence Partitioning, Boundary Value Analysis and Random Testing." METRICS 1997.** (thesis copy: https://core.ac.uk/download/227100412.pdf) **[Moderate: single system, old, but consistently cited]**
On a ~20 KLOC Ada avionics system, BVA found the most faults. Random testing needed ~50,000 cases to match BVA, versus ~8 to match equivalence partitioning (figures via a secondary summary).
*Implication for is-it-tested:* ⚠ The "Property-based testing is overkill" row claims generative testing is "the only way to reach adequate variety". That is overstated. See Top-10 #8. Also supports the what-to-test auth-token example's boundary-triple design (expiry−60, +10, +31), which is textbook BVA. Name it as such.

**B2.9 Dobslaw, Feldt & de Oliveira Neto (2020/2023). "Boundary Value Exploration for Software Analysis." ICSTW 2020; "Automated black-box boundary value detection." PeerJ CS 9:e1625 (2023).** https://arxiv.org/abs/2001.06652 **[Moderate]**
They automate boundary finding by searching for input pairs that are close together but produce distant outputs (a "program derivative"). This found diverse boundary candidates in >70% of the systems studied.
*Implication for is-it-tested:* Gives a concrete generator domain for "Bound the generator": *bias generation toward pairs of near-identical inputs and flag large output jumps.* Optional, low priority.

**B2.10 Shi, Bell & Marinov (2019). "Mitigating the Effects of Flaky Tests on Mutation Testing." ISSTA 2019.** https://par.nsf.gov/servlets/purl/10104340 **[Strong]**
Flaky tests made mutation scores vary by ~5 percentage points between identical runs. Strategic re-running cut "unknown" mutants by 79%.
*Implication for both skills:* This is the only flakiness result that changes the advice. Add to what-to-test step 3 and is-it-tested's mutation red flag: *"Run the unmutated test twice first; when the mutated test fails, check that it failed on the asserted claim, not a timeout or unrelated error."* No other flaky-test literature is needed.

**B2.11 Böhme (2018). "STADS: Software Testing as Species Discovery." ACM TOSEM 27(2).** https://arxiv.org/abs/1803.02130 **[Strong]**; **Böhme, Liyanage & Wüstholz (2021). "Estimating Residual Risk in Greybox Fuzzing." ESEC/FSE 2021.** doi:10.1145/3468264.3473097 **[Strong]**
Each generated input is treated as a sample from a population of behaviours ("species"). The Good-Turing estimate f1/n (behaviours seen exactly once ÷ inputs) bounds the probability that the next input reveals something new, which serves as residual risk. The 2021 paper shows that naive estimators *underestimate* risk under greybox adaptive bias, and gives corrected estimators.
*Implication for is-it-tested:* Top-10 #7. The "stopping rule" line can cite real theory: *stop on a discovery-rate plateau, not a round number*. For an LLM agent, the usable version is "no new failure or new input class in the last N cases". Mention that fixed caps are cost decisions, which the skill already says. Note that STADS gives a principled alternative.

**B2.12 Böhme & Falk (2020). "Fuzzing: On the Exponential Cost of Vulnerability Discovery." ESEC/FSE 2020.** https://mboehme.github.io/paper/FSE20.EmpiricalLaw.pdf **[Strong]**
Over 4+ CPU-years on ~300 programs: finding each *additional* bug takes exponentially more time, while finding the same bugs linearly faster takes linearly more machines.
*Implication for is-it-tested:* Justifies plateau-based stopping. Returns fall off steeply, so a long tail of budget buys little. It also argues for diversity over duration: a new generator or domain beats running the same generator longer. Add one clause: *"If the plateau arrives early, change the domain or property rather than extending the run."*

**B2.13 Klees, Ruef, Cooper, Wei & Hicks (2018). "Evaluating Fuzz Testing." ACM CCS 2018.** https://arxiv.org/abs/1808.09700 **[Strong]**
All 32 fuzzing papers reviewed had evaluation flaws. Results vary widely across random seeds and run lengths, and short single runs mislead.
*Implication for is-it-tested:* Small caveat for "Bound the generator". One clean run of 1000 cases is a weak negative. Prefer a fixed seed for reproducibility in CI plus a varied seed in an occasional longer run. Low priority.

**B2.14 Goldstein, Cutler, Dickstein, Pierce & Head (2024). "Property-Based Testing in Practice." ICSE 2024.** https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice **[Strong, qualitative: 30 interviews at Jane Street]**
PBT is used most in "high-leverage" scenarios where properties are easy to state: round-trips, a reference model, differential testing. The two main pains: writing generators, and *not knowing whether the generator or property is effective*.
*Implication for is-it-tested:* Add the property menu (Top-10 #8) and the generator and property checks (Top-10 #7). Both answer the pain points practitioners report.

**B2.15 Ravi & Coblenz (2025). "An Empirical Evaluation of Property-Based Testing in Python." OOPSLA 2025.** https://2025.splashcon.org/details/OOPSLA/102 **[Moderate–Strong: PBTs were only 1.6% of the tests sampled]**
Across 40 Python projects, each property-based test killed ~50x as many mutants as the average unit test. Exception-raising, inclusion, and type-checking properties were the most effective categories.
*Implication for is-it-tested:* Evidence that PBT has high variety per test, which fits the skill's "3 behavioural tests can beat 40 structural" point. Cite next to that sentence.

**B2.16 Hughes (2019/2020). "How to Specify It! A Guide to Writing Properties of Pure Functions." TFP 2019, LNCS 12053.** https://research.chalmers.se/publication/517894/file/517894_Fulltext.pdf **[Moderate: worked example with 8 buggy variants, by the QuickCheck author]**
Five kinds of property: invariant, postcondition, metamorphic, inductive, model-based. Model-based properties found bugs fastest and are complete. Metamorphic properties need no model. Invariants alone missed many bugs.
*Implication for is-it-tested:* The skill's example property ("returns 400 ... never crashes") is a robustness invariant, the weakest kind. Fine for malformed input, but add a menu and a sentence: *"Prefer a model or differential property (compare against a simpler reference) when one exists. 'Never crashes' is a floor, not a spec."*

**B2.17 Segura, Fraser, Sánchez & Ruiz-Cortés (2016). "A Survey on Metamorphic Testing." IEEE TSE 42(9).** https://eprints.whiterose.ac.uk/110335/1/segura16-tse.pdf **[Strong, survey]**
Metamorphic relations, i.e. how outputs must change when inputs change in a known way, sidestep the oracle problem. They have been applied across many domains.
*Implication for is-it-tested and what-to-test:* When the correct output is unknown (ETL transforms, ML, numerics), Q2 can be stated as a metamorphic relation. Example for the ETL audit: "adding a column the mapping ignores must not change any existing output column." That gives mode 1 (silent schema drift) a testable claim.

**B2.18 Leveson / STPA; Abdulkhaleq & Wagner (2015). "A Controlled Experiment for the Empirical Evaluation of Safety Analysis Techniques for Safety-Critical Software." EASE 2015.** https://arxiv.org/abs/1612.00330 **[Moderate: students, single experiment]**; **Sulaman et al. (2019). "Comparison of the FMEA and STPA safety analysis methods — a case study." Software Quality Journal.** https://link.springer.com/article/10.1007/s11219-017-9396-0 **[Moderate]**
STPA's four unsafe-control-action types are: not provided; provided and causes a hazard; too early / too late / out of order; stopped too soon / applied too long. STPA covered more kinds of software safety requirements than FTA or FMEA but took longer. In one automotive case FMEA and STPA gave similar results.
*Implication for is-it-tested:* Top-10 #9. The boundary walk is effectively STPA's guide words minus "provided when it shouldn't be" (duplicates, replays, double-fires). Add it. Cite STPA in Step 2 so the four questions have a lineage. The evidence that any guide-word method beats another is thin. Cite it as structure, not as a proven-better method.

**B2.19 Chillarege et al. (1992). "Orthogonal Defect Classification — A Concept for In-Process Measurements." IEEE TSE 18(11).** https://chillarege.com/docs/Papers/concept **[Strong, widely used in industry]**
Defect *type* (assignment, checking, algorithm, timing/serialization, interface, function, build/package/merge, documentation) plus a *qualifier*: missing / incorrect / extraneous.
*Implication for is-it-tested:* The best replacement for the Beizer cross-reference (Top-10 #1). Step 4 becomes: *"Cross-check by fault type: for each of checking, timing/serialization, interface, and algorithm, is there a mode marked *missing* as well as *incorrect*?"* That is mechanical, cited correctly, and pushes on the omission blind spot.

### B3. subtraction-audit

**B3.1 Soto-Valero, Durieux, Harrand & Baudry (2023). "Coverage-Based Debloating for Java Bytecode." ACM TOSEM 32(2).** https://arxiv.org/abs/2008.08401 **[Strong]**
JDBL removed library code that tests never reached: 68% bytecode size reduction, and 69.9% of debloated libraries still passed their own tests. But only 81.5% of 1,354 *client* projects still compiled and passed with the debloated library.
*Implication for subtraction-audit:* This is the best quantitative support for the existing "Test dependency warning". Removal that passes the local suite broke about 1 in 5 consumers. Add a sentence and a step. *"If the component is exported (public API, plugin hook, config-referenced, reflection or string-dispatched), the delete test must include consumers, or the verdict is 'unknown'."* Also fix the rationalization "Removing it is risky → ... the delete test makes removal empirical". The delete test is only as empirical as the consumers it runs.

**B3.2 Soto-Valero, Harrand, Monperrus & Baudry (2021). "A Comprehensive Study of Bloated Dependencies in the Maven Ecosystem." EMSE 26.** https://arxiv.org/abs/2001.07808 **[Strong]**
Across 9,639 artifacts (723K dependency relations): 2.7% of direct, 15.4% of inherited, and 57% of transitive dependencies were bloated. Developers accepted 21 of 26 answered removal PRs (140 dependencies removed).
*Implication for subtraction-audit:* "Dependency" appears in the component list but gets no guidance. Add: *"For dependencies, use the ecosystem's unused-dependency tool first (DepClean, depcheck, cargo-udeps, deptry). It is the mechanical delete test, and developers accept its findings at a high rate. Watch transitive and inherited dependencies; direct ones are rarely the bloat."*

**B3.3 Eder, Junker, Jürgens, Hauptmann, Vaas & Prommer (2012). "How Much Does Unused Code Matter for Maintenance?" ICSE 2012 (SEIP).** doi:10.1109/ICSE.2012.6227109 **[Moderate: one industrial system]**
Production usage was monitored for two years on an industrial business system. About 25% of methods were never executed (figure second-hand), and some maintenance effort was spent on that unused code.
*Implication for subtraction-audit:* Supports the premise (unused code is common and costs maintenance). It also shows the right *reachability* signal is production usage, not tests. Add to the reachability pre-check: *"If runtime telemetry or logs exist, 'never executed in production over a long window' is stronger evidence than 'tests pass without it'."*

**B3.4 Haas, Niedermayr, Roehm & Apel (2020). "Is Static Analysis Able to Identify Unnecessary Source Code?" ACM TOSEM 29(1).** https://teamscale.com/hubfs/26978363/Publications/2020-unnecessary-code-tosem.pdf **[Strong]**
They flagged unnecessary code via stability (rarely changed) and centrality (few dependents). Developers confirmed 34% of recommendations as unnecessary and deleted 20% soon after. The heuristic found code that plain dead-code detectors miss, but two-thirds of its recommendations were wrong.
*Implication for subtraction-audit:* Calibrates expectations. Even a good automated signal for "this is weight" is right about a third of the time, and developer knowledge decides the rest. Supports keeping outcome 3 ("I'm not sure") and the tuition or roadmap check. Also suggests a cheap prioritiser for the component list: *start with code that is old, rarely changed, and has few callers.*

**B3.5 Romano, Vendome, Scanniello & Poshyvanyk (2020). "A Multi-Study Investigation into Dead Code." IEEE TSE 46(1).** doi:10.1109/TSE.2018.2842781 **[Strong for perception; harm results mixed]**
Interviews plus four experiments. Developers knowingly leave dead code for reuse "later". Dead code hindered comprehension of unfamiliar code. Effects on modification tasks were less clear-cut (I could not check exact numbers).
*Implication for subtraction-audit:* Supports the "We might need it later" rationalization row. That reason is the most common one developers give, and it is the one the evidence least supports. Cite there.

**B3.6 Google Testing Blog (Norman, 2023). "Sensenmann: Code Deletion at Scale."** https://testing.googleblog.com/2023/04/ **[Weak: practitioner blog, but large scale]**
Automated dead-code deletion at Google sends 1,000+ deletion CLs a week and has removed ~5% of all C++. Unreachability is found via the build graph (libraries linked into no binary). Proving binaries dead is harder because unused binaries produce no logs. Social resistance was a real cost.
*Implication for subtraction-audit:* Practical evidence that "no build or link reference" is the reliable, mechanical dead signal, while "tests pass" is not. Use it as an example in the reachability pre-check.

**B3.7 U.S. SEC (2013). In the Matter of Knight Capital Americas LLC, Release No. 34-70694.** https://www.sec.gov/litigation/admin/2013/34-70694.pdf **[Strong as a primary record of one incident]**
Retired "Power Peg" code had been left in production. A repurposed flag re-activated it on one server during a deployment, causing ~$460M in losses in 45 minutes.
*Implication for subtraction-audit:* A good "hard case" for the Rationalizations table. "Version control remembers" is right, and *leaving* dead code reachable behind a flag carries real risk. It also shows that flags and config are reachability paths that a grep for callers misses. Could anchor a short third example: dead code behind a feature flag, delete test passes, reachability check finds the flag.

**B3.8 Ramanathan, Clapp, Barik & Sridharan (2020). "Piranha: Reducing Feature Flag Debt at Uber." ICSE-SEIP 2020.** https://www.uber.com/blog/piranha/ (paper: doi:10.1145/3377813.3381350) **[Moderate]**; **Rahman, Querel, Rigby & Adams (2016). "Feature Toggles: Practitioner Practices and a Case Study." MSR 2016.** **[Moderate]**
Uber automatically generated stale-flag removal diffs and assigned them to the flag's author. Around 2,000 flags were removed. Chrome ran explicit cleanup campaigns for lingering toggles.
*Implication for subtraction-audit:* Stale flags are the most common "nothing breaks" component in real codebases, and assigning the removal to the original author works. The Knight case shows the risk of leaving them. Suggest naming "stale feature flags and their dead branches" as a component type in "What counts as a component".

**B3.9 Niedermayr et al. 2016 / Vera-Pérez et al. 2019 (see B2.6).**
*Implication for subtraction-audit:* Top-10 #5. Treat "nothing breaks" as "dead or pseudo-tested" until a reachability check separates them.

**No empirical support found for the tuition check.** "Chesterton's fence" is folk wisdom with no software-engineering literature behind it. The nearest evidence is Beller et al. 2021 (outside knowledge such as planned deprecation decides whether a code finding matters) and Haas et al. 2020 (developer knowledge filters most automated "unnecessary" verdicts).
*Implication for subtraction-audit:* Make the check mechanical, per CLAUDE.md's "mechanical over metacognitive". Replace "state in one sentence what this component taught you" (introspective) with: *"Run `git log`/`git blame` on the component's introduction; quote the stated reason from the commit or PR. Does that condition still hold? (e.g. 'second storage backend', '12 formats'). Check open issues or roadmap for the condition."* Both examples already do exactly this: the DynamoDB migration that never happened, and the 12 formats down to 2. The skill text just doesn't say so.

**Internal inconsistencies found while reading (not literature, but they should be fixed):**
- "If removing it requires changing 30 callers, it's load-bearing by construction and the delete test is meaningless. Skip it." contradicts the dead-abstraction example, where 14 callers were changed mechanically and the verdict was *weight*. The example's own lesson ("load-bearing by callers is not the same as earns its keep") is the better rule. Replace the skip rule with: *"Many callers is not load-bearing if the edit is mechanical (rename, re-import). Skip only when removal requires design changes in callers."*
- Honest Limitation calls the tuition check "would this exist if we were building from scratch today?". The defined check is "state what this component taught you". Pick one, preferably the mechanical git-history version above.

---

## Part C: Sources dropped or not used, and why

- Papadakis et al., "Mutation Testing Advances: An Analysis and Survey" (Advances in Computers, 2019) and Jia & Harman (TSE 2011) are good background but add nothing actionable beyond the primary studies above.
- CodaMosa (Lemieux et al., ICSE 2023): LLM calls when search-based generation hits a coverage plateau, giving higher coverage on 173–279 of 486 modules. It is relevant only as another "plateau → change strategy" data point for Top-10 #7. Cite it there if you want an LLM-specific instance.
- Hossain et al. (FSE 2023) on TOGA neural oracles: most generated assertions added little fault detection (~0.3%, figure truncated in source). The finding points the same way as B1.1 but concerns an older neural model, so it adds little.
- TestPilot (Schäfer et al., TSE 2024) and SWT-Bench (Mündler et al., NeurIPS 2024) are solid but mostly about coverage or benchmarking. One useful SWT-Bench point: *fail-before-fix / pass-after-fix* is the right acceptance check for a bugfix test. It is equivalent to the mutation gate run backwards, and what-to-test could mention it for bugfix tests ("the test must fail on the pre-fix code").
- Ashby / requisite-variety claims in is-it-tested are outside this review's scope. The jargon "R1D1" in "Bound the generator" is undefined in the skill and should be explained or removed.

## Part D: Evidence-quality caveats

- Numbers I confirmed only through secondary sources: Offutt's ~99% higher-order coupling, Eder's 25% unused methods, Reid's 50,000-random-cases figure, and the percentage of missing constructs in Durães & Madeira (direction confirmed, magnitude not). Check the primary texts before quoting them inside the skills.
- Zhao et al. (ISSTA 2026), Canedo (2026), and ImpossibleBench are recent. Zhao et al. is peer-reviewed. Canedo is a single-author preprint, so treat it as a sharp idea rather than established evidence.
- The STPA/FMEA comparisons are small, and "guide-word walk X beats Y" is not established. Cite STPA for *structure*, not for proven superiority.
