# Register Cleaner

A Python script that cleans and validates a messy document deliverables register (similar to a MIDP), then produces a clean register, a data-issues report and an overdue list.

Built to practise data cleaning with **pandas** and version control with **Git/GitHub**.

> The sample data in `data/` is synthetic and created for practice only.

## What it does

| Step | Action |
|---|---|
| 1 | Loads the register and summarises missing values and column types |
| 2 | Removes fully blank rows |
| 3 | Strips stray spaces from all text |
| 4 | Standardises Status, Owner, Revision and Suitability (e.g. `APPROVED` → `Approved`, `P1` → `P01`) |
| 5 | Fixes document numbers (case, `_` → `-`, zero-padding) and validates them against the naming convention |
| 6 | Converts mixed-format dates and text numbers into proper types |
| 7 | Removes duplicate rows and flags repeated document numbers |
| 8 | Flags missing owners/statuses, overdue and late-submitted documents |
| 9 | Saves the outputs as CSV files |

## Outputs

Saved to the `output/` folder (not tracked in Git):

| File | Contents |
|---|---|
| `clean_register.csv` | The full cleaned register with flag columns |
| `issues.csv` | Rows with data-quality problems (invalid document number, missing owner/status, duplicate document number) |
| `overdue.csv` | Documents past their due date that are not Approved or Superseded |

## Project structure

```
register-cleaner/
├── data/
│   └── deliverables_register_messy.csv
├── output/              # created when the script runs
├── clean.py
├── requirements.txt
└── README.md
```

## How to run

```bash
git clone https://github.com/adamhs2812/register-cleaner.git
cd register-cleaner
python -m venv .venv
.venv\Scripts\activate        # Windows PowerShell
pip install -r requirements.txt
python clean.py
```

## Assumptions

- Dates are read day-first (UK format); unambiguous US-style dates are still parsed correctly.
- Documents with a blank status are treated as not complete, so they can be flagged as overdue.
- Non-numeric comment counts (e.g. `TBC`, `n/a`) are treated as blank.
- `J. Okafor` and `James Okafor` are treated as the same person.

## Tech

Python · pandas · Git · GitHub

## Possible improvements

- Split the script into reusable functions
- Validate owners against a master staff list
- Load the clean register into a Power BI dashboard
