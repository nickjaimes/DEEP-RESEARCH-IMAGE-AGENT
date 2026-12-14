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
