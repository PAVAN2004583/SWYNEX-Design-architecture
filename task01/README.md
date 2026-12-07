# Task 01 - Design architecture (Cloud Computing Internship)

Author: Pawan Bhagwan Patil, Roll No. 47, Div A, KK Wagh College

## Purpose
Draw a test architecture for a simulated demo web deployment, showing identity, storage and network boundaries. All data is fictional practice data (synthetic).

## Files
| Path | What it is |
|---|---|
| input/practice-data.csv, data-dictionary.csv | Original inputs, unchanged |
| work/practice-data-working.csv | Working copy: original 5 columns + computed `total_cost` |
| output/architecture-diagram.png | The architecture diagram (deliverable) |
| validate.py | Script that checks the CSV against the constraints below |
| validation/validation-template.csv | 3 test cases: expected, observed, evidence |
| validation/logs/, validation/test_inputs/ | Real run logs and the CSVs used for each test |

## Tools
draw.io (diagram), Python 3 standard library (validation), Excel or any text editor (viewing CSVs).

## Workflow (original -> output)
1. Copied the original files to `input/` and never edited them.
2. Made `work/practice-data-working.csv` and added one column, `total_cost = requests x unit_cost`. No values were changed, filled or removed.
3. Recorded assumptions (below) before running tests.
4. Ran `validate.py` on three inputs and saved the logs.
5. Drew the diagram from the data: 3 components (storage 10 records, network 7, compute 7) and 2 environments (local 11, preview 13).

## Assumptions
- The data has 24 rows and 5 fields. It has no missing values.
- `unit_cost` has no stated currency or unit (the dictionary only says "fictional practice value"). `total_cost` is therefore unitless.
- The data has no identity component. The identity boundary (admin, developer, read-only roles) is a **synthetic addition** made for this task.
- Constraints used:
  - `component` is one of storage, network, compute
  - `environment` is one of local, preview
  - `requests` >= 0
  - `storage_gb` >= 0
  - `unit_cost` > 0
  - no empty fields

## How to reproduce
```
python3 validate.py validation/test_inputs/t01_normal.csv
python3 validate.py validation/test_inputs/t02_empty.csv
python3 validate.py validation/test_inputs/t03_violation.csv
```
Expected: T01 passes (exit 0); T02 and T03 are rejected (exit 1). The logs in `validation/logs/` are the output of these commands.

## Validation summary
| ID | Case | Result |
|---|---|---|
| T01 | Normal input | Pass - 24 rows valid |
| T02 | Empty input | Pass - rejected with a clear error |
| T03 | Constraint violation | Pass - bad row rejected (2 problems) |

## Limitations
- Costs have no unit, and the identity layer is an assumption, not data.
- The diagram is a simplified model (no real cloud account was used or accessed).
- The validator checks the CSV structure and constraints only; it does not simulate a deployment.
- No passwords, keys or real personal data are included.
