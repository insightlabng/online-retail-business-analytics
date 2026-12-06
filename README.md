# Online Retail Business Performance and Customer Analytics

## 1. Project Overview

This project examines historical online retail transaction data to develop an evidence-based understanding of business performance and customer purchasing behaviour.

It follows an industrial data analytics workflow structured around the **CRISP-DM (Cross-Industry Standard Process for Data Mining)** methodology. The project goes through the stages of a real-world analytics engagement, from project initiation and business understanding to data preparation, analysis, evaluation, reporting and handover.

The project is designed to be a reproducible data analytics exercise. Each stage produces documented outputs, decisions, registers and analytical artefacts.

## 2. Business Scenario

A simulated online retail business seeks to improve its understanding of historical business performance and customer purchasing behaviour.

Management requires a consolidated assessment of relevant business indicators to support decisions concerning:

- Sales performance and trends.
- Transaction frequency and purchasing patterns.
- Product sales contribution.
- Customer purchasing behaviour and repeat purchases.
- Product and customer segments, where supported by the available data.
- Marketing and sales planning.

The organisation and management scenario are simulated for demonstration purposes. They do not represent a verified client engagement.

## 3. Business Problem

The simulated business lacks a consolidated, evidence-based assessment of its historical transaction performance and customer purchasing activities.

This information gap may make it difficult for management to make informed decisions concerning marketing campaigns, product promotion, customer retention and sales planning.

The project will investigate the available historical transaction data to establish which business questions can be answered and provide reliable insights to support management decision-making.

## 4. Project Aim

To analyse historical online retail transaction data in order to develop an evidence-based understanding of business performance and customer purchasing behaviour, providing insights to support better-informed management decisions.

## 5. Project Objectives

The project will seek to:

1. Understand the business scenario and translate management needs into analytical questions.
2. Acquire and examine the available online retail transaction data.
3. Assess the dataset's structure, completeness, validity, consistency and suitability for the proposed analysis.
4. Prepare the data using documented and reproducible procedures.
5. Analyse historical sales performance, transaction patterns and product contribution.
6. Examine customer purchasing behaviour and repeat-purchase patterns, subject to data suitability.
7. Validate analytical outputs and assess whether the findings adequately address the business questions.
8. Communicate findings and recommendations through appropriate reports and visualisations.
9. Produce reproducible project documentation and handover materials.

## 6. Dataset

**Dataset:** UCI Online Retail

**Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)

**Expected local filename:** `Online_Retail.xlsx`

**Expected location:** `data/raw/Online_Retail.xlsx`

The dataset will be acquired from its original source and preserved in its raw form.

Its actual structure, coverage, quality characteristics and analytical suitability will be established during the Data Acquisition and Understanding stage. No assumptions about these properties should be treated as verified findings before that assessment.

### 6.1 Dataset Attribution and Licence

The Online Retail dataset is provided through the UCI Machine Learning Repository.

**Dataset citation:**

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33

**Dataset licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).

The dataset may be shared and adapted under the terms of this licence, provided appropriate attribution is given.

**Licence information:** https://creativecommons.org/licenses/by/4.0/

**Attribution and redistribution policy:**

- Acknowledge the original dataset creator and UCI Machine Learning Repository in project documentation and reports.
- Preserve the dataset's source information and provenance records.
- Do not present the original dataset as an independently created dataset.
- Clearly identify any modifications, transformations or derived datasets.
- Do not include the downloaded raw dataset in this GitHub repository. Users should obtain it from the official UCI source.

## 7. Methodology

The project uses CRISP-DM as its methodological foundation and organises the work into nine operational stages:

| Stage | Description |
|---|---|
| 01 | Project Initiation |
| 02 | Business Understanding |
| 03 | Data Acquisition and Understanding |
| 04 | Data Quality and Preparation |
| 05 | Exploratory and Diagnostic Analysis |
| 06 | Advanced and Focused Analysis |
| 07 | Evaluation and Validation |
| 08 | Reporting and Communication |
| 09 | Deployment, Handover and Close-out |

Each stage has defined activities, documentation requirements, registers and review checkpoints.

Progression between stages is subject to appropriate reviews and acceptance of required outputs. The project also maintains traceability between business questions, data preparation decisions, analytical procedures, findings and recommendations.

CRISP-DM defines six canonical phases: Business Understanding, Data Understanding, Data Preparation, Modelling, Evaluation and Deployment. The nine stages presented in this project are an operational decomposition designed to provide more detailed project management, documentation, governance and review checkpoints. They do not represent nine additional canonical CRISP-DM phases.

## 8. Repository Structure

```text
online-retail-business-analytics/
│
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── feature_request.yaml
│   │   ├── bug_report.yaml
│   │   ├── project_task.yaml
│   │   └── config.yaml
│   │
│   ├── workflows/
│   │   └── tests.yaml
│   │
│   ├── CODEOWNERS
│   └── pull_request_template.md
│
├── 01_Project_Initiation/
│   ├── documentation/
│   │   ├── Project_Charter_v1.0.docx
│   │   ├── Stakeholder_Register_and_RACI_v1.0.docx
│   │   ├── Scope_Statement_and_Deliverable_Register_v1.0.docx
│   │   └── One_Week_Project_Plan_and_Milestone_Tracker_v1.0.docx
│   │
│   └── registers/
│
├── 02_Business_Understanding/
│   ├── documentation/
│   └── registers/
│
├── 03_Data_Acquisition_and_Understanding/
│   ├── documentation/
│   ├── notebooks/
│   └── registers/
│
├── 04_Data_Quality_and_Preparation/
│   ├── documentation/
│   ├── notebooks/
│   └── registers/
│
├── 05_Exploratory_and_Diagnostic_Analysis/
│   ├── findings/
│   ├── notebooks/
│   └── visualisations/
│
├── 06_Advanced_and_Focused_Analysis/
│   ├── findings/
│   ├── notebooks/
│   └── visualisations/
│
├── 07_Evaluation_and_Validation/
│   ├── documentation/
│   ├── notebooks/
│   └── validation_results/
│
├── 08_Reporting_and_Communication/
│   ├── presentations/
│   ├── reports/
│   └── visualisations/
│
├── 09_Deployment_Handover_and_Closeout/
│   └── documentation/
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── working/
│
├── docs/
│   ├── 1. Online_Retail_Industrial_Data_Analytics_Workflow.docx
│   ├── 2. Online_Retail_Stage_and_Subworkflow_Manual.docx
│   ├── 3. Guided_Project_Charter_Workbook_Online_Retail.docx
│   │
│   └── original_copies/
│
├── logs/
│
├── outputs/
│   ├── figures/
│   ├── profiling/
│   ├── quality_reports/
│   ├── reports/
│   └── tables/
│
├── registers/
│
├── scripts/
│
├── src/
│   ├── __init__.py
│   └── configuration.py
│
├── tests/
│   └── test_configuration.py
│
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── Makefile
├── pytest.ini
├── README.md
└── requirements.txt
```

### Directory responsibilities

The repository follows a structured, stage-based approach to managing the analytics project.

- **01_Project_Initiation/:** Contains project initiation documentation, approvals, project charter and initiation registers.
- **02_Business_Understanding/:** Stores business understanding documentation, analytical requirements and related registers.
- **03_Data_Acquisition_and_Understanding/:** Contains data acquisition records, dataset exploration notebooks, source documentation and data understanding registers.
- **04_Data_Quality_and_Preparation/:** Stores data quality assessment documentation, preparation notebooks, quality rules, issue records and preparation registers.
- **05_Exploratory_and_Diagnostic_Analysis/:** Contains exploratory analysis notebooks, analytical findings and visualisations.
- **06_Advanced_and_Focused_Analysis/:** Stores focused analytical investigations, advanced analysis notebooks, findings and visualisations.
- **07_Evaluation_and_Validation/:** Contains evaluation documentation, validation notebooks and validation results.
- **08_Reporting_and_Communication/:** Stores analytical reports, presentations and communication visualisations.
- **09_Deployment_Handover_and_Closeout/:** Contains deployment documentation, handover materials and project close-out records.
- **.github/:** Contains GitHub Actions workflows, issue templates, pull request templates and repository ownership rules.
- **config/:** Holds project configuration files, including `config.yaml`.
- **data/:** Organises raw, interim, processed and working datasets. Dataset files are excluded from Git by default.
- **docs/:** Stores project-wide reference manuals, workflow documents, guided workbooks and original documentation copies.
- **outputs/:** Holds generated figures, profiling results, quality reports, analytical reports and tables.
- **registers/:** Contains project-wide registers that support tracking, governance and traceability.
- **scripts/:** Holds reusable scripts for project automation and execution.
- **src/:** Contains reusable Python modules and application logic.
- **tests/:** Contains automated tests for project functionality.
- **logs/:** Holds execution logs and diagnostic records.

## 9. Technology and Tools

The project uses the following technologies and tools:

| Technology | Purpose |
|---|---|
| Python 3.11.2 | Primary programming language |
| JupyterLab and Jupyter Notebooks | Interactive analysis and documentation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualisation |
| Seaborn | Statistical data visualisation |
| OpenPyXL | Excel workbook handling |
| PyYAML | Project configuration management |
| Requests | HTTP requests and data acquisition where required |
| Pytest | Automated testing |
| Git and GitHub | Version control and project collaboration |

The definitive package dependencies and tested versions are maintained in `requirements.txt`.

The project uses reusable Python modules, structured configuration and automated tests to support maintainability, reproducibility and software quality.

## 10. Environment Setup

### 10.1 Clone the repository

```bash
git clone https://github.com/insightlabng/online-retail-business-analytics.git
cd online-retail-business-analytics
```

### 10.2 Create a virtual environment

```bash
python3 -m venv .venv
```

### 10.3 Activate the environment

On Linux:

```bash
source .venv/bin/activate
```

### 10.4 Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 10.5 Install project dependencies

```bash
pip install -r requirements.txt
```

### 10.6 Register the Jupyter kernel

```bash
python -m ipykernel install --user \
  --name online-retail-analysis \
  --display-name "Python (Online Retail Analysis)"
```

If `ipykernel` is not installed, install it in the virtual environment:

```bash
pip install ipykernel
```
### 10.7 Run Automated Tests

The project includes automated tests to verify the correctness of its reusable Python modules and configuration functionality.

Run the complete test suite from the project root:

```bash
make test
```
Alternatively, run pytest directly:

```bash
python -m pytest tests/ -v
```

All tests should pass before changes are committed to the repository.

### 10.8 Check Dependency Consistency

The project provides two ways to check for broken or incompatible installed dependencies.

Using the Makefile:

```bash
make check
```
Alternatively, run pip directly:

```bash
python -m pip check
```

## 11. Dataset Acquisition

Download the Online Retail dataset from the official UCI source:

https://archive.ics.uci.edu/dataset/352/online+retail

Place the downloaded Excel file in:

```text
data/raw/Online_Retail.xlsx
```

The original dataset must remain unchanged. All cleaning, transformation and preparation activities should be performed on working copies or derived datasets.

The acquisition process, source information, file details and verification results should be recorded in the appropriate project registers.

## 12. Execution Workflow

The project should be executed in the order of the nine numbered stages.

The analyst is expected to:

1. Review the requirements and documentation for the current stage.
2. Complete the required activities and analytical tasks.
3. Record relevant decisions, assumptions, issues and limitations.
4. Save notebooks and outputs in their designated directories.
5. Perform the required quality checks.
6. Submit stage deliverables for review.
7. Proceed to the next stage only after the relevant review and acceptance requirements have been satisfied.

Jupyter notebooks should be organised logically and should contain explanations, code, outputs and interpretations.

## 13. Data Governance and Reproducibility

The following principles apply throughout the project:

- Preserve original raw data.
- Do not overwrite existing outputs without authorisation.
- Document data cleaning and transformation decisions.
- Maintain traceability between source data and analytical findings.
- Record assumptions, limitations and unresolved issues.
- Validate important analytical outputs.
- Keep sensitive information and local environment files out of version control.
- Use version control to track changes to project code and documentation.
- Ensure that notebooks can be rerun using the documented environment and available data.

Raw, interim and processed datasets are excluded from Git version control by default. They should be obtained or regenerated using the documented project procedures.

## 14. Important Analytical Limitations

The availability of particular analytical outputs depends on the actual contents and quality of the acquired dataset.

For example:

- Revenue analysis does not, by itself, establish profitability.
- Profit and loss analysis requires suitable product cost or cost-of-goods-sold information.
- Low sales contribution does not automatically mean a product is financially loss-making.
- Historical repeat purchases can describe observed purchasing patterns but cannot independently establish the reasons for customer behaviour.
- Customer retention conclusions must account for the observation period and the limitations of the available data.

All findings and recommendations must be supported by evidence and clearly state relevant limitations.


## 15. Project Status

**Current stage:** Stage 1 – Project Initiation and Governance.

**Current sub-workflow:** Sub-workflow 1.5 – Workspace and Repository Setup.

The project has established its repository structure, development environment, configuration management, automated testing and GitHub collaboration workflow.

The following Stage 1 governance documents have been reviewed and approved:

- Project Charter
- Stakeholder Register and RACI
- Scope Statement and Deliverable Register
- One-Week Project Plan and Milestone Tracker

Workspace and repository verification is nearing completion. The remaining Stage 1 activities, including risk, assumption and decision control, will be completed before the project proceeds to Business Understanding.

Project progression remains subject to the documented review and approval checkpoints.

## 16. Project Governance

### 16.1 Project Identification

- **Project:** Online Retail Business Performance and Customer Analytics
- **Project ID:** OR-BPCA-001 (provisional; subject to confirmation in the project register)
- **Project Owner:** Njoku Okechukwu
- **Approval Authority:** Njoku Okechukwu
- **Analyst:** Njoku Okechukwu – Data Analyst
- **Methodology:** CRISP-DM
- **Project Version:** 1.0.0
- **Python Version:** 3.11.2

### 16.2 Governance and Responsibilities

The project operates under a documented governance structure designed to maintain accountability, traceability, quality assurance and controlled progression between project stages.

- **Project Owner:** Provides overall project direction, ensures alignment with the approved project objectives and oversees project execution.
- **Approval Authority:** Reviews and approves formal project deliverables and stage-gate progression.
- **Analyst:** Executes the analytical activities, maintains project documentation, records decisions and assumptions, and ensures that analytical outputs are reproducible.
- **Human Technical Reviewer:** Provides independent technical review of relevant project deliverables and analytical outputs. The appointment of the reviewer is pending.

### 16.3 Review and Approval

Project deliverables are subject to the review and approval requirements defined in the project governance documentation.

Formal approval authority rests with the designated Approval Authority. Technical review and project approval are distinct responsibilities.

The project owner and analyst do not treat automated tests or AI-assisted feedback as substitutes for independent human technical review where such review is required.

## 17. Git Workflow and Commit Message Convention

### 17.1 Branching Strategy

The project uses a structured Git branching strategy to support controlled development, integration, testing, and release management.

| Branch | Purpose |
|---|---|
| `main` | Stable, reviewed, portfolio-ready project version |
| `develop` | Integration branch for ongoing development |
| `feature/*` | Development of new features and analytical capabilities |
| `fix/*` | Correction of identified errors and defects |

Feature and fix branches should be created from `develop`. Completed changes are submitted through pull requests targeting `develop`.

Once the integrated project has been reviewed and tested, `develop` is merged into `main` through a pull request.

The `main` and `develop` branches are protected by GitHub branch protection rules. Pull requests and successful automated test checks are required before merging.

### 17.2 Commit Message Standard

This project follows the **Conventional Commits** specification to maintain a consistent, readable, and traceable project history.

Commit messages should follow this format:

`<type>(optional-scope): <description>`

The description should be concise, written in the imperative mood, and clearly communicate the change introduced.

### 17.3 Accepted Commit Types

| Type | Purpose | Example |
|---|---|---|
| `feat` | Introduces a new feature or capability | `feat: add customer segmentation analysis` |
| `fix` | Corrects an error or defect | `fix: handle missing customer identifiers` |
| `docs` | Adds or updates documentation | `docs: update project methodology` |
| `test` | Adds or modifies automated tests | `test: add data validation tests` |
| `refactor` | Improves code structure without changing intended behaviour | `refactor: simplify data cleaning functions` |
| `chore` | Routine maintenance and configuration | `chore: update project dependencies` |
| `ci` | Changes continuous integration workflows | `ci: configure automated test workflow` |
| `perf` | Improves performance | `perf: optimise data transformation` |
| `style` | Makes formatting changes without changing functionality | `style: standardise Python formatting` |
| `build` | Changes build or dependency configuration | `build: update package configuration` |

### 17.4 Commit Message Examples

Good commit messages:

- `feat: implement transactional data cleaning`
- `feat(eda): analyse monthly revenue trends`
- `fix: correct date parsing for invoice records`
- `docs: document data quality assessment rules`
- `test: add tests for configuration validation`
- `ci: extend automated testing to feature branches`

Avoid vague messages such as:

- `updates`
- `changes`
- `final work`
- `fixed things`
- `new files`

### 17.5 Commit and Pull Request Guidelines

1. Work on the appropriate feature or fix branch.
2. Make small, logically related commits.
3. Use descriptive Conventional Commit messages.
4. Run relevant tests before submitting a pull request.
5. Provide a clear explanation of the changes in the pull request.
6. Merge completed feature branches into `develop` after the required checks pass.
7. Merge reviewed and tested releases from `develop` into `main` through pull requests.

This workflow supports traceability, reproducibility, collaboration, and controlled project development.
---

*This repository is maintained as a reproducible, documentation-driven data analytics project.*

