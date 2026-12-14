# Demo results - DEEP-RESEARCH-IMAGE-AGENT

Real output of `python3 run_demo.py`, run Dec 15, 2026 in the workshop.
No vision-language model ran. Image evidence is saved RapidOCR text plus
human-written descriptions; library passages are TF-IDF word matching.

========================================================================
CASE 1/7 - Description + library - first aid point and help - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** Where is the first aid point, and where can visitors ask for help finding the main stage?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "The information desk near the entrance gate helps visitors find the main stage, food street and first aid point." [E1 - library passage, library/festival-and-market-guide.md]
- "Ask at the desk if you lose your group." [E1 - library passage, library/festival-and-market-guide.md]
- "FESTIVAL / MAP / MAIN / STAGE / FOOD / STREET / FIRST AID / INFORMATION / DESK / ENTRANCE GATE" [E2 - image OCR, samples/festival-stage-map.png]
- "Festival map with main stage, food street and first aid." [E3 - image description (human-written), samples/images.json -> festival-stage-map.png]
- "A green cross marks the first aid point on the right side of the map." [E3 - image description (human-written), samples/images.json -> festival-stage-map.png]

## Evidence

### E1 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Finding your way
- Match score: 0.571 (TF-IDF word matching)
- Text: The information desk near the entrance gate helps visitors find the main stage, food street and first aid point. Ask at the desk if you lose your group.

### E2 - image OCR

- Source: `samples/festival-stage-map.png`
- About: Festival map with main stage, food street and first aid - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.308 (TF-IDF word matching)
- Text: FESTIVAL / MAP / MAIN / STAGE / FOOD / STREET / FIRST AID / INFORMATION / DESK / ENTRANCE GATE

### E3 - image description (human-written)

- Source: `samples/images.json -> festival-stage-map.png`
- About: Festival map with main stage, food street and first aid
- Match score: 0.301 (TF-IDF word matching)
- Text: Festival map with main stage, food street and first aid. A festival map panel with a purple title band. A large stage shape in a bright orange colour sits on the right side, with rows of small dots for the audience below it. A green cross marks the first aid point on the right side of the map. A small entrance gate drawing sits at the bottom left corner.

### E4 - library passage

- Source: `library/festival-and-market-guide.md`
- About: First aid
- Match score: 0.242 (TF-IDF word matching)
- Text: The first aid point treats small cuts and heat sickness. Tell a festival helper at once if a person feels dizzy in the crowd.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image description (human-written)', 'library passage']; expected keywords ['right side', 'information desk']; expected could-not-determine terms [].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)', 'library passage']
Uncovered question words: []

========================================================================
CASE 2/7 - OCR - mango and coconut prices - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** How much is a mango and a coconut at the market?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "MARKET / PRICE / BOARD / MANGO 300 YEN / BANANA 200 / YEN / COCONUT 450 YEN / OPEN / 9:00 TO / 17:00" [E1 - image OCR, samples/market-price-board.png]
- "Three round fruit drawings sit on the right side of the board: a yellow mango, a curved banana, and a green coconut." [E2 - image description (human-written), samples/images.json -> market-price-board.png]
- "Market price board for fruit." [E2 - image description (human-written), samples/images.json -> market-price-board.png]
- "A ripe mango smells sweet near the stem." [E3 - library passage, library/festival-and-market-guide.md]
- "A coconut that sounds full of water when shaken is usually fresh." [E3 - library passage, library/festival-and-market-guide.md]

## Evidence

### E1 - image OCR

- Source: `samples/market-price-board.png`
- About: Market price board for fruit - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.309 (TF-IDF word matching)
- Text: MARKET / PRICE / BOARD / MANGO 300 YEN / BANANA 200 / YEN / COCONUT 450 YEN / OPEN / 9:00 TO / 17:00

### E2 - image description (human-written)

- Source: `samples/images.json -> market-price-board.png`
- About: Market price board for fruit
- Match score: 0.293 (TF-IDF word matching)
- Text: Market price board for fruit. A price board with a brown wooden frame and a brown title band. Three round fruit drawings sit on the right side of the board: a yellow mango, a curved banana, and a green coconut. The price writing sits on a white background.

### E3 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Choosing fruit
- Match score: 0.257 (TF-IDF word matching)
- Text: A ripe mango smells sweet near the stem. A coconut that sounds full of water when shaken is usually fresh.

### E4 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Market hours
- Match score: 0.163 (TF-IDF word matching)
- Text: The market opens in the morning and closes in the early evening. Fresh fruit often sells out before closing time on busy days.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR']; expected keywords ['300', '450']; expected could-not-determine terms [].
Cited kinds: ['image OCR', 'image description (human-written)', 'library passage', 'library passage']
Uncovered question words: []

========================================================================
CASE 3/7 - OCR - market opening times - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** What time does the market open and close?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "The market opens in the morning and closes in the early evening." [E1 - library passage, library/festival-and-market-guide.md]
- "Fresh fruit often sells out before closing time on busy days." [E1 - library passage, library/festival-and-market-guide.md]
- "MARKET / PRICE / BOARD / MANGO 300 YEN / BANANA 200 / YEN / COCONUT 450 YEN / OPEN / 9:00 TO / 17:00" [E2 - image OCR, samples/market-price-board.png]
- "Market price board for fruit." [E3 - image description (human-written), samples/images.json -> market-price-board.png]

## Evidence

### E1 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Market hours
- Match score: 0.504 (TF-IDF word matching)
- Text: The market opens in the morning and closes in the early evening. Fresh fruit often sells out before closing time on busy days.

### E2 - image OCR

- Source: `samples/market-price-board.png`
- About: Market price board for fruit - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.174 (TF-IDF word matching)
- Text: MARKET / PRICE / BOARD / MANGO 300 YEN / BANANA 200 / YEN / COCONUT 450 YEN / OPEN / 9:00 TO / 17:00

### E3 - image description (human-written)

- Source: `samples/images.json -> market-price-board.png`
- About: Market price board for fruit
- Match score: 0.087 (TF-IDF word matching)
- Text: Market price board for fruit. A price board with a brown wooden frame and a brown title band. Three round fruit drawings sit on the right side of the board: a yellow mango, a curved banana, and a green coconut. The price writing sits on a white background.

### E4 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Fruit prices
- Match score: 0.080 (TF-IDF word matching)
- Text: Market fruit prices change with the season. The price board at the stall shows the price for one piece of fruit on that day.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR']; expected keywords ['9:00', '17:00']; expected could-not-determine terms [].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)', 'library passage']
Uncovered question words: []

========================================================================
CASE 4/7 - Library - what to bring, what is ready - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** What should visitors bring to the lantern workshop, and what is ready at the community hall?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Paper, glue and string are ready at the community hall, so visitors do not need to bring paper." [E1 - library passage, library/workshop-guide.md]
- "Bring scissors to the lantern workshop." [E1 - library passage, library/workshop-guide.md]
- "LANTERN / WORKSHOP / SATURDAY / 14:00 / COMMUNITY / HALL / BRING SCISSORS / 20 SEATS / ONLY" [E2 - image OCR, samples/lantern-workshop-poster.png]
- "The lantern workshop keeps the class small so the teacher can help every visitor." [E3 - library passage, library/workshop-guide.md]

## Evidence

### E1 - library passage

- Source: `library/workshop-guide.md`
- About: What to bring
- Match score: 0.716 (TF-IDF word matching)
- Text: Bring scissors to the lantern workshop. Paper, glue and string are ready at the community hall, so visitors do not need to bring paper.

### E2 - image OCR

- Source: `samples/lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.388 (TF-IDF word matching)
- Text: LANTERN / WORKSHOP / SATURDAY / 14:00 / COMMUNITY / HALL / BRING SCISSORS / 20 SEATS / ONLY

### E3 - library passage

- Source: `library/workshop-guide.md`
- About: Seats and the small class
- Match score: 0.175 (TF-IDF word matching)
- Text: The lantern workshop keeps the class small so the teacher can help every visitor. Seats fill quickly, so arrive early on Saturday.

### E4 - image description (human-written)

- Source: `samples/images.json -> lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday
- Match score: 0.170 (TF-IDF word matching)
- Text: Lantern workshop poster for Saturday. A workshop poster with a deep red title band. Four round paper lantern drawings hang in a row below the title band. Their colours are orange, pink, yellow and green. The writing below the lanterns sits on a cream background.

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['library passage']; expected keywords ['scissors', 'glue']; expected could-not-determine terms [].
Cited kinds: ['library passage', 'image OCR', 'library passage', 'image description (human-written)']
Uncovered question words: []

========================================================================
CASE 5/7 - Description - lantern colours - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** What colours are the paper lantern drawings on the workshop poster?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "Lantern workshop poster for Saturday." [E1 - image description (human-written), samples/images.json -> lantern-workshop-poster.png]
- "Four round paper lantern drawings hang in a row below the title band." [E1 - image description (human-written), samples/images.json -> lantern-workshop-poster.png]
- "Keep paper lanterns away from water so the colours stay bright." [E2 - library passage, library/workshop-guide.md]
- "Paper lanterns use a small electric light, never a real flame." [E2 - library passage, library/workshop-guide.md]
- "Bring scissors to the lantern workshop." [E3 - library passage, library/workshop-guide.md]
- "Paper, glue and string are ready at the community hall, so visitors do not need to bring paper." [E3 - library passage, library/workshop-guide.md]

## Evidence

### E1 - image description (human-written)

- Source: `samples/images.json -> lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday
- Match score: 0.533 (TF-IDF word matching)
- Text: Lantern workshop poster for Saturday. A workshop poster with a deep red title band. Four round paper lantern drawings hang in a row below the title band. Their colours are orange, pink, yellow and green. The writing below the lanterns sits on a cream background.

### E2 - library passage

- Source: `library/workshop-guide.md`
- About: Lantern safety
- Match score: 0.341 (TF-IDF word matching)
- Text: Paper lanterns use a small electric light, never a real flame. Keep paper lanterns away from water so the colours stay bright.

### E3 - library passage

- Source: `library/workshop-guide.md`
- About: What to bring
- Match score: 0.289 (TF-IDF word matching)
- Text: Bring scissors to the lantern workshop. Paper, glue and string are ready at the community hall, so visitors do not need to bring paper.

### E4 - image OCR

- Source: `samples/lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.275 (TF-IDF word matching)
- Text: LANTERN / WORKSHOP / SATURDAY / 14:00 / COMMUNITY / HALL / BRING SCISSORS / 20 SEATS / ONLY

## What could not be determined

Nothing in the question was left uncovered by the sources checked. That means the words of the question were found in the evidence - it is not proof that the answer is complete in the real world.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image description (human-written)']; expected keywords ['orange', 'pink', 'yellow', 'green']; expected could-not-determine terms [].
Cited kinds: ['image description (human-written)', 'library passage', 'library passage', 'image OCR']
Uncovered question words: []

========================================================================
CASE 6/7 - Honest unknown - festival founder and first year - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** Who founded the festival, and in what year did the first festival happen?

## Answer

This could not be determined from the sources in this small set. No answer is invented. The closest evidence that was checked is listed below, and the missing parts are named in the last section.

## Evidence

### E1 - image OCR

- Source: `samples/festival-stage-map.png`
- About: Festival map with main stage, food street and first aid - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.183 (TF-IDF word matching)
- Text: FESTIVAL / MAP / MAIN / STAGE / FOOD / STREET / FIRST AID / INFORMATION / DESK / ENTRANCE GATE

### E2 - library passage

- Source: `library/festival-and-market-guide.md`
- About: First aid
- Match score: 0.174 (TF-IDF word matching)
- Text: The first aid point treats small cuts and heat sickness. Tell a festival helper at once if a person feels dizzy in the crowd.

### E3 - image description (human-written)

- Source: `samples/images.json -> festival-stage-map.png`
- About: Festival map with main stage, food street and first aid
- Match score: 0.166 (TF-IDF word matching)
- Text: Festival map with main stage, food street and first aid. A festival map panel with a purple title band. A large stage shape in a bright orange colour sits on the right side, with rows of small dots for the audience below it. A green cross marks the first aid point on the right side of the map. A small entrance gate drawing sits at the bottom left corner.

### E4 - library passage

- Source: `library/festival-and-market-guide.md`
- About: Food street
- Match score: 0.084 (TF-IDF word matching)
- Text: Food street stalls sell festival food from many countries. Carry small coins, because some stalls cannot take cards.

## What could not be determined

No source in this small set covers these parts of the question: **founded**, **year**, **happen**.

Those parts are left unanswered on purpose. A bigger library, more images, or a person who knows would be needed.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds []; expected keywords []; expected could-not-determine terms ['founded', 'year'].
Cited kinds: ['image OCR', 'library passage', 'image description (human-written)', 'library passage']
Uncovered question words: ['founded', 'year', 'happen']

========================================================================
CASE 7/7 - Partly known - workshop seats, instructor unknown - PASS
========================================================================

# Research report - DEEP-RESEARCH-IMAGE-AGENT

**Question:** How many seats are in the lantern workshop, and what is the name of the instructor?

## Answer

Composed only from the quoted evidence below (extractive - no generative model writes this answer):

- "The lantern workshop keeps the class small so the teacher can help every visitor." [E1 - library passage, library/workshop-guide.md]
- "Seats fill quickly, so arrive early on Saturday." [E1 - library passage, library/workshop-guide.md]
- "LANTERN / WORKSHOP / SATURDAY / 14:00 / COMMUNITY / HALL / BRING SCISSORS / 20 SEATS / ONLY" [E2 - image OCR, samples/lantern-workshop-poster.png]
- "Lantern workshop poster for Saturday." [E3 - image description (human-written), samples/images.json -> lantern-workshop-poster.png]
- "A workshop poster with a deep red title band." [E3 - image description (human-written), samples/images.json -> lantern-workshop-poster.png]

## Evidence

### E1 - library passage

- Source: `library/workshop-guide.md`
- About: Seats and the small class
- Match score: 0.256 (TF-IDF word matching)
- Text: The lantern workshop keeps the class small so the teacher can help every visitor. Seats fill quickly, so arrive early on Saturday.

### E2 - image OCR

- Source: `samples/lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday - text read from the image (saved OCR text in samples/images.json (real RapidOCR run, Dec 15, 2026))
- Match score: 0.237 (TF-IDF word matching)
- Text: LANTERN / WORKSHOP / SATURDAY / 14:00 / COMMUNITY / HALL / BRING SCISSORS / 20 SEATS / ONLY

### E3 - image description (human-written)

- Source: `samples/images.json -> lantern-workshop-poster.png`
- About: Lantern workshop poster for Saturday
- Match score: 0.172 (TF-IDF word matching)
- Text: Lantern workshop poster for Saturday. A workshop poster with a deep red title band. Four round paper lantern drawings hang in a row below the title band. Their colours are orange, pink, yellow and green. The writing below the lanterns sits on a cream background.

### E4 - library passage

- Source: `library/workshop-guide.md`
- About: What to bring
- Match score: 0.117 (TF-IDF word matching)
- Text: Bring scissors to the lantern workshop. Paper, glue and string are ready at the community hall, so visitors do not need to bring paper.

## What could not be determined

No source in this small set covers these parts of the question: **name**, **instructor**.

Those parts are left unanswered on purpose. A bigger library, more images, or a person who knows would be needed.

---

*How this report was made, honestly: no vision-language model (VLM) ran. Image evidence is (1) OCR text read from the pictures by RapidOCR and (2) descriptions written by a person in `samples/images.json` - not vision-model output. Library passages were found by TF-IDF word matching. The answer quotes evidence; it does not generate new facts.*

Check: expected kinds ['image OCR']; expected keywords ['20']; expected could-not-determine terms ['instructor'].
Cited kinds: ['library passage', 'image OCR', 'image description (human-written)', 'library passage']
Uncovered question words: ['name', 'instructor']

========================================================================
RESULT: 7/7 passed
