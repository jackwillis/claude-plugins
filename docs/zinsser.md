# Tighten Prose

`/zinsser` — based on Zinsser, *On Writing Well* · [Full skill](../text-utils/skills/zinsser/SKILL.md)

## When to use

You have a draft that's wordy, padded with qualifiers, or full of corporate verbs, and you want it tightened without having your voice replaced.

Triggers only on explicit requests: `/zinsser`, "Zinsser this", "tighten this", "cut the clutter". General editing requests don't load it.

## What it does

Two passes, each shown as before/after with a terse list of what changed:

**Surface pass (mechanical):** Cuts intensifiers (`very`, `quite`, `sort of`) but leaves hedges (`largely`, `somewhat`) alone, since those say how sure you are. Also cuts redundant pairs (`past history`), prepositional bloat (`divide up`), duplicate adverbs (`whisper quietly`), nominalizations (`make a decision` → `decide`), and hollow connectives (`Furthermore`, `It should be noted that`).

**Voice pass (judgment):** Passive → active when it's a true passive and the subject is known, LLM-favored words (`delve`, `underscore`, `pivotal`) → plain ones, trailing "…, highlighting X" clauses → their own sentence or cut, corporate verbs → plain ones (`utilize` → `use`), vague nouns → specific ones when the referent can be inferred from context, and false impersonals (`it can be seen that`) → direct statements. It rewrites only when the result is clearly better.

It doesn't invent specifics. If a passive sentence has no inferable subject, or a vague noun has no inferable referent, it leaves it alone or flags it for you. Sentence rhythm gets a flag, never a rewrite. Code blocks are skipped.

## What to expect

For text under three sentences, it runs a single light edit with a one-line note. If there's nothing to fix, it says so instead of printing identical before/after blocks.

It's a craft tool, not an epistemic one. It cuts clutter, but it doesn't check whether the claims are supported, and it doesn't fix grammar. For epistemic friction, it composes with [`/disfluent`](disfluent.md): run `/zinsser` first, then `/disfluent`.

## Example

**Before:**
> The team made a decision to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. Mistakes were made in the rollout sequence.

**After:**
> The team decided to roll back the change after errors were reported. The migration was largely stable, with one region experiencing elevated latency. [Who made mistakes in the rollout sequence? Subject unknown — flag for writer.]

"Largely" stays because the same sentence states the exception. "Errors were reported" stays passive because nothing says who reported them. "Mistakes were made" gets a flag, not an invented subject.
