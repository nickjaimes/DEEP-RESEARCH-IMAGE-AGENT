# DEEP-RESEARCH-IMAGE-AGENT — Deep Research Agent for Images

Ask deep questions about the sample images — a festival map, a market price
board, a workshop poster — and get a researched report where every claim is
quoted from its source, and what could not be determined is named plainly.

## Status

**Demonstration — small scale.**

This is our own small implementation, written from scratch in pure Python
(standard library only for the research engine). No upstream code is copied
into this repository. It proves the image deep-research pipeline end to end
on a tiny sample set; it is not the upstream model and does not claim to be.

**No vision-language model (VLM) runs in this workshop or in this demo.**
Nothing here "sees" a picture. The only machine reading of the pixels is OCR
text recognition. Everything else about the images comes from descriptions
written by a person.

## What works

- **3 original sample images** in `samples/`, drawn with Pillow for this demo
  (an invented festival map, a market fruit price board, and a lantern
  workshop poster — demonstration pictures with invented prices and times).
- **Three kinds of evidence, every item cited by file name** — 15 evidence
  items in total:
  1. **Image OCR** — text read from the pictures by RapidOCR in a real run on
     Dec 15, 2026, saved in `samples/images.json` with line-by-line
     confidence (10 + 10 + 9 lines read; confidence 0.89–0.999). The demo
     uses this saved OCR text by default and says so in every report;
     `--ocr` re-runs RapidOCR live when it is installed (tested).
  2. **Image descriptions** — captions and descriptions in
     `samples/images.json`, honestly labelled as **human-written, not
     vision-model output**.
  3. **Library passages** — 9 passages from 2 short original documents in
     `library/`, retrieved by TF-IDF word matching (adapted from our own
     RAG-ANYTHING retrieval core).
- **A research report** (Markdown) for each question, with three sections:
  **Answer** (extractive — composed only from quoted evidence, each quote
  cited), **Evidence** (each item with kind, source file, and match score),
  and **What could not be determined** (question words no source covers are
  named; if most of the question is uncovered, the report refuses to invent
  an answer). Honesty is a feature of the report, not a footnote.
- **A real demo:** `run_demo.py` asks 7 prepared questions — 2 answered from
  OCR, 1 from a human-written description, 1 from the library, 1 mixed
  description + library, 1 the sources cannot answer (who founded the
  festival, and in what year), and 1 partly known (workshop seats known,
  instructor's name unknown). In the run recorded on Dec 15, 2026,
  **7/7 passed**. Full real output: `docs/DEMO-RESULTS.md`.

## How to run

```bash
python3 research.py "How much is a mango and a coconut at the market?"
python3 research.py --out report.md "What colours are the paper lantern drawings on the workshop poster?"
python3 research.py --list-samples
python3 run_demo.py
python3 research.py --ocr "What time does the market open and close?"   # needs rapidocr-onnxruntime
python3 research.py --make-samples                                     # regenerates the PNGs, needs Pillow
```

`research.py` and `run_demo.py` need nothing beyond Python 3's standard
library for the normal path (saved OCR text). RapidOCR and Pillow are free,
open-source tools, needed only for the optional `--ocr` and `--make-samples`
paths. If you change the words on an image, re-run OCR — the saved OCR text
belongs to the images as shipped.

## Honest ceilings

- **No VLM.** Visual understanding is limited to OCR text plus the
  human-written sample descriptions. A question about something in a picture
  that is neither printed text nor in the written description cannot be
  answered.
- **Descriptions are human-written.** They are not produced by any vision
  model, and the demo labels them that way in every report.
- **Extractive, not generative.** The answer quotes evidence; no language
  model writes new facts. If a passage is not retrieved, it is not in the
  answer.
- **Word-matching retrieval.** TF-IDF matches words, so a question phrased
  with very different words from the sources may miss, and the
  could-not-determine check works by uncovered question words — a simple,
  honest signal, not true understanding. Research depth is bounded by the
  small offline library; there is no web lookup in this edition.
- **OCR is imperfect.** The saved real OCR splits some lines into single
  words (`MARKET / PRICE / BOARD`) and reads one price line at lower
  confidence (0.89). Those results are kept as read, not cleaned up, so the
  evidence stays true.
- **Tiny, invented sample set.** 3 images and 9 library passages about an
  invented festival and market. This proves the pipeline; it is not a
  research system over real photographs.

## The QUENNE direction

The practical edition of image deep research for the crew: a visitor
photographs a sign, a map, or a poster, asks a deep question, and receives
an answer that shows its sources and admits its limits. The same shape
serves the fleet's own work — MY TOUR GUIDE reads a photographed sign and
explains it in plain words; this agent is the research desk behind that
kind of tool, where every claim must carry its evidence.

## Upstream credit

This foundation is inspired by **OneSearch-VL (appletea233/OneSearch-VL)**,
credited by name:

- **Upstream project:** OneSearch-VL
- **Upstream home:** https://github.com/appletea233/OneSearch-VL
- **Upstream license:** Apache License 2.0

All credit for the upstream work belongs to its authors. No upstream code
was copied, forked, or cloned into this repository, and nothing here
presents their work as ours. Any future working edition must honour the
upstream license and credit the upstream project plainly.

## In this repository

- `research.py` — the research engine + CLI (evidence loading, TF-IDF
  retrieval, report composition, optional live OCR, sample-image drawing)
- `run_demo.py` — the 7-question demo with PASS/FAIL checks
- `samples/` — 3 original PNG sample images + `images.json` (human-written
  descriptions and the saved real OCR output)
- `library/` — 2 short original documents (festival and market guide, lantern workshop guide)
- `docs/DEMO-RESULTS.md` — the full real output of the demo run
- `docs/WAVE-PLAN.md` — the Wave 2 plan, with the true results added

---

QUENNE Initiative · SAFEWAY GUARDIAN family · Every invention tells a story.
Every story protects a life.

*Founded by Nick Santiago · December 14, 2026. Demonstration edition built
December 15, 2026.*
