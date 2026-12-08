# Disfluent

`/disfluent` — based on Shaw & Nave (2026) and the AI-reliance literature · [Full skill](../text-utils/skills/disfluent/SKILL.md)

## When to use

You have AI-generated text and you want to make sure neither you nor your readers sleepwalk through it. The text reads smoothly, but smooth can mean "hides uncertainty behind confident prose." This skill strips the rhetoric that makes claims feel settled and puts specific, checkable flags where the uncertainty actually is.

Despite the name, it doesn't try to make text harder to read. The classic finding that hard-to-read text makes people think harder didn't replicate. What does reduce overreliance on AI is making verification cheap and showing exactly where the doubt belongs, so that's what the skill does.

Auto-triggers on: "add friction", "make this rougher", "disfluent", reviewing AI-assisted writing.

## What it does

Two passes:

**Surface pass (mechanical):** Strips rhetorical cues that create the illusion of rigor — "Furthermore," "Additionally," "In conclusion," persuasive rule-of-three lists. Reduces subordination so each claim stands alone and can be individually challenged. The text gets shorter and plainer.

**Epistemic pass (judgment):** Flags unsupported claims with what to check, names a specific rival explanation rather than a generic "may reflect," points out internal contradictions, hedges inferences but never measurements, marks provenance (fact vs. inference vs. speculation), and leaves conclusions for the reader to draw.

Two modes:

- **Draft mode** (default) — bracket annotations for self-review: `[causal claim — was it X or something else?]`
- **Share mode** — weaves specific, professional uncertainty into prose for text going to others

## What to expect

The goal is for established facts and direct measurements to get zero friction, with unsupported claims getting heavy friction. If calibrated well, you learn where the text is strong by noticing where friction is absent. In practice, the epistemic pass can over- or under-apply friction (see [open questions](internal/open-questions.md)).

Short or already-plain text comes back unchanged with a one-line note. Over-flagging isn't the safe side: flags on everything teach readers to ignore flags, or to doubt correct claims too. The skill includes a calibration example showing which sentences to leave alone.

## Example

**Before:**
> The migration reduced query latency because the new connection pooler handles load more efficiently. The migration has clearly been a success and the team should plan to upgrade the remaining services.

**After (draft):**
> The migration reduced query latency `[causal claim — was it the pooler, the version upgrade, or the weekend's lower traffic?]` `[Let the reader judge success and decide the rollout plan based on the numbers.]`

The direct observations (p99 was 45ms, disk dropped to 61%) stay untouched.
