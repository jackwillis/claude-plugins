# Riff

`/riff` — invoke explicitly · [Full skill](../text-utils/skills/riff/SKILL.md)

## When to use

You're naming something, exploring phrasings, or generating title options and you don't want to settle on the first decent option.

Not auto-triggered. Invoke with `/riff "seed phrase"` and optionally a size.

## What it does

Runs interleaved diverge/converge rounds: generate options, generate more with a different strategy, select the best, cross pairs of picks from different rounds, select again from all rounds. The key disciplines are delaying selection, switching strategy each round, and mixing across all rounds to prevent recency bias. It stops early if rounds start producing mostly duplicates.

Crossover is explicit: each crossover option names its two parents (`a3 × b2`) and what it takes from each. Loosely asking a model for ideas "inspired by" its favorites makes the next batch *more* alike, according to the best available study, so riff doesn't do that.

Three sizes:
- **small** — 3-5 finalists, 2 diverge/converge cycles
- **medium** — 6-10 finalists, 4 cycles
- **large** — 11-20 finalists, 5+ cycles

## What to expect

Claude shows the full trace: every generation round with its strategy, every selection, every crossover with its parents. The final picks draw from all rounds, not just the last one, and include at least one wildcard: an option someone else running the same prompt probably wouldn't get. Whether explicit crossover beats the old approach hasn't been tested; because parents are named, you can check whether a crossover really combines two ideas or just rewords one.
