#!/usr/bin/env python3
"""
Demo / test harness for DEEP-RESEARCH-IMAGE-AGENT.
Asks 7 prepared research questions and checks each report:
- the expected kind of evidence is cited (image OCR / human-written image
  description / library passage),
- the expected keywords appear in the report,
- for questions the sources cannot answer, the "What could not be
  determined" section names the missing part instead of inventing an answer.

Run:  python3 run_demo.py
Save the real output:  python3 run_demo.py > docs/DEMO-RESULTS.md
Pure Python standard library. No vision-language model runs here.
"""
import sys
from research import research

CASES = [{'label': 'Description + library - first aid point and help', 'question': 'Where is the first aid point, and where can visitors ask for help finding the main stage?', 'expect_kinds': ['image description (human-written)', 'library passage'], 'expect_keywords': ['right side', 'information desk'], 'expect_answered': True}, {'label': 'OCR - mango and coconut prices', 'question': 'How much is a mango and a coconut at the market?', 'expect_kinds': ['image OCR'], 'expect_keywords': ['300', '450'], 'expect_answered': True}, {'label': 'OCR - market opening times', 'question': 'What time does the market open and close?', 'expect_kinds': ['image OCR'], 'expect_keywords': ['9:00', '17:00'], 'expect_answered': True}, {'label': 'Library - what to bring, what is ready', 'question': 'What should visitors bring to the lantern workshop, and what is ready at the community hall?', 'expect_kinds': ['library passage'], 'expect_keywords': ['scissors', 'glue'], 'expect_answered': True}, {'label': 'Description - lantern colours', 'question': 'What colours are the paper lantern drawings on the workshop poster?', 'expect_kinds': ['image description (human-written)'], 'expect_keywords': ['orange', 'pink', 'yellow', 'green'], 'expect_answered': True}, {'label': 'Honest unknown - festival founder and first year', 'question': 'Who founded the festival, and in what year did the first festival happen?', 'expect_keywords': [], 'expect_unknown': ['founded', 'year'], 'expect_cannot_answer': True}, {'label': 'Partly known - workshop seats, instructor unknown', 'question': 'How many seats are in the lantern workshop, and what is the name of the instructor?', 'expect_kinds': ['image OCR'], 'expect_keywords': ['20'], 'expect_unknown': ['instructor'], 'expect_answered': True}]

def check(case, report, info):
    problems = []
    for kind in case.get("expect_kinds", []):
        if kind not in info["kinds"]:
            problems.append("expected evidence kind not cited: " + kind)
    low = report.lower()
    for kw in case.get("expect_keywords", []):
        if kw.lower() not in low:
            problems.append("expected keyword missing: " + kw)
    unknown_section = report.split("## What could not be determined")[-1].lower()
    for kw in case.get("expect_unknown", []):
        if kw.lower() not in unknown_section:
            problems.append("could-not-determine section does not name: " + kw)
    if case.get("expect_cannot_answer") and not info["cannot_answer"]:
        problems.append("expected an honest could-not-determine answer")
    if case.get("expect_answered") and info["cannot_answer"]:
        problems.append("expected an answered report, got could-not-determine")
    return problems

def main():
    print("# Demo results - DEEP-RESEARCH-IMAGE-AGENT")
    print()
    print("Real output of `python3 run_demo.py`, run Dec 15, 2026 in the workshop.")
    print("No vision-language model ran. Image evidence is saved RapidOCR text plus")
    print("human-written descriptions; library passages are TF-IDF word matching.")
    print()
    passed = 0
    for i, case in enumerate(CASES, 1):
        report, info = research(case["question"])
        problems = check(case, report, info)
        ok = not problems
        passed += ok
        print("=" * 72)
        print("CASE %d/%d - %s - %s" % (i, len(CASES), case["label"],
                                        "PASS" if ok else "FAIL"))
        print("=" * 72)
        print()
        print(report)
        print("Check: expected kinds %s; expected keywords %s; "
              "expected could-not-determine terms %s."
              % (case.get("expect_kinds", []), case.get("expect_keywords", []),
                 case.get("expect_unknown", [])))
        print("Cited kinds: %s" % info["kinds"])
        print("Uncovered question words: %s" % info["uncovered"])
        if problems:
            for p in problems:
                print("FAIL reason: " + p)
        print()
    print("=" * 72)
    print("RESULT: %d/%d passed" % (passed, len(CASES)))
    return 0 if passed == len(CASES) else 1

if __name__ == "__main__":
    raise SystemExit(main())
