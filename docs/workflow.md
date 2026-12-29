# Repository Workflow

## Workflow Diagram

```mermaid
flowchart TD
    A[Supplied practice data] --> B[Feature branch]
    B --> C[Create Pull Request]
    C --> D[GitHub Actions validation]
    D --> E{Validation passed?}
    E -->|No| F[Fix changes on feature branch]
    F --> D
    E -->|Yes| G[Reviewer approval]
    G --> H[Protected main branch]
    H --> I[Create version tag]
    I --> J[Review release]
    J --> K[Simulated release output]
```

## Workflow Explanation

1. The supplied practice data is stored in the data folder.
2. Changes are made on a feature branch.
3. A Pull Request is opened into the main branch.
4. GitHub Actions runs the validation script.
5. If validation fails, the changes are corrected on the feature branch.
6. If validation passes, the Pull Request can be reviewed.
7. After the required approval and checks, changes can be merged into main.
8. A version tag identifies a release candidate.
9. The release is reviewed and documented as a simulation.

## Input to Output

The original practice CSV is read by the validation script.
The script checks the fields and reports PASS or FAIL.
Validation results and screenshots are stored in the evidence folder.

## Protection

The intended main branch protection requires Pull Requests and successful
validation checks. Release tags should be protected against unauthorized
changes where repository settings support this.