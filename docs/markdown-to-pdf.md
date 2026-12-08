# Markdown to PDF

`/markdown-to-pdf` · [Full skill](../text-utils/skills/markdown-to-pdf/SKILL.md)

## When to use

You want a printable, styled PDF from markdown.

Auto-triggers on: "make a PDF", "render this to PDF", "printable version", "export as PDF".

## What it does

Renders markdown to HTML with pandoc, then to PDF with weasyprint, styled by one of four bundled CSS themes:

- **default** — Charis SIL / Charter body, Fira Sans headings, ~75-character measure
- **editing** — same as default, double-spaced for review; links become a numbered reference list and footnotes go to the page bottom
- **correspondence** — PT Serif/PT Sans, 11pt, black-on-white, faxable
- **disfluent** — VT323 terminal body font and Bitcount pixel headings, with an "AI-GENERATED" page header

Unless you name a theme, Claude asks which one you want before rendering. If the text was written by Claude or another LLM, it recommends `disfluent` and uses it unless you pick something else. The idea is that the page itself signals machine origin. Pair it with [`/disfluent`](disfluent.md) if you want the text to carry that friction too.

It can also add a table of contents, numbered sections, or a custom title and author. It can edit a theme on request.

## What to expect

A PDF with page numbers in the theme you chose. Weasyprint has limits: multi-column layouts and floating figures may not come out the way you want. If you need a .docx, Claude uses plain pandoc instead.

Requires `pandoc` and `weasyprint`.
