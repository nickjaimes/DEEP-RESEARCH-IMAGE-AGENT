# Wave Plan — DEEP-RESEARCH-IMAGE-AGENT

Part of the **Multimodal Foundations Program** (founder's order, Dec 15, 2026):
build the buildable foundation repositories into working editions, in waves,
honestly labelled at their true scale. Wave 1 (LOCALMIND / PRIVATE-DOCUMENT-QA,
MINICPM-OCR, RAG-ANYTHING) was built first. This repository is **Wave 2**,
paired with ONESEARCH-VL — one engine, two repos.

## Wave 2 target — demonstration scale

The practical edition of image deep research, inspired by OneSearch-VL
(appletea233/OneSearch-VL, Apache 2.0 — credit stands in the README):

- Give the agent one image (diagram, chart, sign, scene) and a deep question.
- The agent gathers: OCR text from the image (MINICPM-OCR pipeline), the
  image's caption/description record, and retrieved passages from a small
  reference library (RAG-ANYTHING core).
- It composes a grounded answer where every claim carries its source, and
  lists what it could **not** determine — honesty is a feature of the report,
  not a footnote.

## Evidence required before any status change

- A recorded run on the sample images with the composed reports saved in the
  repo as demo output, citations verified by hand.
- README status changes only to what the run proves, labelled
  **"Demonstration — small scale"**.

## Honest ceilings

- Visual understanding is limited to OCR text + descriptions; no
  vision-language model runs in the CPU workshop, and the edition will never
  claim otherwise.
- Research depth is bounded by the small reference library in the offline
  path.

*Plan written Dec 15, 2026. Status remains: foundation — not yet built.*

## True results — Dec 15, 2026

The Wave 2 target above was built and run in the workshop on Dec 15, 2026,
at demonstration scale. This section is the record of what the run proved;
the plan text above is kept as written.

- **Sample images:** 3 original pictures drawn with Pillow (festival map,
  market price board, lantern workshop poster) in `samples/`.
- **OCR, for real:** RapidOCR (rapidocr-onnxruntime, free/open source) was run
  on all 3 images. It read 10 + 10 + 9 lines, confidence 0.89–0.999. The
  saved output, with per-line confidence, lives in `samples/images.json`;
  the demo uses that saved OCR text by default and says so, and
  `python3 research.py --ocr "question"` re-runs OCR live (tested with the
  OCR venv). Known OCR imperfections are kept as read (some lines split
  into single words; one price line at 0.89 confidence).
- **Descriptions:** human-written captions/descriptions in
  `samples/images.json`, labelled as human-written in every report. No
  vision-language model ran — the honest ceiling in the plan stands exactly
  as written.
- **Retrieval:** TF-IDF word matching (adapted from our own RAG-ANYTHING
  core) over 15 evidence items: 3 image-OCR, 3 human-written descriptions,
  9 library passages from 2 original documents. Research depth is bounded
  by that small offline library, as the plan said.
- **Composition:** each report has Answer (extractive, quoted evidence with
  citations), Evidence (kind + source file + match score), and What could
  not be determined (uncovered question words named; a mostly-uncovered
  question gets an honest refusal instead of an invented answer). Honesty
  is a feature of the report, as planned.
- **Demo run:** `python3 run_demo.py` — 7 prepared questions (2 OCR,
  1 description, 1 library, 1 mixed description + library, 1 honestly
  unanswerable, 1 partly known), checking expected evidence kind, expected
  keywords, and that the could-not-determine section names the missing
  part. **Result: 7/7 passed.** Full real output: `docs/DEMO-RESULTS.md`.
  Citations were checked by hand against the sources while building.
- **Status now:** **Demonstration — small scale**, as the plan required —
  no claim beyond what this run proves. Next steps, when ordered: real
  photographs instead of drawn samples, a larger library, and one day a
  true vision model where the hardware allows it — each labelled at its
  true scale when it comes.
