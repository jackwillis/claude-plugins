# Fetch Markdown

`/fetch-markdown` · [Full skill](../text-utils/skills/fetch-markdown/SKILL.md)

## When to use

You want the text of a web page — an article, a blog post, documentation — and don't want to spend context on navigation, scripts, and page chrome.

Auto-triggers on: "fetch this page", "read this URL", "summarize this article", or when WebFetch would return bloated HTML.

## What it does

Tries five methods in order and stops at the first one that returns clean content:

1. **markdown.new** proxy
2. **Jina reader** proxy (renders JavaScript)
3. **trafilatura** — local article extractor
4. **curl + pandoc** — local, keeps the page chrome
5. **lynx -dump** — local, plaintext only

**Steps 1–2 send the URL to a third-party service.** For internal hosts, URLs carrying tokens or signed parameters, or anything you treat as private, Claude is told to skip straight to step 3. That depends on Claude recognizing the URL as private. If it's not obvious, say so.

## What to expect

For most public articles, one of the two proxies returns clean markdown. They tend to fail on different sites, so between them most domains are covered. The local fallbacks get progressively noisier: pandoc output includes navigation and footers, and lynx loses all formatting.

It won't help with pages behind a login; use browser tools for those. Local tools can't render JavaScript, so a JS-heavy private page may come back empty. If you need exact HTML fidelity, use WebFetch instead.

Requires `curl`. `pandoc`, `trafilatura`, and `lynx` are optional, one per fallback step.
