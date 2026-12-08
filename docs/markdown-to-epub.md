# Markdown to EPUB

`/markdown-to-epub` · [Full skill](../text-utils/skills/markdown-to-epub/SKILL.md)

## When to use

You want an ebook, a reflowable file for an e-reader, from markdown.

Auto-triggers on: "make an epub", "export as epub", "ebook version", "send to Kindle".

## What it does

Runs pandoc's EPUB3 writer with a bundled stylesheet. Pandoc handles packaging, navigation, and the manifest. On top of that the skill covers title/author metadata (from a YAML header or flags), a cover image, which heading level starts a new chapter, and combining multiple markdown files into one book.

## What to expect

A single `.epub` file. EPUB reflows, so precise layout (multi-columns, positioning, floating figures) won't survive. If layout matters or you want print output, use [markdown-to-pdf](markdown-to-pdf.md) instead. Code blocks often render poorly on e-readers, and images over ~2 MB can choke them. Preview on the target device.

Kindle takes EPUB directly through Send to Kindle, so .mobi conversion is only needed for old devices.

Requires `pandoc`.
