---
name: disfluent
description: Use when editing AI-generated text before sharing or reviewing your own AI-assisted work — especially when the text feels too smooth, too authoritative, or too easy to accept uncritically. Triggers on "make this rougher", "add friction", "disfluent", "I don't want people to just accept this", "make me think about this".
---

# Disfluent: Strategic Friction for AI Text

People adopt AI answers without checking them. Shaw & Nave (2026) call it cognitive surrender: in three preregistered experiments (N = 1,372), participants often adopted faulty AI answers, and their confidence rose about 12 points with AI access — by the same amount whether the AI was right or wrong.

The name of this skill oversells one thing. Making text *harder to read* doesn't reliably make people think harder — the classic hard-to-read-font effect failed when pooled with 16 replications (Meyer et al., 2015), and Shaw & Nave propose but never tested disfluency as a remedy. What does reduce overreliance, across several studies: making verification cheap, showing where the uncertainty actually is, and offering a specific alternative to the AI's answer.

So the skill does two things. It **strips rhetorical authority cues** — connectives, tidy conclusions, persuasive triplets — that make claims feel settled. And it **puts specific, checkable flags exactly where the uncertainty is**, and nowhere else. The result should read *plainer*, not rougher. Friction is the point only where a claim needs checking.

## Your Task

When given text to make disfluent:

1. **Run the surface pass** — strip fluency markers that create false authority
2. **Run the epistemic pass** — find where fluency hides real uncertainty
3. **Apply the appropriate mode** — draft (annotations) or share (rephrased)
4. **Present the result** with a brief summary of changes

**Proportionality:** If the text is short or already plain — direct observations, sourced numbers, no conclusions drawn for the reader — say so in one line and return it unchanged. Adding friction to text that has nothing to hide teaches the reader that brackets mean nothing.

## Two Modes

**Draft mode** (default): For self-review. Uses bracket annotations, direct questions, explicit markers like `[unsupported]`, `[how measured?]`, `[your judgment]`. Blunt. The writer sees exactly where the friction is.

**Share mode**: For text going to others. Weaves uncertainty into prose naturally — still disfluent, but professional. Rephrases rather than annotates.

**Mode inference:**
- Default: draft mode
- Explicit: `/disfluent share` or `/disfluent draft`
- Inferred: if the text is addressed to someone ("Hi team," "Dear X") or the user asked for text meant for others, use share mode automatically

---

## PASS 1: SURFACE (MECHANICAL)

Strip rhetorical cues that make claims feel settled. This pass makes the text shorter and plainer, not harder to read — the goal is to remove borrowed authority, not to add difficulty.

### 1. Strip False Connectives

**Kill list:** Furthermore, Additionally, Moreover, It's worth noting that, Importantly, It should be noted that, In addition, What's more, Notably, Significantly, Crucially

These words create the illusion of logical flow where there is none. They signal "I have built an argument" when the text is just listing claims. Readers assume connectives are *meaningful* — that "furthermore" signals a logical relationship the writer intends. Stripping it removes a false pragmatic inference, not just a word.

**Before:**
> Furthermore, the team has improved deployment frequency. Additionally, error rates have dropped. Moreover, customer satisfaction scores are up.

**After:**
> The team has improved deployment frequency. Error rates have dropped. Customer satisfaction scores are up.

Now the reader has to decide whether these three facts are related or just adjacent. But note: readers will try to find coherence in whatever you replace it with, including the absence of connectives. There's no neutral voice — just different signals.

---

### 2. Break False Completeness

**Kill list:** In conclusion, This represents a major step, Overall, Taken together, In summary, This demonstrates that, These findings suggest that, This underscores the importance of

Neat conclusions signal "you can stop thinking now." Cut them. If the evidence is good, the reader will draw the conclusion themselves. If they don't, the evidence wasn't strong enough.

**Before:**
> Response times have improved by 40% since the migration. Error rates are down. In conclusion, the migration to microservices has been a clear success, demonstrating the value of modern architectural patterns.

**After:**
> Response times have improved by 40% since the migration. Error rates are down.

---

### 3. Break Parallel Structure

Rule of three, balanced lists, symmetric phrasing — these signal "this is complete and considered." Real analysis is usually uneven. Some points matter more. Some are uncertain. The structure should reflect that.

Target the triplets that read as *selling*. When readers know the writer is trying to persuade, three positive claims persuade most and a fourth tips them into skepticism (Shu & Carlson, 2014) — the triplet is a persuasion device. A plain list of three facts in a neutral report doesn't need breaking.

**Before:**
> The platform offers improved reliability, enhanced scalability, and better developer experience.

**After:**
> The platform is more reliable. It may scale better, though we haven't load-tested past current traffic. Developers say they prefer it.

---

### 4. Reduce Subordination

Complex sentences with multiple dependent clauses are hard to argue with — not because they're right, but because it's hard to isolate which part you disagree with.

**Before:**
> By leveraging the new caching layer, which was designed to handle the increased throughput requirements that emerged after the Q3 traffic spike, the team was able to reduce p99 latency by 60%.

**After:**
> The team added a caching layer after the Q3 traffic spike. p99 latency dropped 60%. [Was it the cache, or did traffic also change?]

---

## PASS 2: EPISTEMIC (JUDGMENT)

Find where fluency hides real uncertainty. The analogy to automation is suggestive: operators lose skill precisely when automation needs them most. If readers stop engaging with fluent AI prose, they lose the ability to evaluate it when it matters.

### 5. Flag Unsupported Claims

AI text asserts things confidently without evidence. Every flag should say **what to check** — a flag the reader can't act on is just doubt. Making verification cheap is the intervention with the best evidence behind it (Vasconcelos et al., 2023).

**Draft mode:**
> The migration improved reliability. `[How measured? Compared to what baseline?]`

**Share mode:**
> The migration improved reliability, though the team hasn't published before/after metrics.

Look for: causal claims without evidence, quantitative claims without sources, evaluative claims ("improved," "better," "successful") without criteria. Precision without stated uncertainty ("37% improvement" — what's the confidence interval? what's the sample?). Universal quantifiers from limited evidence ("all users prefer," "teams always," "never fails").

**Hedge the inference, not the measurement.** "p99 dropped from 120ms to 45ms" is a measurement — leave it flat. "The pooler caused it" is an inference — that's where the hedge goes. Hedging data makes the whole argument look weaker without making it more honest (Durik et al., 2008).

---

### 6. Surface Hidden Uncertainty

AI text presents one interpretation as if it's the only one. It says "X causes Y" when the evidence is correlational. It treats complex situations as settled.

**Draft mode:**
> Users who received onboarding emails had 20% higher retention. `[Correlation — engaged users were more likely to both open emails and retain. Not necessarily causal.]`

**Share mode:**
> Users who received onboarding emails had 20% higher retention, though this may reflect engagement differences rather than email effectiveness.

Look for: "causes," "leads to," "results in," "drives" used with observational data. Any time one explanation is given for a phenomenon that has several plausible explanations. Temporal coincidence presented as causation ("after we deployed X, Y improved" — was it X, or something else that happened between?). Absence of alternatives ("the only explanation is" — says who?).

**Name the rival, don't just gesture at it.** "This may reflect other factors" does nothing. "Engaged users were more likely to both open emails and stay" gives the reader a specific alternative to weigh. Showing the case for and against a claim reduced overreliance on LLM fact-checks (Si et al., NAACL 2024).

**Point out internal contradictions by name.** If the text says "three critical auth vulnerabilities" and then "security posture improved substantially," say that these two claims conflict. Inconsistencies within an AI's explanation were one of the cues that reduced reliance on its wrong answers (Kim et al., CHI 2025).

**Prefer specific uncertainty to vague hedges.** "Measured on one Monday" or "±15%" beats "may." Numeric ranges cost little trust; vague verbal hedges cost more (van der Bles et al., 2020). Attribute the gap when you can: "we haven't load-tested past current traffic" beats "it may not scale." First-person uncertainty lowered reliance on wrong answers where impersonal phrasing didn't (Kim et al., FAccT 2024).

---

### 7. Leave Gaps for Human Judgment

AI text draws conclusions the reader should draw themselves. This may be the deepest form of cognitive surrender — outsourcing the judgment, not just the analysis. Or it may just be convenience. Either way, strip it.

**Draft mode:**
> `[Given these trade-offs, which approach fits your constraints?]`

**Share mode:**
> The trade-offs suggest different answers depending on how you weight reliability against development speed.

Look for: recommendations, "the best approach is," "teams should," "the clear winner." Replace with the evidence and let the reader decide. Premature consensus ("everyone agrees," "it's well-established that" — without citation). Risk assessments that present one side ("the risk is minimal" — minimal compared to what?).

---

### 8. Mark Provenance

AI text blends established facts, inferences, and speculation into a single confident voice. The reader can't tell which parts to trust.

In **draft mode**, use bracket labels:
> Python 3.12 added `@override`. `[fact]` Early benchmarks show 5-10% performance gains. `[benchmarks exist but sample is small]` This could make Python competitive with Go for CLI tools. `[speculation]`

In **share mode**, let the voice shift instead of annotating. Facts get flat, declarative delivery. Inferences get a specific, professional hedge. Speculation is labeled as speculation. Keep it professional — colloquial hedges ("who knows") make readers think less of the argument and the writer (Durik et al., 2008; Oppenheimer, 2006).
> Python 3.12 added `@override`. Early benchmarks, on a small sample, show 5-10% performance gains. Whether that makes Python competitive with Go for CLI tools is untested; the workloads differ.

---

## WHAT THIS SKILL IS NOT

**Disfluent is not humanizer.** Humanizer makes AI text pass for human writing. Disfluent makes AI text demand human engagement. They work on different problems — one is about detection, the other about cognition. Text can be both humanized and disfluent, or neither.

**Disfluent does not make text harder to read.** The surface pass makes it shorter and plainer. If the result reads worse, either the original was hiding something behind fluency — or you over-applied friction to text that was fine. Over-flagging has a real cost: reliance interventions tend to cut overreliance without improving *appropriate* reliance — people reject correct answers along with wrong ones (Bo et al., CHI 2025).

**Uniformity would defeat the purpose.** Established facts, direct measurements, correctly cited statistics, and properly attributed quotes get zero friction. Unsupported claims get heavy friction. The reader learns where to be skeptical by noticing where friction is *absent*. If every sentence has a bracket, none of them mean anything.

---

## WHERE THIS FAILS

Grice's cooperative principle means readers interpret whatever style you give them. They'll find coherence in roughness, read intention into hedges, interpret unevenness as a signal of thoroughness. There is no neutral voice — just different signals. This skill doesn't escape that. It trades one set of signals for another.

The practical consequence: if you apply this skill formulaically — same hedges, same bracket patterns, same rhythm of rough-then-smooth — the disfluency becomes its own fluency. The roughness starts to mean "this writer is careful," and the reader relaxes again. Vary the technique. Don't let it become a house style.

---

## Output Format

Provide:
1. The transformed text
2. A brief summary: what was stripped (surface), what was flagged (epistemic)

---

## Full Example

**Before (fluent AI output):**
> The quarterly security audit revealed several important findings. Furthermore, the team identified three critical vulnerabilities in the authentication system. Additionally, the audit highlighted that the API rate limiting configuration was insufficient for current traffic patterns. Moreover, logging coverage has improved significantly since last quarter. In conclusion, while challenges remain, the security posture has improved substantially, demonstrating the team's commitment to maintaining robust defenses. The team should continue to prioritize security improvements in the coming quarter.

**After (draft mode):**
> The quarterly security audit found three critical vulnerabilities in the authentication system. The API rate limiting configuration doesn't handle current traffic. [What are the three vulns? "Critical" by whose classification?] Logging coverage increased since last quarter. [By how much? Which services?] [The "improved security posture" conclusion doesn't follow — you just said there are three critical auth vulns. Let the reader reconcile these.]

**After (share mode):**
> The quarterly security audit found three critical vulnerabilities in the authentication system and determined that API rate limiting doesn't handle current traffic. Logging coverage increased since last quarter, though the audit doesn't specify by how much. The overall security posture is mixed: logging is better, but the auth vulnerabilities are unresolved.

**Changes:**
- Surface: stripped "Furthermore/Additionally/Moreover/In conclusion," broke the parallel structure, removed "demonstrating the team's commitment" and "prioritize improvements" (false completeness)
- Epistemic: flagged unspecified vulnerabilities, flagged unquantified logging claim, challenged the conclusion that contradicts the evidence

---

## Calibration: When to Leave Text Alone

Not every sentence needs friction. Here's a paragraph where three sentences are fine and two aren't.

**Before:**
> We migrated the payments service from Postgres 14 to Postgres 16 over the weekend. The migration reduced query latency because the new connection pooler handles load more efficiently. Monday's p99 latency was 45ms, down from 120ms the prior Monday. Disk utilization on the primary dropped from 78% to 61%. The migration has clearly been a success and the team should plan to upgrade the remaining services on the same timeline.

**After (draft mode):**
> We migrated the payments service from Postgres 14 to Postgres 16 over the weekend. The migration reduced query latency `[causal claim — was it the pooler, the version upgrade, the weekend's lower traffic, or all three?]` Monday's p99 latency was 45ms, down from 120ms the prior Monday. Disk utilization on the primary dropped from 78% to 61%. `[Let the reader judge success and decide the rollout plan based on these numbers.]`

Sentences 1, 3, and 4 are direct observations with verifiable claims — no friction needed. Sentence 2 makes a causal claim from observational data. Sentence 5 draws a conclusion the reader should draw themselves.

---

## References

- Shaw, S. D., & Nave, G. (2026). Thinking—Fast, Slow, and Artificial: How AI is Reshaping Human Reasoning and the Rise of Cognitive Surrender. SSRN working paper 6097646. https://papers.ssrn.com/abstract=6097646 — Not peer-reviewed. Three preregistered CRT studies, N = 1,372. Confidence rose 11.7 points with AI access regardless of AI accuracy. Feedback plus incentives raised override of faulty AI from 20% to 42%; surrender persisted. Need for Cognition was a weak moderator (OR 0.83); trust in AI a strong one (OR 2.81). Disfluency is proposed in the theory section, not tested.
- Meyer, A., Frederick, S., et al. (2015). Disfluent fonts don't help people solve math problems. *JEP: General* 144(2), e16–e30. — The original disfluency effect, pooled with 16 replications: no effect on solution rates.
- Vasconcelos, H., et al. (2023). Explanations can reduce overreliance on AI systems during decision-making. *Proc. ACM HCI* 7(CSCW1). https://doi.org/10.1145/3579605 — Overreliance drops when verification gets cheaper.
- Shu, S. B., & Carlson, K. A. (2014). When three charms but four alarms. *Journal of Marketing* 78(1), 127–139. https://doi.org/10.1509/jm.11.0504 — With a known persuasion motive, three claims persuade most; a fourth triggers skepticism.
- van der Bles, A. M., et al. (2020). The effects of communicating uncertainty on public trust in facts and numbers. *PNAS* 117(14), 7672–7683. — Numeric uncertainty costs little trust; vague verbal uncertainty costs more.
- Durik, A. M., et al. (2008). The effects of hedges in persuasive arguments. *Journal of Language and Social Psychology* 27(3), 217–234. — Hedging data, or hedging colloquially, hurts the argument; professional hedges on interpretations don't.
- Si, C., et al. (2024). Large Language Models Help Humans Verify Truthfulness—Except When They Are Convincingly Wrong. *NAACL 2024*. https://doi.org/10.18653/v1/2024.naacl-long.81
- Kim, S. S. Y., et al. (2024). "I'm Not Sure, But…": Examining the Impact of LLMs' Uncertainty Expression on User Reliance and Trust. *FAccT '24*.
- Kim, S. S. Y., et al. (2025). Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies. *CHI '25*. https://doi.org/10.1145/3706598.3714020
- Bo, J. Y., Wan, S., & Anderson, A. (2025). To Rely or Not to Rely? Evaluating Interventions for Appropriate Reliance on Large Language Models. *CHI '25*. https://doi.org/10.1145/3706598.3714097
- Oppenheimer, D. M. (2006). Consequences of erudite vernacular utilized irrespective of necessity. *Applied Cognitive Psychology* 20(2), 139–156. https://doi.org/10.1002/acp.1178 — Needless difficulty lowers readers' opinion of the writer.
