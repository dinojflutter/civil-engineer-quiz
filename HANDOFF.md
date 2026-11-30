# HANDOFF: Civil Engineer (7th Level) Paper I MCQ project

Read this first when continuing in a new chat. It records where the work stands and how to keep going.

## Live

| What | Where |
|---|---|
| Blogger post | https://ioenotes.bikrampparajuli.com.np/2026/11/loksewa-civil-engineer-7th-level-first.html |
| Embed | `app.js?v=1` and `styles.css?v=1`. Bump `v=` only when app.js or styles.css changes. Data updates need no Blogger change. |
| Repository | https://github.com/dinojflutter/civil-engineer-quiz (branch `main`, GitHub Pages from the root) |
| Pages | https://dinojflutter.github.io/civil-engineer-quiz/ |
| Post text | `Desktop/civil-engineer-blogger-post.txt` (title, a 138-character search description, HTML) |

Pushing from this PC works through the Windows credential manager. The user has agreed to pushes that add questions or fix the site during this work.

## The exam (syllabus effective 2080/07/20; secondary sources, not yet checked against the PSC PDF)

Paper I has 100 MCQs at 1 mark each, takes 90 minutes, has a pass mark of 40 and deducts 20% for a wrong answer. It is the same paper for every civil sub-group. See `syllabus/syllabus.json`.

| Part | Units and questions per paper |
|---|---|
| A (50) | A1 General awareness 25 · A2.1 Logical 9 · A2.2 Numerical 8 · A2.3 Spatial 8 |
| B (50) | B1 Structural 5 · B2 Survey 7 · B3 Materials 6 · B4 Concrete 5 · B5 Geotechnical 6 · B6 Management 6 · B7 Estimating 5 · B8 Drawing 4 · B9 Economics 3 · B10 Professional practice 3 |

Hydropower, irrigation, highway and water supply are Paper II (subjective) topics. Do not write Paper I questions on them.

## Pipeline

```
python tools/import_so.py              # Part A from ../section-officer-quiz, filtered to the civil syllabus
python generators/technical.py         # Part B numerical questions (answers computed)
python authoring/technical_batch1.py   # Part B theory, batch 1 (IS codes and basics)
python authoring/technical_batch2.py   # Part B theory, batch 2 (Nepal focus: NBC, PPA, EPA, NEC)
python authoring/technical_batch3.py   # Part B theory, batch 3
python authoring/parta_civil_batch1.py # A1 civil syllabus: Civil Service Act, management, budget, plan
python authoring/parta_civil_batch2.py # A1 civil syllabus, batch 2
python authoring/nec_model_2082.py     # official NEC model questions, shown under Past Papers
python tools/validate.py               # must report 0 errors
python tools/build.py                  # writes data/ (units, 100 mocks, past papers)
git add -A && git commit && git push
```

### Rules the build and import enforce
- **`import_so.py` drops:**
  - world GK such as capitals, world history, currencies, literature, elements and observance days;
  - Constitution articles above 60 (the civil syllabus covers only Parts 1–5 and the Schedules);
  - international organisations other than UN, SAARC and BIMSTEC;
  - "easy" reasoning questions.
- **`build.py`:** every mock contains 10 A1 questions whose id starts with `A1-CIV` (`CIV_PER_PAPER`). `TOPIC_CAP` is 2 per topic per unit.
- **`validate.py`:** blocks duplicates, bad options and unsafe SVG (scripts, links, href, event handlers).

## How to add a batch
1. Copy an `authoring/*_batch*.py` file. Rows have the form `(topic, question, correct, wrong1, wrong2, wrong3, explanation[, format])`.
2. Use the `st()` helper for "Statement I/II" questions (Level 2).
3. Give each batch its own id prefix, for example `B3-T4-`. For civil-syllabus A1 questions the prefix must start with `A1-CIV`.
4. Set `status` to "generated" for questions Claude writes and "reviewed" for official or verified ones.
5. For past or official papers, add `pastPaper: {exam, year}`. They then appear under Past Papers automatically.

## Quality rules (from the user)
- Focus only on the Loksewa Civil Engineer 7th level. Questions must be TOUGH, with plausible trap options.
- The site shows English only and does not display question counts.
- Write in the NEC/PSC style: short conceptual recall, about 20% single-step numericals, Nepal codes and acts (NBC numbers, NRS 2070, NEC Act, PPA 2063, EPA 2076, Labour Act 2074), construction practice in Nepal, and ethics scenarios.
- Include only facts you are sure of. Leave out uncertain numbers such as thresholds, fines and recent amendments.
- Copy real past questions whenever you find them; the user approved this. Check every answer, skip ambiguous items, and label the source honestly ("NEC Model", not "PSC", unless it really is PSC).
- Do not copy coaching-company compilations wholesale (for example PANA Academy). Use them only to judge style.

## Sources checked
- **NEC official model paper:** https://nec.gov.np/uploads/Model%20Question%20Registration/1763714760394_Model%20question%20of%20Civil%20Engineerin.pdf. 35 questions were added.
- **Real PSC civil past papers online are Paper II only:** https://arunpanthi.com.np/Psc-preparation/Past-question/
- No public PSC Paper I MCQ papers have been found. Ask the user for photos of question booklets.

## Next work
1. Keep adding Nepal-focused theory batches to the weakest units: B10, B8, B3, B4, B6, then B7, B5, B1 and B2.
2. Add more `A1-CIV` batches: civil service rules, public management, budgeting, the 16th Plan, and current affairs with an `asOf` date.
3. Add harder numerical-reasoning templates (A2.2). Easy ones were removed.
4. Add real PSC Paper I papers if the user supplies them (`pastPaper: {exam: "PSC Civil Engineer", year: "20xx"}`).
5. Optionally create topic pages per unit in Blogger (`data-unit="B2"`).
