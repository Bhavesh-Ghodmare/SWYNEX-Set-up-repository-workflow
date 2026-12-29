# SWYNEX Task 1 - Set up Repository Workflow

## 1. Project Overview

This project demonstrates a simulated DevOps repository workflow using
GitHub, Python and GitHub Actions.

The goal is to validate fictional practice data, review changes through
Pull Requests and define a protected path for releases.

## 2. Project Files

- `data/practice-data.csv` - Supplied practice data
- `data/mock-input.json` - Supplied JSON input
- `data/data-dictionary.csv` - Description of the input fields
- `scripts/validate.py` - CSV validation script
- `validation/validation-template.csv` - Validation results
- `validation/empty-input.csv` - Synthetic empty input case
- `validation/invalid-input.csv` - Synthetic invalid input case
- `evidence/` - Validation screenshots
- `docs/workflow.md` - Workflow diagram and explanation
- `.github/workflows/validate.yml` - GitHub Actions workflow

## 3. Workflow

The intended workflow is

1. Create a feature branch.
2. Make changes and commit them.
3. Open a Pull Request into main.
4. Run automated validation.
5. Review the changes after validation passes.
6. Merge approved changes into protected main.
7. Create a version tag and review the simulated release.

See the [workflow diagram](docs/workflow.md).

## 4. Validation Rules

The Python script checks the following

- The CSV contains the expected headers.
- Required fields contain values.
- Run IDs are unique.
- Duration values are numeric and non-negative.
- The input contains at least one data row.

## 5. Validation Results

| Case | Expected behavior | Evidence |
| --- | --- | --- |
| T01 Normal input | Validation passes | [T01](evidence/T01-normal.png) |
| T02 Empty input | Validation rejects empty input | [T02](evidence/T02-empty.png) |
| T03 Invalid input | Validation rejects duplicate IDs and negative duration | [T03](evidence/T03-invalid.png) |

The detailed results are recorded in
[validation-template.csv](validation/validation-template.csv).

## 6. Setup

Requirements

- Python 3
- Git
- A local copy of this repository

Open the repository folder in VS Code.

Open Terminal > New Terminal.

Run the normal input validation

```powershell
python scripts/validate.py --input data/practice-data.csv
```

Run the empty input validation

```powershell
python scripts/validate.py --input validation/empty-input.csv
```

Run the invalid input validation

```powershell
python scripts/validate.py --input validation/invalid-input.csv
```

The last two commands should report FAIL because their inputs are invalid.

## 7. Branch and Release Protection

The intended protection for main requires a Pull Request and a
successful validation check before merging.

Configure these rules in the GitHub repository settings.

A version tag such as `v1.0.0` identifies the simulated release.
Release review and tag protection should be configured in GitHub
where available.

## 8. Assumptions

- All supplied data is fictional practice data.
- Run IDs are preserved as text.
- The data dictionary does not specify a fixed list of valid stages or statuses.
- The additional invalid inputs are synthetic examples created for validation.

## 9. Limitations

This project demonstrates a simulated delivery workflow.

The validation script checks CSV input. The JSON file is retained as a
supplied reference input.

Branch protection depends on the repository settings.
No production deployment is included.
## GitHub Actions Validation
https://github.com/Bhavesh-Ghodmare/SWYNEX-Set-up-repository-workflow/actions/runs/52536675783
## Simulated Release

Version: v1.0.0

The release workflow validates the practice data and creates a
downloadable release artifact.

Release run
https://github.com/Bhavesh-Ghodmare/SWYNEX-Set-up-repository-workflow/actions/runs/52563758692/job/162637509279