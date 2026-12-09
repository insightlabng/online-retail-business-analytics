
"""
Register Validation Tests
=========================

Project:
    Online Retail Business Performance and Customer Analytics

Purpose:
    Test the reusable validation functions used by the
    project governance register validation system.
"""

import pytest
import yaml
from src.register_validation import (
    create_finding,
    summarise_findings,
    validate_identifier,
    validate_iso_date,
    calculate_risk_score,
    classify_risk_score,
    load_methodology,
    validate_required_fields,
    load_csv_register,
    validate_risk_register,
)


# ---------------------------------------------------------------------
# 1. VALIDATION FINDING TESTS
# ---------------------------------------------------------------------

def make_valid_risk_record(**overrides):
    """
    Return a valid risk-register record for testing.

    Individual tests can override specific fields without
    rebuilding the entire record.
    """

    record = {
        "risk_id": "RSK-999",
        "date_raised": "2026-12-09",
        "category": "Schedule",
        "risk_statement": "A test risk that may affect project delivery.",
        "cause": "A potential project constraint.",
        "potential_consequences": "Possible delay to project delivery.",
        "evidence_and_rationale": "Documented test evidence.",
        "inherent_likelihood": "4",
        "inherent_impact": "2",
        "inherent_score": "8",
        "inherent_level": "Moderate",
        "existing_controls": "Project monitoring.",
        "treatment_approach": "Accept with contingency planning",
        "treatment_actions": "Monitor progress and record changes.",
        "risk_owner": "Njoku Okechukwu",
        "target_date": "2026-12-12",
        "status": "Open – treatment planning",
        "residual_likelihood": "",
        "residual_impact": "",
        "residual_score": "",
        "residual_level": "",
        "review_date": "2026-12-09",
        "review_history": "Initial test review recorded.",
    }

    record.update(overrides)

    return record

def test_create_finding_returns_valid_structure():
    """A valid finding should contain all required attributes."""

    finding = create_finding(
        "PASS",
        "risk_register.csv",
        "RSK-001",
        "Risk identifier is valid."
    )

    assert finding["severity"] == "PASS"
    assert finding["register"] == "risk_register.csv"
    assert finding["record_id"] == "RSK-001"
    assert finding["message"] == "Risk identifier is valid."


def test_create_finding_rejects_invalid_severity():
    """Only PASS, WARNING and ERROR should be accepted."""

    with pytest.raises(ValueError):
        create_finding(
            "INVALID",
            "risk_register.csv",
            "RSK-001",
            "Test finding."
        )


def test_summarise_findings_counts_all_severities():
    """The summary should correctly count each finding category."""

    findings = [
        create_finding("PASS", "test.csv", "001", "Passed."),
        create_finding("PASS", "test.csv", "002", "Passed."),
        create_finding("WARNING", "test.csv", "003", "Warning."),
        create_finding("ERROR", "test.csv", "004", "Error."),
    ]

    summary = summarise_findings(findings)

    assert summary == {
        "PASS": 2,
        "WARNING": 1,
        "ERROR": 1,
    }


def test_summarise_findings_handles_empty_list():
    """An empty findings list should return zero for every severity."""

    summary = summarise_findings([])

    assert summary == {
        "PASS": 0,
        "WARNING": 0,
        "ERROR": 0,
    }


# ---------------------------------------------------------------------
# 2. IDENTIFIER VALIDATION TESTS
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "identifier, pattern",
    [
        ("RSK-001", r"RSK-\d{3}"),
        ("ASM-005", r"ASM-\d{3}"),
        ("DEC-003", r"DEC-\d{3}"),
        ("REV-ASM-003-001", r"REV-ASM-\d{3}-\d{3}"),
    ]
)
def test_validate_identifier_accepts_valid_identifiers(
    identifier, pattern
):
    """Valid project register identifiers should be accepted."""

    assert validate_identifier(identifier, pattern) is True


@pytest.mark.parametrize(
    "identifier, pattern",
    [
        ("RSK-1", r"RSK-\d{3}"),
        ("RSK-AB1", r"RSK-\d{3}"),
        ("ASM-0001", r"ASM-\d{3}"),
        ("DEC-01", r"DEC-\d{3}"),
        ("", r"RSK-\d{3}"),
        (None, r"RSK-\d{3}"),
    ]
)
def test_validate_identifier_rejects_invalid_identifiers(
    identifier, pattern
):
    """Malformed or missing identifiers should be rejected."""

    assert validate_identifier(identifier, pattern) is False


# ---------------------------------------------------------------------
# 3. ISO DATE VALIDATION TESTS
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "date_value",
    [
        "2026-12-08",
        "2026-01-01",
        "2025-02-28",
    ]
)
def test_validate_iso_date_accepts_valid_dates(date_value):
    """Valid calendar dates in YYYY-MM-DD format should be accepted."""

    assert validate_iso_date(date_value) is True


@pytest.mark.parametrize(
    "date_value",
    [
        "2026-02-30",
        "2026-13-01",
        "08-12-2026",
        "2026/12/08",
        "",
        None,
    ]
)
def test_validate_iso_date_rejects_invalid_dates(date_value):
    """Invalid dates and incorrect date formats should be rejected."""

    assert validate_iso_date(date_value) is False


# ---------------------------------------------------------------------
# 4. RISK SCORE CALCULATION TESTS
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "likelihood, impact, expected_score",
    [
        (1, 1, 1),
        (2, 4, 8),
        (3, 5, 15),
        (4, 4, 16),
        (5, 5, 25),
    ]
)
def test_calculate_risk_score_returns_correct_result(
    likelihood, impact, expected_score
):
    """Risk score should equal likelihood multiplied by impact."""

    assert calculate_risk_score(
        likelihood, impact
    ) == expected_score


@pytest.mark.parametrize(
    "likelihood, impact",
    [
        (0, 3),
        (6, 2),
        (2, 0),
        (3, 6),
        ("4", 3),
        (3, "5"),
        (True, 2),
        (2.5, 3),
    ]
)
def test_calculate_risk_score_rejects_invalid_ratings(
    likelihood, impact
):
    """Ratings outside the integer 1–5 scale must be rejected."""

    with pytest.raises(ValueError):
        calculate_risk_score(likelihood, impact)


# ---------------------------------------------------------------------
# 5. RISK CLASSIFICATION TESTS
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected_level",
    [
        (1, "Low"),
        (4, "Low"),
        (5, "Moderate"),
        (9, "Moderate"),
        (10, "High"),
        (16, "High"),
        (17, "Critical"),
        (25, "Critical"),
    ]
)
def test_classify_risk_score_uses_approved_methodology(
    score, expected_level
):
    """Risk classifications should follow the approved YAML bands."""

    methodology = load_methodology()

    assert classify_risk_score(
        score, methodology
    ) == expected_level


# ---------------------------------------------------------------------
# 6. REQUIRED FIELD VALIDATION TESTS
# ---------------------------------------------------------------------

def test_validate_required_fields_accepts_complete_record():
    """A record with all required values should produce a PASS."""

    record = {
        "assumption_id": "ASM-001",
        "assumption_statement": "Dataset remains accessible.",
        "owner": "Project Owner",
    }

    findings = validate_required_fields(
        record,
        ["assumption_id", "assumption_statement", "owner"],
        "assumption_register.csv",
        "ASM-001"
    )

    assert len(findings) == 1
    assert findings[0]["severity"] == "PASS"


def test_validate_required_fields_detects_missing_values():
    """Missing and whitespace-only values should produce errors."""

    record = {
        "assumption_id": "ASM-001",
        "assumption_statement": "",
        "owner": "   ",
    }

    findings = validate_required_fields(
        record,
        ["assumption_id", "assumption_statement", "owner"],
        "assumption_register.csv",
        "ASM-001"
    )

    assert len(findings) == 2
    assert all(
        finding["severity"] == "ERROR"
        for finding in findings
    )


# ---------------------------------------------------------------------------
# Assumption Register validation tests
# ---------------------------------------------------------------------------

def test_validate_assumption_register_accepts_valid_record():
    """A correctly structured assumption with valid references should pass."""

    from src.register_validation import validate_assumption_register

    assumption_records = [
        {
            "assumption_id": "ASM-001",
            "date_raised": "2026-12-07",
            "assumption_statement": "The UCI dataset will be accessible.",
            "basis_and_rationale": "The dataset is publicly hosted.",
            "evidence": "UCI dataset catalogue",
            "verification_method": "Attempt dataset download.",
            "verification_status": "Pending verification",
            "owner": "Njoku Okechukwu",
            "status": "Open",
            "consequence_if_false": "Data acquisition may be delayed.",
            "related_risk_ids": "RSK-001",
        }
    ]

    risk_records = [{"risk_id": "RSK-001"}]

    findings = validate_assumption_register(
        assumption_records,
        risk_records,
    )

    errors = [finding for finding in findings if finding["severity"] == "ERROR"]

    assert errors == []


def test_validate_assumption_register_detects_invalid_identifier():
    """An assumption ID that violates the required pattern should fail."""

    from src.register_validation import validate_assumption_register

    assumption_records = [
        {
            "assumption_id": "ASSUMPTION-001",
            "date_raised": "2026-12-07",
            "assumption_statement": "The dataset will be accessible.",
            "basis_and_rationale": "Public dataset.",
            "evidence": "UCI catalogue",
            "verification_method": "Attempt download.",
            "verification_status": "Pending verification",
            "owner": "Njoku Okechukwu",
            "status": "Open",
            "consequence_if_false": "Acquisition may be delayed.",
            "related_risk_ids": "",
        }
    ]

    findings = validate_assumption_register(assumption_records, [])

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )


def test_validate_assumption_register_detects_broken_risk_reference():
    """A reference to a risk absent from the Risk Register should fail."""

    from src.register_validation import validate_assumption_register

    assumption_records = [
        {
            "assumption_id": "ASM-001",
            "date_raised": "2026-12-07",
            "assumption_statement": "The dataset will be accessible.",
            "basis_and_rationale": "Public dataset.",
            "evidence": "UCI catalogue",
            "verification_method": "Attempt download.",
            "verification_status": "Pending verification",
            "owner": "Njoku Okechukwu",
            "status": "Open",
            "consequence_if_false": "Acquisition may be delayed.",
            "related_risk_ids": "RSK-999",
        }
    ]

    findings = validate_assumption_register(assumption_records, [])

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )



    # ---------------------------------------------------------------------------
# Assumption Review Log validation tests
# ---------------------------------------------------------------------------

def test_validate_assumption_review_log_accepts_valid_record():
    """A valid review record linked to an existing assumption should pass."""

    from src.register_validation import validate_assumption_review_log

    assumption_records = [
        {"assumption_id": "ASM-003"}
    ]

    review_records = [
        {
            "review_id": "REV-ASM-003-001",
            "assumption_id": "ASM-003",
            "review_date": "2026-12-07",
            "review_type": "Technical verification",
            "previous_status": "Initially verified",
            "new_status": "Verified",
            "evidence_reference": "make check and make test output",
            "findings": "All automated tests passed.",
            "decision": "Verification successful.",
            "reviewed_by": "Njoku Okechukwu",
            "approved_by": "Not required — routine verification",
            "next_review_date": "",
        }
    ]

    findings = validate_assumption_review_log(
        review_records,
        assumption_records,
    )

    errors = [
        finding for finding in findings
        if finding["severity"] == "ERROR"
    ]

    assert errors == []


def test_validate_assumption_review_log_detects_invalid_identifier():
    """A review ID that violates the required pattern should fail."""

    from src.register_validation import validate_assumption_review_log

    assumption_records = [
        {"assumption_id": "ASM-003"}
    ]

    review_records = [
        {
            "review_id": "REVIEW-001",
            "assumption_id": "ASM-003",
            "review_date": "2026-12-07",
            "review_type": "Technical verification",
            "previous_status": "Initially verified",
            "new_status": "Verified",
            "evidence_reference": "Test output",
            "findings": "Verification completed.",
            "decision": "Verification successful.",
            "reviewed_by": "Njoku Okechukwu",
            "approved_by": "Not required — routine verification",
            "next_review_date": "",
        }
    ]

    findings = validate_assumption_review_log(
        review_records,
        assumption_records,
    )

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )


def test_validate_assumption_review_log_detects_broken_assumption_reference():
    """A review linked to a nonexistent assumption should fail."""

    from src.register_validation import validate_assumption_review_log

    assumption_records = [
        {"assumption_id": "ASM-003"}
    ]

    review_records = [
        {
            "review_id": "REV-ASM-003-001",
            "assumption_id": "ASM-999",
            "review_date": "2026-12-07",
            "review_type": "Technical verification",
            "previous_status": "Initially verified",
            "new_status": "Verified",
            "evidence_reference": "Test output",
            "findings": "Verification completed.",
            "decision": "Verification successful.",
            "reviewed_by": "Njoku Okechukwu",
            "approved_by": "Not required — routine verification",
            "next_review_date": "",
        }
    ]

    findings = validate_assumption_review_log(
        review_records,
        assumption_records,
    )

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )


# ---------------------------------------------------------------------------
# Decision Register validation tests
# ---------------------------------------------------------------------------

def test_validate_decision_register_accepts_valid_record():
    """A valid decision with existing risk and assumption references should pass."""

    from src.register_validation import validate_decision_register

    decision_records = [
        {
            "decision_id": "DEC-001",
            "date_recorded": "2026-12-08",
            "decision_date": "2026-12-08",
            "decision_title": "Adopt CRISP-DM",
            "decision_statement": "Use CRISP-DM as the project methodology.",
            "context_and_rationale": "Provides a structured analytics workflow.",
            "alternatives_considered": "Other analytics methodologies",
            "decision_maker": "Njoku Okechukwu",
            "approved_by": "Njoku Okechukwu",
            "status": "Approved",
            "implementation_status": "Implemented",
            "impact": "Project methodology and workflow",
            "related_risk_ids": "RSK-001",
            "related_assumption_ids": "ASM-001",
            "evidence_reference": "Project Charter v1.0",
        }
    ]

    risk_records = [{"risk_id": "RSK-001"}]
    assumption_records = [{"assumption_id": "ASM-001"}]

    findings = validate_decision_register(
        decision_records,
        risk_records,
        assumption_records,
    )

    errors = [
        finding for finding in findings
        if finding["severity"] == "ERROR"
    ]

    assert errors == []


def test_validate_decision_register_detects_invalid_identifier():
    """A decision ID that violates the required pattern should fail."""

    from src.register_validation import validate_decision_register

    decision_records = [
        {
            "decision_id": "DECISION-001",
            "date_recorded": "2026-12-08",
            "decision_date": "",
            "decision_title": "Adopt CRISP-DM",
            "decision_statement": "Use CRISP-DM as the project methodology.",
            "context_and_rationale": "Provides a structured workflow.",
            "alternatives_considered": "Other methodologies",
            "decision_maker": "Njoku Okechukwu",
            "approved_by": "Njoku Okechukwu",
            "status": "Approved",
            "implementation_status": "Pending",
            "impact": "Project methodology",
            "related_risk_ids": "",
            "related_assumption_ids": "",
            "evidence_reference": "Project Charter v1.0",
        }
    ]

    findings = validate_decision_register(
        decision_records,
        [],
        [],
    )

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )


def test_validate_decision_register_detects_broken_risk_reference():
    """A decision linked to a nonexistent risk should fail."""

    from src.register_validation import validate_decision_register

    decision_records = [
        {
            "decision_id": "DEC-001",
            "date_recorded": "2026-12-08",
            "decision_date": "",
            "decision_title": "Adopt CRISP-DM",
            "decision_statement": "Use CRISP-DM as the project methodology.",
            "context_and_rationale": "Provides a structured workflow.",
            "alternatives_considered": "Other methodologies",
            "decision_maker": "Njoku Okechukwu",
            "approved_by": "Njoku Okechukwu",
            "status": "Approved",
            "implementation_status": "Pending",
            "impact": "Project methodology",
            "related_risk_ids": "RSK-999",
            "related_assumption_ids": "",
            "evidence_reference": "Project Charter v1.0",
        }
    ]

    findings = validate_decision_register(
        decision_records,
        [],
        [],
    )

    assert any(
        finding["severity"] == "ERROR"
        for finding in findings
    )

# ---------------------------------------------------------------------------
# Integrated register validation tests
# ---------------------------------------------------------------------------

def test_validate_all_registers_completes_without_errors():
    """
    The complete project register validation workflow should execute
    successfully without reporting structural or data validation errors.

    This is an integration test against the actual project registers.
    Warnings are permitted because some governance activities are
    legitimately pending.
    """

    from src.register_validation import validate_all_registers

    findings = validate_all_registers()

    # The validation workflow must return a list of findings.
    assert isinstance(findings, list)

    # No register should contain an ERROR finding.
    errors = [
        finding for finding in findings
        if finding["severity"] == "ERROR"
    ]

    assert errors == []

    # Confirm that validation produced useful findings.
    assert len(findings) > 0

    # Confirm that the four project registers were included.
    validated_registers = {
        finding["register"]
        for finding in findings
    }

    expected_registers = {
        "risk_register.csv",
        "assumption_register.csv",
        "assumption_review_log.csv",
        "decision_log.csv",
    }

    assert expected_registers.issubset(validated_registers)

# ---------------------------------------------------------------------
# RISK REGISTER VALIDATION TESTS
# ---------------------------------------------------------------------


def test_validate_risk_register_rejects_invalid_identifier():
    """An invalid risk identifier should produce an ERROR finding."""

    methodology = load_methodology()

    record = make_valid_risk_record(risk_id="RSK-1")

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Risk ID must follow" in finding["message"]
        for finding in findings
    )


def test_validate_risk_register_rejects_invalid_inherent_impact():
    """Impact outside the permitted range should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        inherent_impact="0"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Inherent risk ratings or score are invalid" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_incorrect_inherent_score():
    """A recorded score that differs from likelihood × impact is invalid."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        inherent_score="10"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Inherent score mismatch" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_incorrect_inherent_classification():
    """An incorrect inherent risk classification should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        inherent_level="High"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Inherent classification mismatch" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_missing_risk_owner():
    """A risk without an assigned owner should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        risk_owner=""
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Required field is empty: risk_owner" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_invalid_date_raised():
    """An invalid risk identification date should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        date_raised="09-12-2026"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Invalid date_raised" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_incomplete_residual_assessment():
    """Partially completed residual ratings should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        residual_likelihood="2"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Residual risk assessment is incomplete" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_incorrect_residual_score():
    """An incorrect residual score should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        residual_likelihood="2",
        residual_impact="2",
        residual_score="6",
        residual_level="Low"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Residual risk score does not match its ratings" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_duplicate_identifiers():
    """Two risk records must not share the same identifier."""

    methodology = load_methodology()

    first_record = make_valid_risk_record()

    second_record = make_valid_risk_record(
        risk_statement="A different risk with a duplicate identifier."
    )

    findings = validate_risk_register(
        [first_record, second_record],
        methodology
    )

    assert any(
        finding["severity"] == "ERROR"
        and "Duplicate risk identifier" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_invalid_inherent_likelihood():
    """Likelihood outside the permitted range should produce an ERROR."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        inherent_likelihood="6"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Inherent risk ratings or score are invalid" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_rejects_incorrect_inherent_score():
    """A recorded score that differs from likelihood × impact is invalid."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        inherent_score="10"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "ERROR"
        and "Inherent score mismatch" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_warns_on_residual_evidence_review():
    """A consistent residual assessment should require evidence review."""

    methodology = load_methodology()

    record = make_valid_risk_record(
        residual_likelihood="2",
        residual_impact="2",
        residual_score="4",
        residual_level="Low"
    )

    findings = validate_risk_register([record], methodology)

    assert any(
        finding["severity"] == "WARNING"
        and "Verify implemented-control evidence" in finding["message"]
        for finding in findings
    )

    assert not any(
        finding["severity"] == "ERROR"
        and "Residual risk" in finding["message"]
        for finding in findings
    )

def test_validate_risk_register_accepts_valid_record():
    """A valid risk record should produce no validation errors."""
    











    methodology = load_methodology()
    record = make_valid_risk_record()

    findings = validate_risk_register([record], methodology)

    errors = [
        finding for finding in findings
        if finding["severity"] == "ERROR"
    ]

    assert errors == []

    assert any(
        finding["severity"] == "PASS"
        and "identifier is valid and unique" in finding["message"]
        for finding in findings
    )

    assert any(
        finding["severity"] == "WARNING"
        and "Residual risk assessment is pending" in finding["message"]
        for finding in findings
    )

# ---------------------------------------------------------------------
# CSV REGISTER LOADER TESTS
# ---------------------------------------------------------------------

def test_load_csv_register_accepts_valid_file(tmp_path):
    """A valid CSV should return its headers and records."""

    csv_file = tmp_path / "valid_register.csv"
    csv_file.write_text(
        "risk_id,risk_title\n"
        "RSK-001,Dataset accessibility\n",
        encoding="utf-8",
    )

    headers, records = load_csv_register(csv_file)

    assert headers == ["risk_id", "risk_title"]
    assert len(records) == 1
    assert records[0]["risk_id"] == "RSK-001"


def test_load_csv_register_accepts_string_path(tmp_path):
    """The loader should accept a string path."""

    csv_file = tmp_path / "register.csv"
    csv_file.write_text(
        "risk_id\nRSK-001\n",
        encoding="utf-8",
    )

    headers, records = load_csv_register(str(csv_file))

    assert headers == ["risk_id"]
    assert records[0]["risk_id"] == "RSK-001"


def test_load_csv_register_rejects_invalid_path_type():
    """Non-string and non-Path arguments should be rejected."""

    with pytest.raises(TypeError):
        load_csv_register(123)


def test_load_csv_register_rejects_missing_file(tmp_path):
    """A nonexistent register file should raise FileNotFoundError."""

    with pytest.raises(FileNotFoundError):
        load_csv_register(tmp_path / "missing.csv")


def test_load_csv_register_rejects_directory(tmp_path):
    """A directory must not be treated as a CSV file."""

    with pytest.raises(IsADirectoryError):
        load_csv_register(tmp_path)


def test_load_csv_register_rejects_empty_file(tmp_path):
    """A CSV without headers should be rejected."""

    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="no column headers"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_empty_header(tmp_path):
    """An empty column name should be rejected."""

    csv_file = tmp_path / "empty_header.csv"
    csv_file.write_text(
        "risk_id,,risk_title\n"
        "RSK-001,1,Dataset accessibility\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="empty column header"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_duplicate_headers(tmp_path):
    """Duplicate column names should be rejected."""

    csv_file = tmp_path / "duplicate_headers.csv"
    csv_file.write_text(
        "risk_id,risk_id\n"
        "RSK-001,RSK-002\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="duplicate column headers"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_duplicate_headers_with_whitespace(
    tmp_path,
):
    """Headers that become identical after trimming should be rejected."""

    csv_file = tmp_path / "duplicate_whitespace.csv"
    csv_file.write_text(
        "risk_id, risk_id \n"
        "RSK-001,RSK-002\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="duplicate column headers"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_extra_fields(tmp_path):
    """A row containing more fields than its header should be rejected."""

    csv_file = tmp_path / "extra_fields.csv"
    csv_file.write_text(
        "risk_id,risk_title\n"
        "RSK-001,Dataset accessibility,Unexpected value\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="more fields"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_missing_fields(tmp_path):
    """A row containing fewer fields than its header should be rejected."""

    csv_file = tmp_path / "missing_fields.csv"
    csv_file.write_text(
        "risk_id,risk_title\n"
        "RSK-001\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="fewer fields"):
        load_csv_register(csv_file)


def test_load_csv_register_rejects_completely_empty_row(tmp_path):
    """A completely blank data row should be rejected."""

    csv_file = tmp_path / "blank_row.csv"
    csv_file.write_text(
        "risk_id,risk_title\n"
        ",\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="completely empty"):
        load_csv_register(csv_file)


def test_load_csv_register_normalizes_header_keys(tmp_path):
    """Record keys should match the cleaned headers."""

    csv_file = tmp_path / "whitespace_headers.csv"
    csv_file.write_text(
        " risk_id , risk_title \n"
        "RSK-001,Dataset accessibility\n",
        encoding="utf-8",
    )

    headers, records = load_csv_register(csv_file)

    assert headers == ["risk_id", "risk_title"]
    assert records[0]["risk_id"] == "RSK-001"
    assert records[0]["risk_title"] == "Dataset accessibility"


# ---------------------------------------------------------------------
# YAML METHODOLOGY LOADER TESTS
# ---------------------------------------------------------------------

def test_load_methodology_accepts_valid_yaml(tmp_path):
    """A valid YAML dictionary should be loaded successfully."""

    yaml_file = tmp_path / "methodology.yaml"
    yaml_file.write_text(
        "scoring:\n"
        "  minimum: 1\n"
        "  maximum: 5\n",
        encoding="utf-8",
    )

    methodology = load_methodology(yaml_file)

    assert methodology["scoring"]["minimum"] == 1
    assert methodology["scoring"]["maximum"] == 5


def test_load_methodology_accepts_string_path(tmp_path):
    """The methodology loader should accept a string path."""

    yaml_file = tmp_path / "methodology.yaml"
    yaml_file.write_text("scoring:\n  minimum: 1\n", encoding="utf-8")

    methodology = load_methodology(str(yaml_file))

    assert methodology["scoring"]["minimum"] == 1


def test_load_methodology_rejects_invalid_path_type():
    """An unsupported path argument should raise TypeError."""

    with pytest.raises(TypeError):
        load_methodology(123)


def test_load_methodology_rejects_missing_file(tmp_path):
    """A missing methodology file should raise FileNotFoundError."""

    with pytest.raises(FileNotFoundError):
        load_methodology(tmp_path / "missing.yaml")


def test_load_methodology_rejects_directory(tmp_path):
    """A directory should not be accepted as a methodology file."""

    with pytest.raises(IsADirectoryError):
        load_methodology(tmp_path)


def test_load_methodology_rejects_empty_yaml(tmp_path):
    """An empty YAML file should raise ValueError."""

    yaml_file = tmp_path / "empty.yaml"
    yaml_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty"):
        load_methodology(yaml_file)


@pytest.mark.parametrize(
    "yaml_content",
    [
        "- item_one\n- item_two\n",
        "a plain string\n",
        "42\n",
    ],
)
def test_load_methodology_rejects_non_dictionary_root(
    tmp_path,
    yaml_content,
):
    """YAML roots other than dictionaries should be rejected."""

    yaml_file = tmp_path / "invalid_root.yaml"
    yaml_file.write_text(yaml_content, encoding="utf-8")

    with pytest.raises(ValueError, match="root must be a dictionary"):
        load_methodology(yaml_file)


def test_load_methodology_rejects_malformed_yaml(tmp_path):
    """Invalid YAML syntax should raise a YAML parsing error."""

    yaml_file = tmp_path / "malformed.yaml"
    yaml_file.write_text(
        "scoring:\n  minimum: [1, 2\n",
        encoding="utf-8",
    )

    with pytest.raises(yaml.YAMLError):
        load_methodology(yaml_file)


