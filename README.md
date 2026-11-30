# Civil Engineer (7th Level) Paper I – MCQ Practice

Online practice for Lok Sewa Aayog **Engineer, Nepal Engineering Service, Civil Group (7th level, Gazetted Third Class), Paper I**. It is the same system as the Section Officer quiz:
- The question bank lives in this repository.
- GitHub Pages serves it free.
- A Blogger page runs the quiz.

## The exam this follows

The syllabus is effective from 2080/07/20. The details below come from secondary sources and still need checking against the psc.gov.np PDF.

Paper I is the same for all civil sub-groups: General, Highway, Hydropower, Irrigation, Sanitary and Airport.

- 100 MCQs × 1 mark, 90 minutes
- pass mark 40
- −20% for each wrong answer
- no calculator

| Part | Units and questions per paper |
|---|---|
| A General (50) | A1 General awareness and contemporary issues 25 · A2.1 Logical reasoning 9 · A2.2 Numerical reasoning 8 · A2.3 Spatial reasoning 8 |
| B Technical (50) | B1 Structural 5 · B2 Survey 7 · B3 Materials 6 · B4 Concrete 5 · B5 Geotechnical 6 · B6 Construction management 6 · B7 Estimating and valuation 5 · B8 Drawing 4 · B9 Engineering economics 3 · B10 Professional practice 3 |

Paper II is subjective (4 × 5 + 8 × 10 marks), so it is not part of this quiz. The full syllabus, as data, is in [syllabus/syllabus.json](syllabus/syllabus.json).

## Where the questions come from

| Folder | What it holds | How it is made |
|---|---|---|
| `content/imported/` | Part A: general awareness and reasoning | Copied from the Section Officer bank by `python tools/import_so.py` |
| `content/generated/B*.json` | Part B numerical questions | `python generators/technical.py`. The script computes every answer, and wrong options come from typical mistakes. |
| `content/authored/` | Part B theory questions | `python authoring/technical_batch1.py` (later batches follow the same pattern) |

## Workflow

```
python tools/import_so.py            # refresh Part A from ../section-officer-quiz
python generators/technical.py       # numerical Part B
python authoring/technical_batch1.py # theory Part B (one script per batch)
python tools/validate.py             # any error blocks publishing
python tools/build.py                # writes data/: units, 100 mocks, past papers
```

To try it locally, open `test-page.html` through a local server:

```
python -m http.server
```

Then go to http://localhost:8000/test-page.html.

Pushing to `main` runs the GitHub Action, which validates and rebuilds `data/`.

### Past papers and CSV questions

Use `authoring/templates/questions-template.csv` and import it:

```
python tools/import_csv.py file.csv
```

- Set `past_exam`, for example `PSC Civil Engineer 7th`, and `past_year`, for example `2081`. The paper then appears under **Past Papers**.
- Old Preeti-font PDFs can be converted to Unicode with `tools/preeti2unicode.py`.

## Blogger embed

```html
<div id="civil-engineer-quiz"></div>
<link rel="stylesheet" href="https://dinojflutter.github.io/civil-engineer-quiz/styles.css?v=1">
<script src="https://dinojflutter.github.io/civil-engineer-quiz/app.js?v=1"></script>
```

- **Topic page for one unit:** add `data-unit="B2"` to the script tag, here for Survey.
- **Open on the mock list:** add `data-mode="mock"`.
- **After updating `app.js`:** bump `v=` so browsers fetch the new version.

## Security

- Only the repository owner and invited collaborators can change the questions or the page.
- Visitors' answers and scores stay in their own browser (localStorage) and are never sent anywhere.
- Question text is HTML-escaped. Figure SVGs are checked by `tools/validate.py`, which blocks scripts, links and event handlers.

Independent learning resource. Not affiliated with the Public Service Commission of Nepal.
