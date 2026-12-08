# Literature review: text-utils skills (disfluent, zinsser, riff, fetch-markdown)

Date: 2026-12-07. Scope: evidence relevant to `text-utils/skills/{disfluent,zinsser,riff,fetch-markdown}` and `docs/internal/open-questions.md`. I read the Shaw & Nave paper in full (SSRN v20260111) and the Meincke/Mollick/Terwiesch paper in full; the rest is from abstracts, publisher pages, and my knowledge of the literature. I mark the claims I could not check against full text.

Legend: **CONTRADICTS** means the finding conflicts with a current claim in a skill or doc. **SUPPORTS** means it backs one. **REFINES** means the direction holds but the mechanism or wording needs to change.

---

## Top 10 recommended changes (ranked by impact)

1. **disfluent: fix the Shaw & Nave citation and its summary. The References paragraph and open-questions.md both misstate it. CONTRADICTS.**
   - The paper never manipulated fluency or disfluency. The faulty AI answers were "confidently presented" in every condition.
   - The quoted sentence comes from the theory section and is a conjecture, not a finding. The skill's ellipsis also drops the qualifier "under certain conditions (e.g., when outputs violate expectations or introduce disfluency)." The paper's own list of *untested* future moderators includes "presentation format and fluency."
   - "Confidence inflates even when they know the AI is wrong" is false. Participants did not know which answers were wrong. Confidence rose about 12 points and did not differ between AI-accurate and AI-faulty trials. That means people *could not tell*, which is a different claim.
   - The "item-level feedback" arm gave correct/incorrect outcome feedback *bundled with* cash incentives. It did not test specific versus generic annotations.
   - Rewrite the reference, the open-questions summary, and the inferences built on it (see §1).

2. **disfluent: change the premise from "disfluency triggers deliberation" to "make verification cheap and make uncertainty discriminating." CONTRADICTS.**
   - The perceptual-disfluency effect (Alter et al. 2007) failed to replicate. Meyer et al. (2015) pooled 17 studies with about 7,000 participants and found no benefit. A meta-analysis of learning outcomes found d ≈ 0.
   - What disfluency reliably does is *lower confidence and slow reading* without improving accuracy.
   - The interventions that do reduce AI overreliance work for other reasons. They lower the cost of checking (Vasconcelos 2023), add sources (Kim 2025), show both sides (Si 2024), or flag low confidence in a way that tracks actual errors (Spatharioti 2025, Steyvers 2025).
   - The skill's techniques mostly fit this second account already, so the framing in the intro should change, not the techniques.

3. **disfluent: rename what the surface pass actually does.**
   - Shorter sentences, less subordination and no filler connectives *increase* processing fluency (Oppenheimer 2006; plain-language research).
   - The mechanism is removing *rhetorical/pragmatic* authority cues, such as triplets, summary closers and false connectives. It is not making reading harder.
   - Shu & Carlson (2014) give direct evidence for one cue: three claims are most persuasive, and a fourth triggers skepticism. Cite it under "Break Parallel Structure."
   - Drop the claim "If they're right, surface-level edits do real work." Shaw & Nave says nothing about surface edits.

4. **disfluent: replace the NFC-based guidance in open-questions.md ("share mode should err toward more friction for low-NFC readers"). CONTRADICTS.**
   - In Shaw & Nave, NFC is a weak moderator (pooled OR 0.83, p = .032). Trust in AI is much stronger (OR 2.81).
   - Buçinca et al. (2021) found that cognitive forcing functions helped *high*-NFC people most. They also got the worst subjective ratings.
   - More friction for low-NFC readers is more likely to be skipped or resented. Specific, cheap-to-check flags are the better bet for every audience.

5. **disfluent: delete the "over-flagging is less harmful than under-flagging" inference. CONTRADICTS.**
   - Bo et al. (CHI 2025) found that reliance interventions (a disclaimer, uncertainty highlighting, implicit answers) reduce overreliance but generally *fail to improve appropriate reliance*. People also drop correct answers. Uncertainty highlighting had the weakest effect and hurt user perceptions.
   - Steyvers et al. (2025) and Spatharioti et al. (2025) show uncertainty cues help when they *discriminate*: low-confidence language lands where errors are.
   - The skill's "Uniformity would defeat the purpose" section is right. The open-questions doc's hedge that undercuts it should be removed.

6. **riff: replace "generate N inspired by the picks" with explicit crossover plus a per-round strategy change. CONTRADICTS the recombination premise as written.**
   - In Meincke, Mollick & Terwiesch (2024), seeding GPT-4 with prior top ideas *reduced* diversity: cosine similarity 0.403 versus 0.377 for the base prompt (lower is more diverse). "Pick the best then refine" hybrid brainstorming was also worse than base (0.393).
   - The best result came from a single CoT prompt (0.255, close to the human-group level of 0.243): list 100 short ideas, then revise them to be "bolder and more different, no two the same," then describe them. Separate pools generated with *different* prompting strategies overlapped little.
   - Change to "each [c] option must name two parents from different rounds and take one element from each." That makes the open question mechanically checkable. Also give each generation round a different frame or constraint instead of "generate N more."

7. **riff: add a stopping rule based on exhaustion and duplicates (Bound generative steps).**
   - LLM idea pools saturate. Meincke found GPT-4's diversity advantage vanished after about 750 ideas. Si et al. (2024/25) found only about 5% of 4,000 seed ideas were non-duplicates.
   - Batch sizes in the medium and large games (up to roughly 100 items) are small enough that the cost of exhaustion is *in-context anchoring*, not the absolute ceiling.
   - Add a red flag: "if more than a third of a round are near-duplicates of earlier items, switch strategy or stop."
   - The "vary batch sizes" principle has no evidence behind it. Keep it as harmless folklore or drop it.

8. **zinsser: stop cutting epistemic qualifiers mechanically. Split the qualifier list into intensifiers (cut) and approximators/hedges (keep or flag). CONTRADICTS disfluent and the evidence.**
   - "somewhat", "largely", "to some extent", "fairly", "in a sense" are calibration markers.
   - Calibrated uncertainty language improves reader calibration (Steyvers 2025; Kim 2024). Hedges on interpretations do less damage than hedges on data (Durik et al. 2008).
   - The current skill says to run zinsser *before* disfluent. That means zinsser strips the very hedges disfluent would want to keep, and disfluent then re-adds hedges.
   - Keep cutting `very/really/quite/a bit/sort of/kind of` as intensifiers and filler. Move `somewhat/fairly/largely/to some extent/rather` to "cut only when the writer's evidence supports the unhedged claim; otherwise leave it."

9. **disfluent + zinsser: refresh the kill lists from corpus evidence on LLM-overused vocabulary, and retarget the voice pass.**
   - Kobak et al. (2025, Science Advances) estimate at least 13.5% of 2024 PubMed abstracts were LLM-processed. The excess words were mostly style words ("delves", "underscores", "showcasing", "pivotal", "crucial", "intricate", "notably", "potential").
   - Liang et al. (2024) found "commendable/meticulous/intricate" in peer reviews.
   - Reinhart et al. (2025, PNAS) found instruction-tuned LLMs use present-participial clauses at 2–5× the human rate and nominalizations at 1.5–2×. GPT-4o uses agentless passives at about *half* the human rate.
   - So zinsser's nominalization rules target a real LLM tic, and its passive-to-active rule will rarely fire on LLM text. Add a rule for "dangling -ing clause" ("..., highlighting the need for X", "..., underscoring Y").

10. **disfluent: adopt the forms of uncertainty with the best evidence.**
    - Add a "show the other side" move to Pass 2 §6: one concrete competing explanation, not just "may reflect." Contrastive explanations cut overreliance in Si et al. (2024).
    - Prefer numeric or specific uncertainty over vague verbal hedges ("n=12", "one benchmark", "range 30–50%"). Van der Bles et al. (2020) found numeric ranges barely reduce trust in the source, while vague verbal uncertainty reduces it more.
    - Prefer source/provenance pointers over explanations. Sources reduced reliance on wrong answers, while explanations raised reliance on both right and wrong ones (Kim et al. 2025).
    - Share mode's "who knows" voice may cost the writer credibility (Oppenheimer 2006; the "powerless language" literature). Swap it for a specific statement of what is unknown.

---

## 1. disfluent

### 1.1 Verifying the core citation (Shaw & Nave)

**Shaw, S. D., & Nave, G. (2026). "Thinking—Fast, Slow, and Artificial: How AI is Reshaping Human Reasoning and the Rise of Cognitive Surrender." SSRN working paper 6097646 (version v20260111), Wharton.**
URL: https://papers.ssrn.com/abstract=6097646 (full text read from a mirrored PDF)

What it is: three preregistered experiments (N = 1,372; 9,593 trials) on 7 adapted CRT items. On each trial an embedded chatbot randomly gave either the correct answer or the "confidently presented intuitive error," each with a short rationale. Study 1 (N = 359, lab) compared Brain-Only with AI-Assisted. Study 2 (N = 485) added time pressure. Study 3 (N = 450, Prolific) added Incentives + Feedback. Not peer-reviewed as of this version.

| Claim in skill / open-questions.md | What the paper actually says | Verdict |
|---|---|---|
| Quote: "When System 3's outputs are fast, fluent, and seemingly authoritative, users may bypass effortful reasoning... Conversely, [...] when outputs introduce disfluency, System 3 can trigger greater deliberation[...]" | The text exists in the introduction's theory exposition. The full sentence: "Conversely, under certain conditions (e.g., when outputs violate expectations or introduce disfluency), System 3 can trigger greater deliberation, creating hybrid routes such as verify-then-adopt or override-then-rationalize." It is a **theoretical proposition**. Fluency was never manipulated: all AI answers, right and wrong, were delivered with the same confident framing. The paper lists "presentation format and fluency" among moderators that *"likely"* matter, i.e. untested. | **REFINES.** The quote is real but presented as more than it is. The ellipsis removes the "under certain conditions" hedge. The skill should say "Shaw & Nave *propose*..." and note that fluency was not tested. |
| "Cognitive surrender = uncritical adoption" | Defined as "adopting AI outputs with minimal scrutiny, overriding intuition (System 1) and deliberation (System 2)". Behavioral signature: accuracy +25 pp when the AI was right and −15 pp when it was wrong versus baseline (Study 1: 45.8% baseline, 71.0% with accurate AI, 31.5% with faulty AI; Cohen's h = 0.81). Participants consulted the AI on about 53% of trials and followed faulty advice on 79.8% of consulted trials. | **SUPPORTS** the framing. |
| "participants track AI accuracy but confidence inflates even when they know the AI is wrong" | Partly right on tracking: override rates were higher on faulty trials (20.2% vs 7.3%). Wrong on confidence. Confidence rose 11.7 pp with AI access (77.0% vs 65.3%; g = 0.54) and did **not** decline with the number of faulty trials. In Study 3, per-item confidence did **not differ** between AI-accurate and AI-faulty trials (β = 0.01, p = .68). Participants never "knew the AI was wrong". The finding is that they *couldn't tell*. Study 3 adds that per-item confidence kept some diagnostic value (+10 points ≈ 22% higher odds of being correct). | **CONTRADICTS** the wording. Replace with: "AI access raised confidence by ~12 points, and confidence was insensitive to whether the AI was right." |
| "item-level feedback shifts behavior from surrender to strategic offloading" | Study 3's manipulation was **Incentives + Feedback combined**: $0.20 plus a lottery entry per correct answer, plus correct/incorrect feedback *after* each answer. It doubled override of faulty AI (42.3% vs 20.0%) and raised accuracy across the board. The authors' summary: "cognitive surrender persists". The gap between faulty and accurate trials stayed at about 44 pp, against about 50 pp in control. Incentives and feedback cannot be separated. | **REFINES / CONTRADICTS** the open-questions inference. Nothing here tests specific versus generic flags or annotations of any kind. The bracket design may still be right, but it needs other evidence (§1.3). |
| "low Need for Cognition predicts vulnerability" | True but weak. In Study 1, NFC predicted accuracy on faulty trials (OR 1.86) but did *not* moderate adoption (p = .41). In the pooled synthesis, NFC narrowed the accurate-versus-faulty gap only slightly (OR 0.83, p = .032). **Trust in AI** was the dominant moderator (OR 2.81, z = 11.7), and fluid IQ was also protective. | **REFINES.** If the skill mentions a moderator, it should be trust in AI. The open-questions rule "share mode should err toward more friction [for low-NFC readers]" has no support (see Buçinca below). |
| "preregistered with three CRT-based studies" | Correct. Materials are on OSF. | OK |

**Implication for disfluent:**
- Rewrite the References paragraph using the table above.
- Rewrite the intro: "Shaw & Nave (2026) document cognitive surrender (people follow a confidently wrong AI ~80% of the time and feel *more* confident doing so) and *hypothesize* that disfluent output might trigger deliberation. They didn't test that. The techniques below rest more on research about what reduces AI overreliance: cheap verification, sources, contrastive evidence, calibrated uncertainty."
- In open-questions.md, rewrite findings 1–3 and the "However" under failure mode 1.

### 1.2 Does disfluency trigger deliberation? The replication record

**Alter, A. L., Oppenheimer, D. M., Epley, N., & Eyre, R. N. (2007). Overcoming intuition: Metacognitive difficulty activates analytic reasoning. *JEP: General* 136(4), 569–576.** https://doi.org/10.1037/0096-3445.136.4.569
The original: hard-to-read fonts raised CRT scores (Study 1: N = 40, 90% vs 35% of participants with zero errors). The sample was tiny. It is the paper the skill's whole premise rests on, via Shaw & Nave's citation of the idea.

**Meyer, A., Frederick, S., Burnham, T. C., Guevara Pinto, J. D., Boyer, T. W., Ball, L. J., Pennycook, G., Ackerman, R., Thompson, V. A., & Schuldt, J. P. (2015). Disfluent fonts don't help people solve math problems. *JEP: General* 144(2), e16–e30.** https://doi.org/10.1037/xge0000049
- Pooled the original with 16 replications (N ≈ 7,367 in the paper's abstract; I did not re-verify the exact figure). Found **no effect** of disfluent font on CRT accuracy, with no moderation by ability, format or setting.
- Disfluent fonts modestly increased response time.
- **CONTRADICTS** the strong form of the skill's premise.

**Thompson, V. A., Prowse Turner, J. A., Pennycook, G., Ball, L. J., Brack, H., Ophir, Y., & Ackerman, R. (2013). The role of answer fluency and perceptual fluency as metacognitive cues for initiating analytic thinking. *Cognition* 128(2), 237–251.** https://doi.org/10.1016/j.cognition.2012.09.012
- Perceptual disfluency did not increase analytic thinking.
- What predicted rethinking was *answer fluency*: how quickly and easily the initial answer came to mind, which drives the "feeling of rightness."
- **REFINES.** The relevant lever is the reader's feeling that the *conclusion* is obviously right, not the surface texture. That favors disfluent's epistemic pass (surfacing alternatives, removing pre-drawn conclusions) over its surface pass.

**Xie, H., Zhou, Z., & Liu, Q. (2018). Null effects of perceptual disfluency on learning outcomes in a text-based educational context: A meta-analysis. *Educational Psychology Review* 30, 745–771.** https://doi.org/10.1007/s10648-018-9442-x
- 25 articles, N = 3,135. Recall d = −0.01, transfer d = 0.03.
- Disfluency *lowered judgments of learning* (d = −0.43) and *increased study time* (d = 0.52).
- A re-analysis (Weissgerber, Brunmair & Rummer 2021, *EPR*) found coding errors but judged the transfer null "rather robust."
- **Key nuance for the skill:** disfluency reliably lowers *confidence* and costs *time* while doing nothing for accuracy. Applied uniformly, it would cut reader confidence in true and false claims alike. That is exactly the "uncertainty theater" failure mode.

**Reber, R., & Schwarz, N. (1999). Effects of perceptual fluency on judgments of truth. *Consciousness and Cognition* 8(3), 338–342.** https://doi.org/10.1006/ccog.1999.0386
And **Dechêne, A., Stahl, C., Hansen, J., & Wänke, M. (2010). The truth about the truth: A meta-analytic review of the truth effect. *Personality and Social Psychology Review* 14(2), 238–257.** https://doi.org/10.1177/1088868309352251
- Easier-to-read statements are judged true more often; the illusory-truth effect from repetition is robust (meta-analytic d ≈ 0.4–0.5).
- **Fazio, Brashier, Payne & Marsh (2015, *JEP:G* 144(5))** show prior knowledge does not fully protect against it.
- **SUPPORTS** "fluent text feels true." Note that the robust effect is *repetition*-driven fluency. Perceptual effects are small.

**Oppenheimer, D. M. (2006). Consequences of erudite vernacular utilized irrespective of necessity: Problems with using long words needlessly. *Applied Cognitive Psychology* 20(2), 139–156.** https://doi.org/10.1002/acp.1178
- Needlessly complex vocabulary *and* hard-to-read fonts both lowered readers' ratings of the author's intelligence.
- **Implication for disfluent:** disfluency's first-order effect is on *the writer's credibility*, not the reader's deliberation. Share mode's rough voice ("who knows. Different problem, different constraints.") risks making the user look less competent. That cost lands on the user, not the AI. Change the share-mode example to a specific statement of the unknown ("Nobody has benchmarked it against Go for CLI startup time").

**Shu, S. B., & Carlson, K. A. (2014). When three charms but four alarms: Identifying the optimal number of claims in persuasion settings. *Journal of Marketing* 78(1), 127–139.** https://doi.org/10.1509/jm.12.0504
- Persuasiveness peaks at three positive claims. A fourth triggers skepticism.
- **SUPPORTS** §3 "Break Parallel Structure" with a real mechanism: the triplet is a learned persuasion cue. Cite it there in place of the vague "signal complete and considered."

**Bottom line for §1.2:** "Disfluency triggers deliberation" is **not supported** as a general psychological effect. The surface-level version failed a large multi-site replication, and its learning-outcome version is null. Say so in the skill: "the perceptual-disfluency effect did not replicate. This skill's techniques are justified by different evidence (below)." Arguably the skill should keep the name and drop "deliberate disfluency to reactivate deliberation" as the mechanism.

### 1.3 What actually reduces AI overreliance (and how it maps to disfluent's moves)

**Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making. *PACM HCI* 5(CSCW1), Article 188.** https://arxiv.org/abs/2102.09692
- Cognitive forcing designs reduced overreliance versus simple explainable-AI designs: asking for the user's decision before showing AI output, on-demand AI, and a wait period.
- Two costs. (a) Users rated them least favorably, a trust/performance trade-off. (b) They helped **high-NFC** participants most, an "intervention-generated inequality."
- **CONTRADICTS** open-questions' "low-NFC → more friction." **Implication:** friction aimed at low-NFC readers is the friction most likely to be ignored. Keep flags few and specific.
- The strongest analogue to forcing functions in a *document* is draft mode's question-form brackets ("[which approach fits your constraints?]"). They make the reader answer before reading the writer's answer. Keep draft mode; don't escalate share mode.

**Bansal, G., Wu, T., Zhou, J., Fok, R., Nushi, B., Kamar, E., Ribeiro, M. T., & Weld, D. (2021). Does the whole exceed its parts? The effect of AI explanations on complementary team performance. *CHI '21*.** https://doi.org/10.1145/3411764.3445717
- Explanations raised acceptance of AI recommendations whether or not the AI was right. They did not produce complementary performance.
- **Implication:** fluent rationale is itself an authority cue. In disfluent, explanations of *why the claim is true* should be thinned. Explanations of *how to check it* should be kept (next entry).

**Vasconcelos, H., Jörke, M., Grunde-McLaughlin, M., Gerstenberg, T., Bernstein, M. S., & Krishna, R. (2023). Explanations can reduce overreliance on AI systems during decision-making. *PACM HCI* 7(CSCW1), Article 129.** https://arxiv.org/abs/2212.06823
- Five studies (N = 731). Overreliance fell when explanations *reduced the cost of verification* and when accuracy paid more.
- **Implication (key reframe):** a good flag is a cheap verification path, not a doubt. Add to Pass 2 §5: "Every flag should tell the reader what to check and where (the metric, the baseline, the source), not just that something is doubtful." This is mechanical and checkable, per CLAUDE.md.

**Kim, S. S. Y., Vaughan, J. W., Liao, Q. V., Lombrozo, T., & Russakovsky, O. (2025). Fostering appropriate reliance on large language models: The role of explanations, sources, and inconsistencies. *CHI '25*.** https://arxiv.org/abs/2502.08554
- Preregistered, N = 308. LLM explanations raised reliance on both correct and incorrect answers.
- **Sources** reduced reliance on incorrect answers. **Inconsistencies** inside explanations also reduced it.
- **SUPPORTS** §8 Mark Provenance and the full example's move "[the conclusion contradicts the evidence — let the reader reconcile]." Make "point out internal contradictions" an explicit Pass 2 trigger. It is the single most effective flag type in this study, and the skill's own full example already demonstrates it.

**Si, C., Goyal, N., Wu, S. T., Zhao, C., Feng, S., Daumé III, H., & Boyd-Graber, J. (2024). Large language models help humans verify truthfulness—except when they are convincingly wrong. *NAACL 2024*, 1459–1474.** https://aclanthology.org/2024.naacl-long.81
- 80 crowdworkers fact-checking. Users over-relied on wrong LLM explanations.
- **Contrastive** explanations (arguments for *and* against) reduced overreliance but did not beat reading the sources.
- **Implication:** in §6 Surface Hidden Uncertainty, require naming a *specific* competing explanation (the skill's correlation example does this well). Ban generic "may reflect other factors."

**Kim, S. S. Y., Liao, Q. V., Vorvoreanu, M., Ballard, S., & Vaughan, J. W. (2024). "I'm not sure, but...": Examining the impact of large language models' uncertainty expression on user reliance and trust. *FAccT '24*.** https://arxiv.org/abs/2405.00623
- Preregistered, N = 404, medical Q&A. First-person uncertainty ("I'm not sure, but...") lowered agreement with the system and raised participant accuracy, by reducing (not eliminating) reliance on wrong answers.
- General-perspective phrasing ("It's not clear, but...") had weaker, non-significant effects.
- **Implication:** in share mode, attributed uncertainty ("we haven't load-tested", "I couldn't find a baseline") likely beats impersonal hedges ("it's unclear whether"). The skill's own share-mode examples mostly use attributed form ("though the team hasn't published before/after metrics"), which is good. Make this an explicit rule.

**Steyvers, M., Tejeda, H., Kumar, A., Belem, C., Karny, S., Hu, X., Mayer, L. W., & Smyth, P. (2025). What large language models know and what people think they know. *Nature Machine Intelligence* 7, 221–231.** https://arxiv.org/abs/2401.13835
- People overestimate LLM accuracy from default explanations (a "calibration gap"). **Longer explanations raised user confidence without raising accuracy.**
- Wording explanations to match the model's internal confidence narrowed both the calibration and discrimination gaps.
- **SUPPORTS** cutting padding and summary closers (length itself inflates confidence). Also **SUPPORTS** non-uniform, calibrated uncertainty. It is the best direct evidence for "Uniformity would defeat the purpose."

**Spatharioti, S. E., Rothschild, D., Goldstein, D. G., & Hofman, J. M. (2025). Effects of LLM-based search on decision making: Speed, accuracy, and overreliance. *CHI '25*.** https://arxiv.org/abs/2307.03744
- Users of LLM search were faster but followed wrong answers. Color-coded confidence highlighting (like a spell-checker) helped users detect errors and improved accuracy without other costs.
- **SUPPORTS** inline bracket flags *when they are placed where errors are likely*. This is also the paper Shaw & Nave cite for "inflated confidence even when wrong."

**Bo, J. Y., Wan, S., & Anderson, A. (2025). To rely or not to rely? Evaluating interventions for appropriate reliance on large language models. *CHI '25*.** https://arxiv.org/abs/2412.15584
- Tested a reliance disclaimer, uncertainty highlighting and implicit answers. All reduced overreliance in some settings but generally **did not improve appropriate reliance**: people also discounted correct answers.
- Only the disclaimer helped, on LSAT items only. Uncertainty highlighting had the least effect and worsened perceptions.
- **CONTRADICTS** "over-flagging is less harmful than under-flagging." Read with Spatharioti, the lesson is that flags help only when they discriminate. Over-flagging buys lower reliance on everything, not better reliance.

**Zhou, K., Hwang, J. D., Ren, X., & Sap, M. (2024). Relying on the unreliable: The impact of language models' reluctance to express uncertainty. *ACL 2024*, 3623–3643.** https://aclanthology.org/2024.acl-long.198
- Deployed LLMs rarely hedge, even when wrong. About 47% of their high-confidence answers were wrong.
- Users relied heavily on LLM answers whether or not they were marked with certainty.
- Preference-data annotators are biased *against* uncertain text, which RLHF then amplifies.
- **SUPPORTS** disfluent's core diagnosis ("AI text asserts things confidently without evidence"). It explains *why* the skill is needed: the model's default style is systematically overconfident. Cite it in §5 to replace "That much seems clear from basic psychology."

**Lee, H.-P. (Hank), Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., & Wilson, N. (2025). The impact of generative AI on critical thinking: Self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers. *CHI '25*.** https://doi.org/10.1145/3706598.3713778
- 319 knowledge workers, 936 examples. Higher confidence in GenAI was associated with less self-reported critical thinking; higher self-confidence with more.
- Critical thinking shifts toward verification, integration and "task stewardship."
- Self-report and correlational.
- **Implication:** a reasonable "why this matters" citation that complements Shaw & Nave in a work context, which helps with the skill's ecological-validity caveat. It also supports draft mode as a self-review tool: the target is the author's own verification step.

**Jakesch, M., Bhat, A., Buschek, D., Zalmanson, L., & Naaman, M. (2023). Co-writing with opinionated language models affects users' views. *CHI '23*.** https://doi.org/10.1145/3544548.3581196
- N = 1,506. Writing with an LLM that leaned one way shifted both the opinions people wrote and their later survey attitudes, mostly without awareness.
- **Implication:** supports §7 Leave Gaps for Human Judgment. Pre-drawn conclusions and recommendations in AI text are the vector for belief change. This is better evidence for §7 than the "may be the deepest form of cognitive surrender" speculation.

### 1.4 Hedging and epistemic markers

**van der Bles, A. M., van der Linden, S., Freeman, A. L. J., & Spiegelhalter, D. J. (2020). The effects of communicating uncertainty on public trust in facts and numbers. *PNAS* 117(14), 7672–7683.** https://doi.org/10.1073/pnas.1913678117
- Five experiments including a BBC field test (N = 5,780). Numeric ranges raised perceived uncertainty with only a small drop in trust in the number and none in the source.
- Vague verbal statements ("there is some uncertainty") reduced trust more.
- **Implication:** in share mode, prefer *specific* uncertainty (range, n, which baseline is missing) over vague verbal hedges ("may", "possibly"). This also gives the "uncertainty theater" failure mode a mechanical guard: a hedge with no specific content is suspect.

**Gustafson, A., & Rice, R. E. (2020). A review of the effects of uncertainty in public science communication. *Public Understanding of Science* 29(6), 614–633.** https://doi.org/10.1177/0963662520942122
- Systematic review of 48 experiments. *Consensus* uncertainty (experts disagree) had negative effects and never positive ones. *Technical* uncertainty (error ranges) was neutral to positive.
- **Implication:** "experts disagree" framings cost credibility, so use them only when there is real disagreement. Error-bar style uncertainty is cheap.

**Durik, A. M., Britt, M. A., Reynolds, R., & Storey, J. (2008). The effects of hedges in persuasive arguments: A nuanced analysis of language. *Journal of Language and Social Psychology* 27(3), 217–234.** https://doi.org/10.1177/0261927X08317947
- Hedges on *data/evidence* statements hurt persuasiveness more than hedges on *interpretations*. Colloquial hedges were also costly. I read only the abstract, not the full text.
- **SUPPORTS** §8 share-mode guidance: facts flat, inferences hedged. Name this as the rule: "never hedge the measurement, hedge the inference."

**Over-hedging.** Classic "powerless language" work (Erickson, Lind, Johnson & O'Barr 1978, *J. Exp. Soc. Psych.* 14) and later studies find dense hedging lowers perceived competence. Results are mixed and context-dependent, and older studies are small. Combined with Bo et al. 2025, the expected cost of uniform hedging is lower trust in *everything*, not better discrimination. **SUPPORTS** the skill's anti-uniformity stance. A mechanical cap would help: "no more than one flag per claim, and zero on direct observations." That makes "Uniformity would defeat the purpose" checkable.

### 1.5 Concrete edits for disfluent (consolidated)

- **Intro:** reframe the mechanism (Top-10 #2). Fix the quote's framing (#1).
- **Pass 1 heading text:** replace "Shaw & Nave's argument is that fluent delivery triggers cognitive surrender regardless of content quality. If they're right, surface-level edits do real work." Suggested: "These are rhetorical authority cues: words and structures that signal an argument, completeness or consensus the content doesn't earn. Note that this pass makes text *easier* to read, not harder; the friction is pragmatic, not perceptual."
- **§1 Strip False Connectives:** keep the list (all additive or emphatic). Add a guard: "Don't cut connectives that state a real causal or contrastive relation (because, so, however, but). Explicit, accurate relation markers aid comprehension (Sanders & Noordman 2000, *Discourse Processes* 29(1))." Watch "Significantly": in data contexts it may mean statistical significance, so flag it rather than cut it.
- **§3:** cite Shu & Carlson 2014.
- **§5:** replace "basic psychology" hedging with Zhou et al. 2024 and Steyvers 2025. Add "each flag names what to check."
- **§6:** require one *specific* rival explanation (Si 2024).
- **New trigger:** internal contradiction (Kim 2025). The full example already does this; make it a named move.
- **§8 share mode:** "never hedge the measurement, hedge the inference" (Durik 2008). Prefer attributed and specific uncertainty (Kim 2024; van der Bles 2020). Replace "who knows."
- **References:** rewrite (Top-10 #1). Add 4–6 of the above.
- **open-questions.md:** rewrite "What the source paper actually found." Delete the NFC→share-mode rule and the "over-flagging less harmful" hedge. A known-answer test is still the right evaluation. Add "measure discrimination: flags on unsupported claims ÷ flags on supported claims."

---

## 2. zinsser

### 2.1 Evidence for the rules

**Plain-language redrafting improves comprehension, with limits.**
- **Kimble, J. (2012). *Writing for Dollars, Writing to Please: The Case for Plain Language in Business, Government, and Law.* Carolina Academic Press.** Compiles about 50 studies, mostly applied and non-randomized but consistent: plain versions are read faster, understood better and preferred, including by lawyers and judges.
- **Masson, M. E. J., & Waldron, M. A. (1994). Comprehension of legal contracts by non-experts: Effectiveness of plain language redrafting. *Applied Cognitive Psychology* 8(1), 67–85.** https://doi.org/10.1002/acp.2350080107 Removing archaic terms and simplifying syntax helped, but comprehension stayed poor when the *concepts* were unfamiliar.
- **Implication:** word-level cuts help, but the ceiling is set by content. This supports zinsser's claim to be a craft tool, not a clarity guarantee. Add a "can't do" line: "Tightening won't rescue text whose concepts are unexplained."

**Oppenheimer (2006)** (see §1.2) is the best evidence for the "Corporate/weak verbs → specific" list. Needless long words lower perceived author intelligence. **SUPPORTS** utilize→use, leverage→use. Cite it in the Source section; currently only Zinsser's book is cited.

**Nominalizations.**
- Evidence that denominalizing improves *comprehension* is thinner than style guides imply. **Spyridakis, J. H., & Isakson, C. S. (1998). Nominalizations vs. denominalizations: Do they influence what readers recall? *Journal of Technical Writing and Communication* 28(2), 163–188** reported mixed, modest effects. I have not re-verified the details.
- **Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., & Brown, D. W. (2025). Do LLMs write like humans? Variation in grammatical and rhetorical styles. *PNAS* 122(8), e2422455122.** https://doi.org/10.1073/pnas.2422455122 shows instruction-tuned LLMs use nominalizations at about 1.5–2× the human rate and present-participial clauses at 2–5×.
- **Implication:** the rule is folk wisdom on comprehension but *well targeted* on AI text. Keep it. Add the participial-clause pattern: "…, highlighting/underscoring/reflecting X" → split into a sentence with a subject, or cut.

**Passive voice: mostly folk wisdom, and a misdiagnosis risk.**
- **Pullum, G. K. (2014). Fear and loathing of the English passive. *Language & Communication* 37, 60–74.** https://doi.org/10.1016/j.langcom.2013.08.009 Style critics routinely misidentify passives. Passive is often the right choice for topic continuity and when the agent is unknown or irrelevant. See also **Pullum (2009), "50 Years of Stupid Grammar Advice," *Chronicle of Higher Education*** (critique of Strunk & White).
- **Ferreira, F. (2003). Misinterpretations of noncanonical sentences. *Cognitive Psychology* 47(2), 164–203.** https://doi.org/10.1016/S0010-0285(03)00005-7 Passives *are* misread more often than actives, especially when the agent and patient are reversible or the meaning is implausible. That is real but narrow support.
- Reinhart et al. (2025): GPT-4o uses agentless passives at about *half* the human rate.
- **Implication:**
  - Zinsser's "Passive → active" is already judgment-gated, which is good.
  - Add a guard: "Only rewrite true passives (be/get + past participle with a promotable object). 'Was tired', 'is located', 'seems unclear' are not passives."
  - Add a criterion: "Rewrite when the agent matters (responsibility, causality) or the sentence is reversible. Leave it when the agent is unknown or irrelevant, or the passive keeps the topic in subject position."
  - The "Mistakes were made" case is good: it is the *agency-hiding* passive, which is the defensible target. Pullum distinguishes this rhetorical problem from grammar.
  - Note for the skill: on LLM text this rule will rarely fire, and hidden agency there shows up more as nominalization ("a decision was reached" / "the implementation of X").

**Qualifiers: partly CONTRADICTED.** See Top-10 #8.
- Intensifiers (very, really, quite) are low-information. The "quite significant" example is right. "Significant" is a trap word in data contexts anyway.
- *Approximators and epistemic hedges* (somewhat, fairly, largely, to some extent, in a sense) carry calibration information. Steyvers 2025, Kim 2024 and van der Bles 2020 show calibrated uncertainty language changes reader calibration.
- The current "largely" exception (keep it if a caveat is stated) is a partial patch. The general fix is to treat hedges as claims about evidence strength. **Implication:** split the kill list. Change the composition note in "What This Skill Is Not": zinsser should *leave epistemic hedges for disfluent to judge*, not cut them first.

**Hollow connectives / LLM vocabulary.**
- **Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. *Science Advances* 11(27), eadt3813.** https://doi.org/10.1126/sciadv.adt3813 15M+ PubMed abstracts. At least 13.5% of 2024 abstracts were LLM-processed. Excess words were overwhelmingly *style* words (verbs and adjectives such as delves, underscores, showcasing, pivotal, crucial, intricate, notably, potential, comprehensive).
- **Liang, W., et al. (2024). Monitoring AI-modified content at scale: A case study on the impact of ChatGPT on AI conference peer reviews. *ICML 2024*.** https://arxiv.org/abs/2403.07183 6.5–16.9% of peer-review text at ML conferences was substantially LLM-modified. Marker adjectives: commendable, meticulous, intricate, innovative.
- **Implication:** add a "corporate/LLM vocabulary" sub-list to Pass 2 (and disfluent §1): `delve, underscore, showcase, pivotal, crucial, intricate, meticulous, commendable, comprehensive, robust, seamless, landscape, realm, tapestry, testament to, navigate (figurative)`. Replace each with the plain or specific word, or cut it. Caveat: these markers drift as models change (Kobak's later data show "delve" declining after publicity), so frame the list as examples, not a closed set.

**Sentence rhythm.** No good comprehension evidence either way. Uniform sentence length is a recognized LLM tell in detection work ("burstiness"), but that is about detection, not quality. The skill's flag-don't-rewrite is the right weight.

### 2.2 Folk wisdom versus evidence

| zinsser rule | Status |
|---|---|
| Cut intensifiers | Folk wisdom, harmless, consistent with Oppenheimer |
| Cut hedges/approximators | **Contradicted** when hedges carry calibration |
| Redundant pairs, prepositional bloat, adverb duplication | Folk wisdom; no evidence either way; low risk |
| Nominalizations → verbs | Weak comprehension evidence; **strong targeting evidence on LLM text** (Reinhart 2025) |
| Passive → active | Mixed (Ferreira 2003 for; Pullum against blanket rules); rarely fires on LLM text |
| Corporate verbs → plain | Supported (Oppenheimer 2006; plain-language studies) |
| Hollow connectives | Supported as LLM markers (Kobak 2025); keep causal/contrastive connectives |

---

## 3. riff

### 3.1 Does multi-round generation with recombination produce novelty? (open question)

**Meincke, L., Mollick, E., & Terwiesch, C. (2024). Prompting diverse ideas: Increasing AI idea variance. Wharton working paper / arXiv:2402.01727.** https://arxiv.org/abs/2402.01727 (full text read)
- 35 prompting strategies, GPT-4, 10×100 ideas each. Diversity measured by mean pairwise cosine similarity (lower is more diverse).
- Human groups: 0.243 (pooled from separate individuals). **CoT: 0.255.** Base prompt: 0.377.
- **"Previous Top Ideas" (seeding with good prior ideas): 0.403. Hybrid brainstorming (40 sessions × 30 ideas, groups of 4 pick and refine the best 10): 0.393.** Both are *worse* than the base prompt. Seeding with Girotra's successful ideas: 0.428.
- The CoT prompt's three steps:
  1. "generate a list of 100 ideas (short title only)"
  2. "go through the list and determine whether the ideas are different and bold, modify the ideas as needed to make them bolder and more different. No two ideas should be the same"
  3. describe each idea.
- Estimated unique-idea space: about 3,700 (base) versus 4,700 (CoT). The CoT advantage disappears after about 750 ideas in one session.
- Pools from *different* strategies overlap little, so the authors recommend hybrid prompting: generate smaller pools with different strategies and combine them.
- Caveats: one domain (consumer products), one model, cosine similarity on 40–80-word descriptions, and diversity ≠ quality.
- **Implication for riff (directly answers the open question):**
  - The current "generate N inspired by the picks" is the condition that *reduced* diversity in this study. The likely outcome is the one the open question fears: paraphrases of the picks.
  - Change the recombination step to an explicit **crossover**: "Each option must combine a distinct element from two different picks, ideally from different rounds. Annotate the parents (e.g., `bolt-mark ← [a3] × [b2]`)." That makes the open-question check mechanical.
  - Change "generate N more" rounds to **"generate N more using a different strategy"**: a different constraint, frame, morphology, metaphor domain or length. Examples: compound words, verbs-as-names, borrowed words, puns, one syllable, metaphor from cooking or sailing.
  - Add a CoT-style **"make bolder and more different" revision pass** right after the first generation. It is cheap and was the single best intervention.

**Meincke, L., Nave, G., & Terwiesch, C. (2025). ChatGPT decreases idea diversity in brainstorming. *Nature Human Behaviour* (June 2025).** https://mackinstitute.wharton.upenn.edu/2025/new-in-nature-chatgpt-decreases-idea-diversity-in-brainstorming/ (I read only press summaries, not the paper)
- Re-analysis of five experiments: ChatGPT-assisted idea pools were less diverse in 37 of 45 comparisons.
- Example: 94% of AI-assisted toy ideas shared overlapping concepts, and nine participants independently named their toy "Build-a-Breeze Castle."
- Suggested fixes: CoT, varied prompts, multiple models, human seeds.
- **Implication:** the naming case shows exactly riff's problem: LLMs converge on the same "good" name. Add a red flag: "If an option is the obvious portmanteau of the seed's two key words, assume other people (and other models) already thought of it."

**Si, C., Yang, D., & Hashimoto, T. (2025). Can LLMs generate novel research ideas? A large-scale human study with 100+ NLP researchers. *ICLR 2025*.** https://arxiv.org/abs/2409.04109
- LLM ideas were rated more novel than experts' (p < .05) but slightly weaker on feasibility.
- Out of 4,000 generated seed ideas per topic, only about 5% survived deduplication (cosine > 0.8). Duplicates plateau as you generate more.
- The authors also report LLM self-evaluation/ranking was not reliable enough to replace human judgment (I read only the summary of this point).
- **Implication:**
  - (a) A duplicate-based stopping rule (Top-10 #7).
  - (b) Selection steps are the weakest link, because the model will pick conventional options. Add an explicit selection criterion that *rewards distinctiveness*: "Pick at least one option that you'd rank lower on polish but higher on distinctiveness." Or show the user one "wildcard" slot in the final list.

**Zhang, J., et al. (2025). Verbalized sampling: How to mitigate mode collapse and unlock LLM diversity. arXiv:2510.01171 (ICML 2026).** https://arxiv.org/abs/2510.01171
- Mode collapse after alignment comes partly from *typicality bias* in preference data. Prompting the model to "generate k responses with their probabilities" (and sample from the low-probability tail) raised creative-writing diversity 1.6–2.1× over direct prompting, without losing quality.
- **Implication:** add a cheap generation variant: "For one round, list options with your estimated probability that a typical namer would suggest each, and keep only those under ~10%." This is mechanical and checkable.

**Jiang, L., et al. (2025). Artificial Hivemind: The open-ended homogeneity of language models (and beyond). *NeurIPS 2025 Datasets & Benchmarks* (oral).** https://arxiv.org/abs/2510.22954
- 26K open-ended queries (Infinity-Chat). Strong intra-model repetition and *even stronger inter-model* similarity.
- **Implication:** "ask a different model" is a weaker diversity fix than people assume. Strategy variation inside the prompt matters more.

**Kirk, R., Mediratta, I., Nalmpantis, C., Luketina, J., Hambro, E., Grefenstette, E., & Raileanu, R. (2024). Understanding the effects of RLHF on LLM generalisation and diversity. *ICLR 2024*.** https://arxiv.org/abs/2310.06452
- RLHF substantially reduces output diversity versus supervised fine-tuning.
- Together with **Padmakumar & He (2024)** (below), this is the mechanism behind "all options in a round sound the same." It is a default property, not an occasional rut. **Implication:** the "Red flags" section treats sameness as an exception. Make a strategy shift per round the default.

**Meyerson, E., Nelson, M. J., Bradley, H., Gaier, A., Moradi, A., Hoover, A. K., & Lehman, J. (2024). Language model crossover: Variation through few-shot prompting. *ACM Transactions on Evolutionary Learning and Optimization* 4(4).** https://arxiv.org/abs/2302.12170
- Concatenating "parent" solutions into a prompt makes LLMs produce offspring that recombine parent features. It worked across strings, sentences, code and image prompts.
- **SUPPORTS** recombination *as a mechanism*, but only when it is framed as combining parents. This contrasts with the "inspired by" framing that Meincke found homogenizing.

**Human-brainstorming evidence (moderate transfer to LLMs):**
- **Girotra, K., Terwiesch, C., & Ulrich, K. T. (2010). Idea generation and the quality of the best idea. *Management Science* 56(4), 591–605.** https://doi.org/10.1287/mnsc.1090.1144 Working individually first, then pooling as a group, produced more and better ideas than group-only brainstorming. Groups were poor at *selecting* the best ideas. **SUPPORTS** riff's diverge-before-converge rule and flags selection as the weak step.
- **Lucas, B. J., & Nordgren, L. F. (2020). The creative cliff illusion. *PNAS* 117(33), 19830–19836.** https://doi.org/10.1073/pnas.2005620117 People expect their creativity to decline over a session, but later ideas are as good or better. **SUPPORTS** "Never stop after the first convergence" for humans. For LLMs, Meincke's exhaustion curve says the opposite past a few hundred ideas. Riff's scale is well below that, so the principle holds.
- **Jansson, D. G., & Smith, S. M. (1991). Design fixation. *Design Studies* 12(1), 3–11.** https://doi.org/10.1016/0142-694X(91)90003-F Showing designers example solutions made them reproduce the examples' features. This is the human analogue of Meincke's "previous top ideas" result. **Implication:** it is the theoretical reason the "inspired by picks" step paraphrases. Present picks as parents to *combine*, not examples to *emulate*.

**Homogenization of writing with AI (riff's "samey outputs" goal; disfluent's kill lists):**
- **Padmakumar, V., & He, H. (2024). Does writing with language models reduce content diversity? *ICLR 2024*.** https://arxiv.org/abs/2309.05196 Essays co-written with InstructGPT were less diverse across users, both lexically and in content. Co-writing with base GPT-3 did not reduce diversity. Homogenization comes from instruction tuning.
- **Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances* 10(28), eadn5290.** https://doi.org/10.1126/sciadv.adn5290 N = 293 writers, 600 evaluators. For less creative writers, five AI ideas raised novelty 10.7% and usefulness 11.5%. Stories in AI conditions were more similar to each other (by 8.9–10.7% of the human-only similarity range).
- **Anderson, B. R., Shah, J. H., & Kreminski, M. (2024). Homogenization effects of large language models on human creative ideation. *ACM Creativity & Cognition '24*.** https://arxiv.org/abs/2402.01536 ChatGPT users' ideas were less semantically distinct *across* users, and users felt less responsible for their ideas.
- **Agarwal, D., Naaman, M., & Vashistha, A. (2025). AI suggestions homogenize writing toward Western styles and diminish cultural nuances. *CHI '25*.** https://arxiv.org/abs/2409.11360
- **Implication for riff:** the user gets a better list, but so does everyone else using the same model on the same seed. For names in particular, distinctiveness from *what others would generate* matters, which is the point of a name. That makes Verbalized-Sampling-style tail filtering and the "obvious portmanteau" red flag especially relevant.

**Naming-specific: fluency helps names.**
**Alter, A. L., & Oppenheimer, D. M. (2006). Predicting short-term stock fluctuations by using processing fluency. *PNAS* 103(24), 9369–9372.** https://doi.org/10.1073/pnas.0601071103 Stocks with pronounceable names and tickers outperformed in the first days after IPO. This finding has held up better than the disfluency-deliberation one.
**Implication for riff:** add pronounceability and spellability as an explicit selection criterion for names ("can someone hear it once and type it?"). It is mechanical and evidence-backed. The irony relative to disfluent is worth a one-line note: for names, fluency is the goal.

### 3.2 Concrete edits for riff

- **Principles:** rename "At least one recombination step" to "At least one *crossover* step: each option names two parents and takes an element from each." Add "Change strategy each generation round (constraint, frame, morphology, source domain)." Drop or soften "Vary batch sizes" (no evidence).
- **Small game step 1→2:** after [a], add a "make them bolder and more different, no two alike" revision before [b] (Meincke CoT).
- **Selection steps:** add criteria: distinctiveness (not the obvious compound of the seed's words), pronounceability/spellability (names), and one wildcard slot.
- **Red flags:** promote "all options sound the same" from an exception to the expected default (RLHF homogenization). Add a duplicate-rate stop: if more than a third of a round are near-duplicates of earlier options, switch strategy; if two consecutive rounds do so, stop and select.
- **Can't-do line (Voice convention):** "This makes the list more varied than one-shot prompting; it doesn't make it more varied than what other people get from the same model. Check the finalists for prior use."
- **open-questions.md:** add the Meincke result as prior evidence that "inspired by" tends toward paraphrase, and the parent-annotation check as the test.

---

## 4. fetch-markdown (brief)

**Bevendorff, J., Gupta, S., Kiesel, J., & Stein, B. (2023). An empirical comparison of web content extraction algorithms. *SIGIR '23*, 2594–2603.** https://doi.org/10.1145/3539618.3591920
- 14 extractors, 8 combined datasets (3,985 pages). Conclusion (from the authors' slides): "Readability / Trafilatura / DOM Distiller are the most robust right now." Resiliparse is about 10× faster but less accurate.
- No study evaluates markdown.new or Jina Reader. The proxies' ranking above trafilatura rests on convenience (no install, JS rendering), not measured quality.

**Barbaresi, A. (2021). Trafilatura: A web scraping library and command-line tool for text discovery and extraction. *ACL-IJCNLP 2021 System Demonstrations*.** https://aclanthology.org/2021.acl-demo.15 The tool's own benchmark ranks it top among open-source extractors. Treat that as self-reported.

**Implication:** the current order is defensible. Proxies first trades privacy for JS rendering and zero install, and the skill already flags the privacy cost. No evidence-driven reordering is needed. Two small edits:
- (a) Note that trafilatura is "the best-benchmarked open-source extractor (Bevendorff et al. 2023)," which justifies "best local extraction."
- (b) Consider putting trafilatura *first* when it is installed and the page is static (articles and docs). It is the evaluated option and keeps the URL local.
This is a judgment call, not a finding.

---

## 5. Evidence-quality notes

- **Shaw & Nave:** unreviewed working paper, but preregistered, large, with open materials, and the main effect is large (h = 0.81). Its *disfluency* claim is pure theory.
- **Disfluency effects:** the replication failure is about as clear as these things get: a multi-lab pooled analysis plus a null meta-analysis.
- **AI-reliance HCI studies:** mostly single preregistered online experiments (N ≈ 80–1,500) on quiz-like tasks (mazes, medical Q&A, LSAT, fact-checking). Directions are consistent: discriminating cues, sources and cheap verification help, while uniform friction and explanations don't. Effect sizes vary, and ecological validity for documents like post-mortems is untested. The same caveat the skill already applies to Shaw & Nave applies here.
- **Meincke et al. (2024):** one domain, one model, an embedding metric. Its "previous top ideas" result is the most direct evidence on riff's open question, but it is not a test of explicit crossover.
- **Style-marker studies:** corpus-level, robust in aggregate, but the marker words drift with model versions. Don't freeze kill lists.

## 6. Sources not used / could not verify

- Some DOIs, arXiv IDs, volume and page numbers (Kirk 2024, Liang 2024, Anderson 2024, Agarwal 2025, Padmakumar & He 2024, Steyvers 2025 pages, Lee 2025 DOI, Shu & Carlson 2014, Ferreira 2003, Oppenheimer 2006) come from my memory, not from fetched pages. Check them before citing them in a skill file.
- I could not obtain the full text of Durik et al. (2008) or Spyridakis & Isakson (1998). Their summaries above come from abstracts.
- I did not confirm the exact N = 7,367 in Meyer et al. (2015) from the paper itself. It is the figure usually cited from its abstract.
- I found no study that directly tests *inline bracket annotations on prose documents* against a control for reader deliberation. That is the gap a known-answer or blind eval in this repo could fill. The closest proxies are Spatharioti 2025 (highlighting) and Bo 2025 (uncertainty highlighting), and they disagree. The difference appears to be whether the highlighting tracks actual errors.
