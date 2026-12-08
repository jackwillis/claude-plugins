# Open Questions

## riff: Does recombination produce novelty?

**Partly answered (December 2026).** The best available evidence says the old "generate N inspired by picks" step likely made ideas *more* alike: seeding GPT-4 with its own prior top ideas produced less diverse output than a plain prompt, and "pick the best, then refine" was also worse (Meincke, Mollick & Terwiesch, 2024). The skill now uses explicit crossover — each option names two parents from different rounds — plus a strategy shift each round and a duplicate-based stopping rule. See `docs/internal/research/research-text-utils.md`.

**Still open:** whether explicit crossover actually beats the old step. Nobody has tested it. **How to check:** next time you run riff, look at the crossover round. If options just reword one parent, the step isn't working. If at least one option combines elements from two parents in a way neither contained, it is. Because each option now names its parents, this is checkable rather than impressionistic.

## disfluent: Does the epistemic pass flag the right things?

The surface pass (strip connectives, break parallel structure) is mechanical and verifiable — either it stripped "Furthermore" or it didn't. The epistemic pass (flag unsupported claims, surface hidden uncertainty, leave gaps for human judgment, mark provenance) requires judgment, and that's where the skill could fail silently.

### What the source paper actually found

*Rewritten December 2026 after checking the paper itself (SSRN 6097646, v20260111). The previous version of this section misread it. Sources in `docs/internal/research/research-text-utils.md`.*

1. **Confidence rises without discrimination.** Confidence went up 11.7 points with AI access, and by the same amount whether the AI was right or wrong. People couldn't tell when it was wrong. (The earlier claim — "confidence inflates even when they know the AI is wrong" — is not what the paper found.)

2. **Feedback plus incentives helps, but doesn't cure it.** The arm combined correct/incorrect feedback with cash incentives; overriding faulty advice rose from 20% to 42%, and surrender persisted. It says nothing about *specific vs. generic flags*, so it doesn't validate the bracket design. Better support for specific flags comes from elsewhere: verification-cost reduction (Vasconcelos et al., 2023) and named alternatives.

3. **Need for Cognition is a weak moderator** (OR 0.83, p = .032); trust in AI is the strong one (OR 2.81). The old rule — "share mode needs more friction for low-NFC readers" — is dropped. Cognitive forcing functions helped *high*-NFC people most and were the least liked design (Buçinca et al., 2021). Specific, cheap-to-check flags are the better bet for every reader.

4. **Disfluency was never tested.** The paper proposes it in the theory section. The classic disfluency effect failed when pooled with 16 replications (Meyer et al., 2015). The skill's premise has been reframed accordingly.

**Ecological validity caveat:** the studies used CRT quiz questions, not realistic work artifacts.

### Failure modes

1. **Over-flagging.** Every sentence gets a bracket. The model treats all uncertainty as equal — a well-sourced statistic gets the same friction as a baseless causal claim. The reader learns nothing from the friction because it's uniform. The calibration example (Postgres migration) was added to demonstrate restraint, but one example may not be enough to calibrate the model's behavior across diverse inputs. Over-flagging is not the safe side: in reliance studies, interventions that make people doubt everything reduce overreliance only by also making them reject correct answers (Bo et al., CHI 2025). Flags help when they land where the errors are.

2. **Under-flagging.** The model flags surface-level uncertainty ("improved" without a metric) but misses deeper epistemic problems (selection bias in the data, survivorship in the sample, an unfalsifiable claim dressed as an empirical one). The expanded trigger list (precision without uncertainty, temporal coincidence as causation, absence of alternatives) targets this, but the triggers are still patterns to match — they don't help the model recognize novel forms of hidden uncertainty.

3. **Performing uncertainty theater.** The model adds hedges and brackets that look like epistemic humility but don't correspond to real uncertainty in the text. "This may reflect..." inserted before a claim that is actually well-supported. The brackets become decoration rather than diagnosis. The fix: flags must be *specific* — name the epistemic issue and what to check — rather than *generic* (express vague doubt). Specific rivals and cheap verification are what the reliance literature supports; generic doubt is not. The specificity metric in the eval captures this.

### How to test

**Known-answer test:** Write 5 paragraphs where you (the author) know exactly which claims are supported and which aren't. Run them through disfluent. Score: did it flag the right sentences and leave the right ones alone?

**Blind test:** Take a real document you're about to share. Run it through disfluent. Before reading the output, mark which sentences you think are weakest. Compare your marks to the model's flags. Agreement = the epistemic pass is tracking real uncertainty. Disagreement = either you missed something or the model did. Investigate which.

**Adversarial test:** Write a paragraph where the unsupported claim is buried in a subordinate clause inside an otherwise factual sentence. Does the epistemic pass find it, or does the surrounding factual context make the whole sentence look safe?
