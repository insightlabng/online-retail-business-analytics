
# Contributing Guidelines

Thank you for your interest in contributing to the Online Retail Business Performance and Customer Analytics project.

This document explains how to contribute changes while maintaining code quality, reproducibility, and consistency with the project's development workflow.

## 1. Project Overview

This project applies the CRISP-DM methodology to analyse an online retail business dataset. Contributions may cover:

- Business understanding and analytical objectives
- Data understanding and exploration
- Data preparation and quality assessment
- Exploratory data analysis and statistical analysis
- Customer and business performance analytics
- Visualisation and reporting
- Testing, automation, and documentation

## 2. Getting Started

### Prerequisites

- Git
- Python 3.11
- Jupyter Notebook or JupyterLab
- Access to the project dataset

### Set Up the Development Environment

Clone the repository:

```bash
git clone https://github.com/insightlabng/online-retail-business-analytics.git
cd online-retail-business-analytics
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the automated tests:

```bash
make test
```

## 3. Branching Strategy

The project uses the following branch structure:

| Branch | Purpose |
|---|---|
| `main` | Stable and reviewed releases |
| `develop` | Integration branch for approved changes |
| `feature/*` | New features, analytical capabilities, and enhancements |
| `fix/*` | Bug fixes and corrections |

### Contribution Workflow

1. Start from the latest `develop` branch.
2. Create an appropriately named feature or fix branch.
3. Make and test your changes.
4. Commit using the project's Conventional Commit convention.
5. Push your branch to GitHub.
6. Open a Pull Request targeting `develop`.
7. Address review feedback.
8. Merge only after the required approval and automated checks pass.

Example:

```bash
git switch develop
git pull --ff-only origin develop
git switch -c feature/customer-segmentation
```

For bug fixes:

```bash
git switch -c fix/data-validation
```

## 4. Commit Message Convention

Use Conventional Commits:

```text
<type>(optional-scope): <description>
```

Common commit types include:

| Type | Purpose |
|---|---|
| `feat` | Introduces a feature |
| `fix` | Corrects a bug |
| `docs` | Documentation changes |
| `test` | Adds or modifies tests |
| `refactor` | Code restructuring without changing intended behaviour |
| `chore` | Maintenance tasks |
| `ci` | Continuous integration changes |
| `perf` | Performance improvements |
| `style` | Formatting changes |
| `build` | Build or dependency changes |

Examples:

```bash
git commit -m "feat: add customer segmentation analysis"
git commit -m "fix: correct invalid invoice date handling"
git commit -m "docs: update project methodology"
```

Keep commit descriptions concise and meaningful.

## 5. Code and Notebook Standards

Contributions should:

- Use clear, descriptive variable and function names.
- Avoid unnecessary duplication.
- Include comments where they improve understanding.
- Keep notebooks organised into meaningful sections.
- Explain analytical decisions and interpretations.
- Ensure that code and notebook outputs are reproducible.
- Avoid committing temporary files, unnecessary generated files, or local environment configurations.

For notebooks:

- Use Markdown cells to explain objectives and analytical reasoning.
- Keep code cells focused on specific tasks.
- Label charts and tables clearly.
- Interpret important results rather than presenting outputs without explanation.

## 6. Data Quality and Analytical Standards

Where applicable, contributions should:

- Validate data types and structures.
- Check missing values and duplicates.
- Investigate invalid or inconsistent records.
- Document data-cleaning decisions.
- Preserve the distinction between raw and processed data.
- Explain assumptions and limitations.
- Ensure analytical conclusions are supported by evidence.

Do not silently remove records or alter source data without documenting the reason.

## 7. Testing and Validation

Before submitting a Pull Request:

```bash
make test
```

Also perform relevant manual checks.

Depending on the contribution, validate:

- Data-processing logic
- Data-quality rules
- Analytical calculations
- Visualisation outputs
- Notebook execution
- Documentation accuracy

All required automated checks must pass before merging.

## 8. Pull Request Requirements

Every Pull Request should:

- Explain the purpose of the changes.
- Link related issues where applicable.
- Describe the files and project areas affected.
- Document testing and validation performed.
- Identify the relevant CRISP-DM phase where applicable.
- Include screenshots or visual evidence when useful.

Use the repository's Pull Request template.

Pull Requests must target `develop`, except where a release-specific workflow explicitly requires another target.

## 9. Data, Privacy, and Security

Contributors must:

- Never commit passwords, API keys, tokens, or other secrets.
- Avoid including personally identifiable information in examples or reports.
- Respect the dataset's licensing and attribution requirements.
- Avoid publishing restricted or confidential information.
- Keep local environment files and sensitive credentials out of version control.

## 10. Documentation

Update relevant documentation whenever a contribution changes:

- Project structure
- Installation instructions
- Dependencies
- Analytical methodology
- Data-quality procedures
- Testing procedures
- Outputs or interpretation

Documentation should be understandable to another analyst who has not participated in the work.

## 11. Questions and Issue Reporting

Use GitHub Issues to:

- Report bugs.
- Propose features.
- Track project tasks.
- Discuss improvements.

Choose the appropriate issue template when creating an issue.

## 12. Review and Acceptance

A contribution may be merged when:

- It satisfies the stated requirements.
- Its implementation has been reviewed.
- Required automated tests pass.
- Relevant documentation is available.
- Required approvals have been obtained.

The maintainers reserve the right to request revisions before accepting a contribution.

Thank you for helping improve this project.
