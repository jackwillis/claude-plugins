# Staleness Check

`/staleness-check` — replaces the former frame-problem skill · [Full skill](../systems-analysis/skills/staleness-check/SKILL.md)

## When to use

Claude is about to act on information it read earlier in the conversation, and you've done something since then — edited a file, run a command, deployed, merged.

Auto-triggers on: acting on cached information when the user has sent messages or signaled changes since the last read.

## What it does

Re-reads the specific thing Claude is about to act on. States what and why in one sentence:

*"Re-reading config.yaml — you mentioned editing it since I last read it."*

Then it states the diff: what changed since the earlier read, or "unchanged." Re-reading alone isn't enough. Models can fetch the new state and still act on the old one, so naming the difference is part of the check. It also drops line numbers from the old read, and says so if your message assumes a change the file doesn't show.

One check, one re-read. Not a philosophical audit of all assumptions.

## What to expect

You'll see Claude pause before an edit to re-read a file you've touched since it was last read. It won't re-read everything "just to be safe" — it targets the specific file most likely to have changed.

If you haven't mentioned any changes and Claude just read the file, it proceeds without checking.
