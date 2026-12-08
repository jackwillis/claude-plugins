---
name: riff
description: Use when the user needs to generate name, title, or phrase variations — especially when stuck on naming, brainstorming alternatives, or wanting to explore options before committing. Triggers on "name ideas", "what should I call", "help me name", "brainstorm names", "alternatives for", or explicit /riff invocation.
---

# Riff

Generate variations on a name, title, phrase, or sentence by running multiple rounds of divergent generation and convergent selection. Prevents settling on the first decent option.

## How to use

The user invokes `/riff` with a seed and optionally a size:

- `/riff "name for a CLI tool that fetches markdown"` — asks for size, then runs
- `/riff "name for a CLI tool that fetches markdown" small` — runs immediately

**Seed** can be either:
- A thing to riff on: `"fetch-markdown"`
- A description of what's needed: `"name for a CLI tool that fetches web pages as markdown"`

**Size** controls how many finalists and how many rounds:
- **small** — 3-5 finalists, 2 diverge/converge cycles
- **medium** — 6-10 finalists, 4 diverge/converge cycles
- **large** — 11-20 finalists, 5+ diverge/converge cycles

If the user doesn't specify a size, ask.

## Running the game

Run the game for the chosen size below. Display every round as you go — the user wants to see the full trace, not just the final list. Annotate each round with its generation letter and step type.

### Output format

```
## [a] — generate 7
1. option-one
2. option-two
...

## [b] — generate 5
1. ...

## [a,b] — select best 4
1. ...

## [c] — 3 crossovers from picks
1. option-name   (a3 × b2: a3's verb, b2's metaphor)
...

## Final — 5 finalists from [a,b,c]
1. ...
```

### Small game (3-5 finalists)

1. Generate 7 options `[a]`
2. Generate 5 more `[b]`
3. Select best 4 from `[a,b]`
4. Generate 3 crossovers from the picks `[c]`
5. Select final 3-5 from all `[a,b,c]`

### Medium game (6-10 finalists)

1. Generate 11 options `[a]`
2. Generate 5 more `[b]`
3. Generate 6 more `[c]`
4. Select best 4 from `[a,b,c]`
5. Generate 2 more `[d]`
6. Generate 10 more `[e]`
7. Select best 3 from `[d,e]`
8. Generate 7 crossovers from those picks `[f]`
9. Generate 4 more `[g]`
10. Select top 5 from all `[a,b,c,d,e,f,g]`
11. Generate 1 more `[h]`
12. Select final 6-10 from all rounds

### Large game (11-20 finalists)

1. Generate 15 options `[a]`
2. Generate 10 more `[b]`
3. Generate 12 more `[c]`
4. Select best 8 from `[a,b,c]`
5. Generate 6 more `[d]`
6. Generate 10 more `[e]`
7. Select best 5 from `[d,e]`, then generate 2 crossovers from the picks `[f]`
8. Generate 12 more `[g]`
9. Generate 8 more `[h]`
10. Select top 10 from all `[a,b,c,d,e,f,g,h]`
11. Generate 5 more `[i]`
12. Generate 3 crossovers from the top 10 `[j]`
13. Select final 11-20 from all rounds

## Principles

Follow these during every game — they are what make the technique work:

- **Multiple generation rounds before any selection.** Do not select after the first round. Generate at least twice before converging.
- **Selection pools mix across generations.** When selecting, draw from all prior rounds, not just the most recent. This prevents recency bias.
- **Crossover, not "inspired by."** In a crossover round, every option names two parents from *different* rounds and takes one specific element from each: `(a3 × b2: a3's verb, b2's metaphor)`. Loosely "inspired by the picks" doesn't work — seeding a model with its own favorites makes the next batch *more* alike, not less (Meincke, Mollick & Terwiesch, 2024). Naming parents also makes it checkable: if an option just rewords one parent, it's not a crossover.
- **Shift strategy every generation round.** Each round gets a different angle, stated in its header: one word only, a metaphor from another domain, a verb, a constraint ("under 6 letters"), the opposite tone. Pools from different strategies overlap less than pools from one strategy repeated. (The varied batch sizes in the games are fine to keep, but they're not what produces variety.)
- **Never stop after the first convergence.** Always generate more after a selection step. The non-obvious ideas come from post-selection generation.
- **Final selection draws from all rounds.** Not just recent ones.
- **Select for distinctiveness, and keep one wildcard.** Models pick the conventional option, and people using the same model converge on the same names. In every selection step, ask which picks someone else running this prompt would also get — and keep at least one that they wouldn't. For names, prefer the pronounceable: easy-to-say names carry a processing-fluency advantage — newly listed stocks with easy names even outperformed hard-to-pronounce ones in the short term (Alter & Oppenheimer, 2006).
- **Stop when the well is dry.** If more than a third of a round are near-duplicates of earlier options, switch strategy; if the next round is also mostly duplicates, stop and go to final selection even if steps remain. Model idea pools saturate quickly — in one study only 5% of 4,000 generated ideas survived deduplication (Si et al., 2025).

## Red flags

- All options in a round sound the same — you're in a rut. The next round's strategy shift should be a big one (different domain, different part of speech), not a variation.
- Selection keeps picking from the same round — the other rounds may be too similar. Generate with an explicit stylistic shift.
- The seed is too vague to generate meaningful variations — ask the user to clarify before starting.

## Sources

- Meincke, L., Mollick, E., & Terwiesch, C. (2024). Prompting Diverse Ideas: Increasing AI Idea Variance. https://arxiv.org/abs/2402.01727 — Seeding with prior top ideas and "pick best, then refine" both reduced diversity; a single chain-of-thought "list, then make them bolder and more different" prompt came closest to human-group diversity.
- Meincke, L., Nave, G., & Terwiesch, C. (2025). ChatGPT decreases idea diversity in brainstorming. *Nature Human Behaviour* 9(6), 1107–1109. https://doi.org/10.1038/s41562-025-02173-x
- Si, C., Yang, D., & Hashimoto, T. (2025). Can LLMs Generate Novel Research Ideas? *ICLR 2025*. https://arxiv.org/abs/2409.04109 — ~5% of 4,000 generated ideas survived deduplication; unique ideas plateau.
- Alter, A. L., & Oppenheimer, D. M. (2006). Predicting short-term stock fluctuations by using processing fluency. *PNAS* 103(24), 9369–9372. https://doi.org/10.1073/pnas.0601071103
