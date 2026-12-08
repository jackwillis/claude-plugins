# PDF to Text

`/pdf-to-text` · [Full skill](../text-utils/skills/pdf-to-text/SKILL.md)

## When to use

You need the text out of a PDF and the built-in reader isn't enough: the file is large, scanned, or full of images.

Auto-triggers on: "read this PDF", "extract text from PDF", "what does this PDF say", scanned documents.

## What it does

- **Text-based PDFs:** `pdftotext`, with `-layout` for tables and columns
- **Scanned PDFs:** if the word count comes back near zero, OCR with `ocrmypdf` or `tesseract`, then extract
- **Large PDFs:** pull out a page range with `qpdf` first

## What to expect

Fast, plain text for normal PDFs. OCR is slower and only as good as the scan. Tables often come out jumbled, because pdftotext doesn't understand table structure. `-layout` helps, but complex tables may need a dedicated extractor. Encrypted PDFs need `qpdf --decrypt` first. If the output is garbled unicode, the PDF uses fonts without a text encoding, and OCR is the fallback.

Requires `pdftotext` (poppler) and `qpdf`. OCR needs `tesseract`, plus `ocrmypdf` if you want the wrapper.
