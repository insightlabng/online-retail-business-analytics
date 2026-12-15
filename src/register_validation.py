"""
Register Validation Module
==========================

Project:
    Online Retail Business Performance and Customer Analytics

Purpose:
    Provides reusable functions for validating project governance
    registers, including risks, assumptions and decisions.

Validation outcomes:
    PASS     - A validation requirement has been satisfied.
    WARNING  - An incomplete or pending item requires attention.
    ERROR    - A structural or logical validation requirement has failed.

The module uses the approved risk assessment methodology YAML file
as the authoritative source for risk scoring and classification rules.
"""

# Import csv to read and validate comma-separated register files.
import csv

# Import re for validating identifiers such as RSK-001 and ASM-001.
import re

# Import Path to construct reliable filesystem paths.
# This avoids hardcoding machine-specific paths.
from pathlib import Path

# Import PyYAML to read the approved risk assessment methodology.
import yaml


# ---------------------------------------------------------------------
# 1. PROJECT DIRECTORY CONFIGURATION
# ---------------------------------------------------------------------

# __file__ represents the location of this Python module.
# resolve() converts it into an absolute path.
# parent identifies the src directory.
# parent.parent identifies the root directory of the project.
#
# This approach allows the module to locate project files regardless
# of the directory from which the Python program is executed.
PROJECT_ROOT = Path(__file__).resolve().parent.parent


# Centralise the location of all project governance registers.
# This makes it easier to maintain the project if the directory
# structure changes in the future.
REGISTER_DIR = PROJECT_ROOT / "01_Project_Initiation" / "registers"


# Identify the approved risk assessment methodology.
# The YAML file contains the scoring formula, rating scales,
# classification thresholds and other assessment requirements.
METHODOLOGY_FILE = (
    REGISTER_DIR / "risk_assessment_methodology_v1.0.yaml"
)


# ---------------------------------------------------------------------
# ASSUMPTION REGISTER CONTROLLED VOCABULARIES
# ---------------------------------------------------------------------

# These values are taken from the approved Assumption Register
# Operating Procedure v1.1.
#
# Keeping them in one place prevents different validation functions
# from applying inconsistent status rules.

ASSUMPTION_VERIFICATION_STATUSES = {
    "Pending verification",
    "Initially verified",
    "Verified",
    "Confirmed by Project Owner",
    "Implementation pending",
    "Accepted planning assumption",
    "Invalidated",
}


# These values represent the management status of an assumption.
# They are different from verification status:
#
# Verification status describes the evidence-based state of an
# assumption.
#
# Management status describes how the assumption is being managed.
ASSUMPTION_MANAGEMENT_STATUSES = {
    "Open",
    "Accepted",
    "Closed",
}


# ---------------------------------------------------------------------
# 2. RISK METHODOLOGY LOADER
# ---------------------------------------------------------------------

def load_methodology(methodology_path=None):
    """
    Load the approved risk assessment methodology from a YAML file.

    The methodology is loaded separately from the validation functions
    so that the scoring rules can be reused throughout the module.

    Parameters
    ----------
    methodology_path : str or pathlib.Path, optional
        Path to an alternative methodology YAML file.

        If no path is supplied, the project's approved methodology
        file is used.

    Returns
    -------
    dict
        A dictionary containing the methodology configuration.

    Raises
    ------
    FileNotFoundError
        If the specified methodology file does not exist.

    IsADirectoryError
        If the supplied path points to a directory rather than a file.

    TypeError
        If the supplied path is neither a string nor a Path object.

    ValueError
        If the YAML file is empty or its root structure is not
        a dictionary.

    yaml.YAMLError
        If the YAML file contains invalid syntax.
    """

    # -------------------------------------------------------------
    # Step 1: Select the methodology file.
    # -------------------------------------------------------------

    # Use the approved project methodology when the caller does not
    # provide an alternative file path.
    if methodology_path is None:
        methodology_path = METHODOLOGY_FILE


    # -------------------------------------------------------------
    # Step 2: Validate the supplied path argument.
    # -------------------------------------------------------------

    # Only strings and pathlib.Path objects are accepted.
    # This prevents unexpected argument types from being passed
    # to filesystem operations.
    if not isinstance(methodology_path, (str, Path)):
        raise TypeError(
            "Methodology path must be a string or pathlib.Path object."
        )


    # Convert string paths into Path objects.
    # Path objects provide convenient and consistent filesystem
    # operations across different operating systems.
    methodology_path = Path(methodology_path)


    # -------------------------------------------------------------
    # Step 3: Confirm that the methodology file exists.
    # -------------------------------------------------------------

    # Do not silently substitute another methodology if the
    # approved file is missing.
    if not methodology_path.exists():
        raise FileNotFoundError(
            f"Methodology file not found: {methodology_path}"
        )


    # -------------------------------------------------------------
    # Step 4: Confirm that the supplied path is a file.
    # -------------------------------------------------------------

    # A directory may exist but cannot be parsed as the expected
    # YAML methodology file.
    if not methodology_path.is_file():
        raise IsADirectoryError(
            f"Methodology path is not a file: {methodology_path}"
        )


    # -------------------------------------------------------------
    # Step 5: Read and parse the YAML file.
    # -------------------------------------------------------------

    # Open the file using UTF-8 encoding to support standard text
    # and international characters.
    #
    # yaml.safe_load() parses YAML without constructing arbitrary
    # Python objects, making it safer than yaml.load().
    with methodology_path.open("r", encoding="utf-8") as file:
        methodology = yaml.safe_load(file)


    # -------------------------------------------------------------
    # Step 6: Validate the loaded YAML structure.
    # -------------------------------------------------------------

    # An empty YAML file returns None.
    # This is not a usable methodology configuration.
    if methodology is None:
        raise ValueError("Methodology YAML file is empty.")


    # The methodology must have a dictionary at its root.
    # This allows us to access sections such as:
    #
    # methodology["scoring"]
    # methodology["assessment"]
    # methodology["roles"]
    #
    # A list, string or number at the root would not support
    # the expected configuration structure.
    if not isinstance(methodology, dict):
        raise ValueError(
            "Methodology YAML root must be a dictionary."
        )


    # -------------------------------------------------------------
    # Step 7: Return the validated methodology.
    # -------------------------------------------------------------

    # Return the complete dictionary so other validation functions
    # can access the approved scoring rules and assessment settings.
    return methodology


# ---------------------------------------------------------------------
# 3. VALIDATION FINDINGS AND REPORTING
# ---------------------------------------------------------------------

def create_finding(severity, register, record_id, message):
    """
    Create a standardised validation finding.

    Every validation result uses the same structure so that findings
    from different registers can be combined into one report.

    Parameters
    ----------
    severity : str
        Validation outcome: PASS, WARNING or ERROR.

    register : str
        Name of the register being validated.

    record_id : str
        Identifier of the affected record.
        Use 'FILE' for file-level validation findings.

    message : str
        Explanation of the validation result.

    Returns
    -------
    dict
        A structured validation finding.
    """

    # Restrict severity values to the three outcomes supported
    # by the project's validation framework.
    allowed_severities = {"PASS", "WARNING", "ERROR"}

    if severity not in allowed_severities:
        raise ValueError(
            f"Invalid severity: {severity}. "
            f"Expected one of {allowed_severities}."
        )

    # Return a consistent dictionary regardless of which register
    # generated the finding.
    return {
        "severity": severity,
        "register": register,
        "record_id": record_id,
        "message": message
    }


def summarise_findings(findings):
    """
    Summarise validation findings by severity.

    Parameters
    ----------
    findings : list
        List of validation finding dictionaries.

    Returns
    -------
    dict
        Counts of PASS, WARNING and ERROR findings.
    """

    # Initialise every severity count to zero.
    # This ensures that the report includes all three categories,
    # even when a category has no findings.
    summary = {
        "PASS": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    # Count each finding according to its severity.
    for finding in findings:
        severity = finding["severity"]

        if severity not in summary:
            raise ValueError(
                f"Unexpected finding severity: {severity}"
            )

        summary[severity] += 1

    return summary

# ---------------------------------------------------------------------
# 4. CSV REGISTER LOADER
# ---------------------------------------------------------------------

def load_csv_register(file_path):
    """
    Load a project governance register from a CSV file.

    The function validates basic CSV structure before returning
    the records for further business-rule validation.

    Parameters
    ----------
    file_path : str or pathlib.Path
        Location of the CSV register.

    Returns
    -------
    tuple
        (headers, records)

        headers: list
            Column names in the CSV file.

        records: list
            Dictionary representation of each data row.

    Raises
    ------
    TypeError
        If file_path is not a string or Path object.

    FileNotFoundError
        If the register file does not exist.

    IsADirectoryError
        If file_path points to a directory.

    ValueError
        If the CSV file is empty, has invalid headers,
        contains duplicate headers or has malformed rows.
    """

    # -------------------------------------------------------------
    # Step 1: Validate the supplied file path.
    # -------------------------------------------------------------

    if not isinstance(file_path, (str, Path)):
        raise TypeError(
            "Register path must be a string or pathlib.Path object."
        )

    # Convert the supplied path into a Path object.
    file_path = Path(file_path)

    # Ensure that the requested register exists.
    if not file_path.exists():
        raise FileNotFoundError(
            f"Register file not found: {file_path}"
        )

    # A directory cannot be processed as a CSV register.
    if not file_path.is_file():
        raise IsADirectoryError(
            f"Register path is not a file: {file_path}"
        )

    # -------------------------------------------------------------
    # Step 2: Open and read the CSV register.
    # -------------------------------------------------------------

    # newline="" allows the csv module to handle line endings
    # correctly, including quoted fields containing newlines.
    with file_path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        # DictReader maps each CSV row to a dictionary using
        # the column headers as dictionary keys.
        reader = csv.DictReader(file)

        # ---------------------------------------------------------
        # Step 3: Validate the CSV column headers.
        # ---------------------------------------------------------

        headers = reader.fieldnames

        # A file without headers cannot be treated as a register.
        if not headers:
            raise ValueError(
                f"CSV register has no column headers: {file_path}"
            )

        # Remove surrounding whitespace from headers for validation.
        # Do not silently change the original register on disk.
        cleaned_headers = [header.strip() for header in headers]

        # Reject empty column names.
        if any(not header for header in cleaned_headers):
            raise ValueError(
                f"CSV register contains an empty column header: {file_path}"
            )

        # Duplicate column names would cause dictionary keys
        # to overwrite one another when rows are loaded.
        if len(cleaned_headers) != len(set(cleaned_headers)):
            raise ValueError(
                f"CSV register contains duplicate column headers: {file_path}"
            )

        # ---------------------------------------------------------
        # Step 4: Read and validate the data rows.
        # ---------------------------------------------------------

        records = []

        for row_number, row in enumerate(reader, start=2):

            # DictReader stores extra fields under the None key
            # when a row contains more values than the header.
            if None in row:
                raise ValueError(
                    f"Row {row_number} contains more fields "
                    f"than the CSV header: {file_path}"
                )

            # A missing value indicates that the row contains
            # fewer fields than the header.
            if any(value is None for value in row.values()):
                raise ValueError(
                    f"Row {row_number} contains fewer fields "
                    f"than the CSV header: {file_path}"
                )

            # Reject rows that contain no meaningful data.
            if all(not str(value).strip() for value in row.values()):
                raise ValueError(
                    f"Row {row_number} is completely empty: {file_path}"
                )

                        # Normalize dictionary keys to match the cleaned headers.
            # DictReader uses the original headers, which may contain
            # surrounding whitespace. This mapping ensures that the
            # returned record keys match the headers returned above.
            normalized_row = {
                cleaned_header: row[original_header]
                for original_header, cleaned_header
                in zip(headers, cleaned_headers)
            }

            # Store the normalized record for subsequent validation.
            records.append(normalized_row)




    # -------------------------------------------------------------
    # Step 5: Return the loaded register.
    # -------------------------------------------------------------

    return cleaned_headers, records

# ---------------------------------------------------------------------
# 5. REGISTER SCHEMA VALIDATION
# ---------------------------------------------------------------------

def validate_required_columns(headers, required_columns, register_name):
    """
    Check whether a CSV register contains all required columns.

    This function validates the structure of a register before
    its individual records are examined.

    Parameters
    ----------
    headers : list
        Column headers found in the CSV register.

    required_columns : list
        Columns required by the register's governing specification.

    register_name : str
        Name of the register being validated.

    Returns
    -------
    list
        Validation findings identifying missing required columns.
    """

    findings = []

    # Convert headers to a set to make membership checks efficient.
    # A set also makes it easier to compare the actual schema
    # against the required schema.
    actual_columns = set(headers)

    # Examine every required column independently.
    for column in required_columns:

        # A missing required column means the register does not
        # conform to its documented structure.
        if column not in actual_columns:

            findings.append(
                create_finding(
                    severity="ERROR",
                    register=register_name,
                    record_id="FILE",
                    message=f"Required column is missing: {column}"
                )
            )

    # If no required columns are missing, record a successful check.
    if not findings:

        findings.append(
            create_finding(
                severity="PASS",
                register=register_name,
                record_id="FILE",
                message="All required columns are present."
            )
        )

    return findings


def validate_required_fields(record, required_fields, register_name, record_id):
    """
    Check whether a register record contains all required values.

    A field may exist in the CSV schema but still contain an empty
    value. This function checks the actual contents of a record.

    Parameters
    ----------
    record : dict
        A single register record.

    required_fields : list
        Names of fields that must contain values.

    register_name : str
        Name of the register being validated.

    record_id : str
        Identifier of the record being checked.

    Returns
    -------
    list
        Validation findings for the record.
    """

    findings = []

    # Examine each required field independently.
    for field in required_fields:

        # A missing field or whitespace-only value is incomplete.
        value = record.get(field)

        if value is None or not str(value).strip():

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    record_id,
                    f"Required field is empty: {field}."
                )
            )

    # Record a successful result when all required values are present.
    if not findings:

        findings.append(
            create_finding(
                "PASS",
                register_name,
                record_id,
                "All required fields contain values."
            )
        )

    return findings

# ---------------------------------------------------------------------
# 6. IDENTIFIER AND DATE VALIDATION
# ---------------------------------------------------------------------

def validate_identifier(value, pattern):
    """
    Check whether an identifier follows its required pattern.

    Parameters
    ----------
    value : str
        Identifier to validate.

    pattern : str
        Regular expression defining the required format.

    Returns
    -------
    bool
        True if the identifier is valid; otherwise False.
    """

    # Reject missing, non-string or empty identifiers.
    if not isinstance(value, str) or not value.strip():
        return False

    # Full match ensures the entire identifier follows the pattern.
    return re.fullmatch(pattern, value.strip()) is not None


def validate_iso_date(value):
    """
    Check whether a date is valid and follows YYYY-MM-DD format.

    Parameters
    ----------
    value : str
        Date value to validate.

    Returns
    -------
    bool
        True if the date is valid; otherwise False.
    """

    # Import datetime locally because it is only needed here.
    from datetime import datetime

    # Reject missing or non-string date values.
    if not isinstance(value, str) or not value.strip():
        return False

    try:
        # Parse the date using the required ISO format.
        parsed_date = datetime.strptime(value.strip(), "%Y-%m-%d")

        # Confirm that the original representation matches
        # the required format exactly.
        return parsed_date.strftime("%Y-%m-%d") == value.strip()

    except ValueError:
        # Invalid calendar dates, such as 2026-02-30, are rejected.
        return False


# ---------------------------------------------------------------------
# 7. RISK SCORE CALCULATION AND CLASSIFICATION
# ---------------------------------------------------------------------

def calculate_risk_score(likelihood, impact):
    """
    Calculate a risk score using likelihood multiplied by impact.

    Parameters
    ----------
    likelihood : int
        Likelihood rating from 1 to 5.

    impact : int
        Impact rating from 1 to 5.

    Returns
    -------
    int
        Calculated risk score.

    Raises
    ------
    ValueError
        If either rating is outside the valid range or is not an integer.
    """

    # Reject non-integer values, including Boolean values.
    # Python treats True and False as integers, but they are not
    # valid risk assessment ratings.
    if type(likelihood) is not int or type(impact) is not int:
        raise ValueError(
            "Likelihood and impact must be integers."
        )

    # Validate the likelihood rating against the approved 1-5 scale.
    if not (1 <= likelihood <= 5):
        raise ValueError("Likelihood must be between 1 and 5.")

    # Validate the impact rating against the approved 1-5 scale.
    if not (1 <= impact <= 5):
        raise ValueError("Impact must be between 1 and 5.")

    # Apply the approved risk scoring formula.
    return likelihood * impact


def classify_risk_score(score, methodology):
    """
    Classify a risk score using the approved YAML methodology.

    Parameters
    ----------
    score : int
        Calculated risk score.

    methodology : dict
        Approved risk assessment methodology.

    Returns
    -------
    str
        Risk classification: Low, Moderate, High or Critical.

    Raises
    ------
    ValueError
        If the score does not match a configured classification band.
    """

    # Retrieve the classification bands from the approved YAML file.
    # This prevents duplication of scoring thresholds in Python.
    classification_bands = methodology["scoring"]["classification"]

    # Identify the classification band containing the calculated score.
    for band in classification_bands:

        if band["minimum"] <= score <= band["maximum"]:
            return band["label"]

    # A score outside all configured bands indicates an invalid
    # score or an incomplete methodology configuration.
    raise ValueError(
        f"Risk score {score} does not match any classification band."
    )



# ---------------------------------------------------------------------
# 8. RISK REGISTER VALIDATION
# ---------------------------------------------------------------------

def validate_risk_register(records, methodology):
    """
    Validate individual records in the project risk register.

    Validation covers:
        - Risk identifier format and uniqueness.
        - Required risk information.
        - Date validity.
        - Inherent likelihood and impact ratings.
        - Inherent risk score and classification.
        - Residual risk assessment completeness.
        - Supporting control evidence.
        - Pending target dates and review dates.

    Parameters
    ----------
    records : list
        Risk register records loaded from the CSV file.

    methodology : dict
        Approved risk assessment methodology loaded from YAML.

    Returns
    -------
    list
        Validation findings containing PASS, WARNING and ERROR results.
    """

    findings = []

    # Store previously encountered IDs to detect duplicate records.
    encountered_ids = set()

    # Convert this notation into the equivalent Python regular expression.
    risk_id_pattern = (
        methodology["assessment"]["risk_id_pattern"]
        .replace("###", r"\d{3}")
    )
    # Retrieve the date format required by the methodology.
    required_date_format = methodology["assessment"]["date_format"]

    # Retrieve required fields from the approved methodology.
    required_fields = methodology["minimum_register_fields"]

    # -------------------------------------------------------------
    # Step 1: Validate each risk record.
    # -------------------------------------------------------------

    for row_number, record in enumerate(records, start=2):

        # Retrieve the risk identifier.
        # Strip whitespace so accidental surrounding spaces do not
        # prevent us from identifying the record.
        risk_id = record.get("risk_id", "").strip()

        # Use the CSV row number when the risk ID is missing.
        record_id = risk_id if risk_id else f"ROW-{row_number}"

        # ---------------------------------------------------------
        # Step 2: Validate risk identifier.
        # ---------------------------------------------------------

        if not validate_identifier(risk_id, risk_id_pattern):

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    f"Risk ID must follow the pattern {risk_id_pattern}."
                )
            )

        elif risk_id in encountered_ids:

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    "Duplicate risk identifier."
                )
            )

        else:

            encountered_ids.add(risk_id)

            findings.append(
                create_finding(
                    "PASS",
                    "risk_register.csv",
                    record_id,
                    "Risk identifier is valid and unique."
                )
            )

        # ---------------------------------------------------------
        # Step 3: Validate required information.
        # ---------------------------------------------------------

        # These fields must contain information for the risk record
        # to be meaningful and usable.
        for field in required_fields:

            value = record.get(field, "").strip()

            # Target dates and residual ratings may legitimately
            # remain blank while treatment is still pending.
            # Their special validation is handled separately below.
            if field in {
                "target_date",
                "residual_likelihood",
                "residual_impact",
                "residual_score",
                "residual_level",
                "review_date",
                "review_history"
            }:
                continue

            if not value:

                findings.append(
                    create_finding(
                        "ERROR",
                        "risk_register.csv",
                        record_id,
                        f"Required field is empty: {field}."
                    )
                )

        # ---------------------------------------------------------
        # Step 4: Validate risk dates.
        # ---------------------------------------------------------

        # date_raised is mandatory because every risk must have
        # a recorded date of identification.
        date_raised = record.get("date_raised", "").strip()

        if not validate_iso_date(date_raised):

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    f"Invalid date_raised. Expected {required_date_format}."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    "risk_register.csv",
                    record_id,
                    "Risk identification date is valid."
                )
            )

        # A target date may remain blank while treatment planning
        # is still underway. This is a warning, not an error.
        target_date = record.get("target_date", "").strip()

        if not target_date:

            findings.append(
                create_finding(
                    "WARNING",
                    "risk_register.csv",
                    record_id,
                    "Target date has not yet been assigned."
                )
            )

        elif not validate_iso_date(target_date):

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    "Target date is invalid. Expected YYYY-MM-DD."
                )
            )

        # Review dates may also be pending before the first review.
        review_date = record.get("review_date", "").strip()

        if not review_date:

            findings.append(
                create_finding(
                    "WARNING",
                    "risk_register.csv",
                    record_id,
                    "Risk review date has not yet been recorded."
                )
            )

        elif not validate_iso_date(review_date):

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    "Review date is invalid. Expected YYYY-MM-DD."
                )
            )

        # ---------------------------------------------------------
        # Step 5: Validate inherent risk ratings.
        # ---------------------------------------------------------

        try:

            # CSV values are strings, so convert the ratings
            # into integers before performing calculations.
            likelihood = int(record.get("inherent_likelihood", ""))

            impact = int(record.get("inherent_impact", ""))

            # Calculate the expected score using the approved formula.
            expected_score = calculate_risk_score(
                likelihood,
                impact
            )

            # Retrieve the classification from the YAML methodology.
            expected_level = classify_risk_score(
                expected_score,
                methodology
            )

            # Read the recorded score and classification.
            recorded_score = int(record.get("inherent_score", ""))

            recorded_level = record.get(
                "inherent_level", ""
            ).strip()

            # -----------------------------------------------------
            # Step 6: Compare calculated and recorded scores.
            # -----------------------------------------------------

            if recorded_score != expected_score:

                findings.append(
                    create_finding(
                        "ERROR",
                        "risk_register.csv",
                        record_id,
                        (
                            f"Inherent score mismatch. "
                            f"Expected {expected_score}, "
                            f"but recorded {recorded_score}."
                        )
                    )
                )

            elif recorded_level != expected_level:

                findings.append(
                    create_finding(
                        "ERROR",
                        "risk_register.csv",
                        record_id,
                        (
                            f"Inherent classification mismatch. "
                            f"Expected {expected_level}, "
                            f"but recorded {recorded_level}."
                        )
                    )
                )

            else:

                findings.append(
                    create_finding(
                        "PASS",
                        "risk_register.csv",
                        record_id,
                        (
                            f"Inherent risk assessment is consistent: "
                            f"{expected_score} ({expected_level})."
                        )
                    )
                )

        except (ValueError, TypeError):

            # This catches invalid ratings, missing numeric values
            # and invalid recorded scores.
            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    (
                        "Inherent risk ratings or score are invalid. "
                        "Likelihood and impact must be integers "
                        "between 1 and 5."
                    )
                )
            )

        # ---------------------------------------------------------
        # Step 7: Validate residual risk assessment.
        # ---------------------------------------------------------

        residual_fields = [
            "residual_likelihood",
            "residual_impact",
            "residual_score",
            "residual_level",
        ]

        # Retrieve all four residual assessment values.
        residual_values = {
            field: record.get(field, "").strip()
            for field in residual_fields
        }

        # Determine whether the residual assessment is complete.
        populated_residual_fields = [
            field
            for field, value in residual_values.items()
            if value
        ]

        # No residual ratings have been recorded.
        # This is acceptable while treatment is pending.
        if not populated_residual_fields:

            findings.append(
                create_finding(
                    "WARNING",
                    "risk_register.csv",
                    record_id,
                    (
                        "Residual risk assessment is pending. "
                        "Do not assign residual ratings until "
                        "relevant controls are implemented and evidenced."
                    )
                )
            )

        # A partially completed residual assessment is not acceptable.
        elif len(populated_residual_fields) != len(residual_fields):

            findings.append(
                create_finding(
                    "ERROR",
                    "risk_register.csv",
                    record_id,
                    (
                        "Residual risk assessment is incomplete. "
                        "All four residual fields must be completed together."
                    )
                )
            )

        else:

            # All four residual fields have values.
            # Validate their numeric ratings and calculated score.
            try:

                residual_likelihood = int(
                    residual_values["residual_likelihood"]
                )

                residual_impact = int(
                    residual_values["residual_impact"]
                )

                expected_residual_score = calculate_risk_score(
                    residual_likelihood,
                    residual_impact
                )

                expected_residual_level = classify_risk_score(
                    expected_residual_score,
                    methodology
                )

                recorded_residual_score = int(
                    residual_values["residual_score"]
                )

                recorded_residual_level = residual_values["residual_level"]

                if recorded_residual_score != expected_residual_score:

                    findings.append(
                        create_finding(
                            "ERROR",
                            "risk_register.csv",
                            record_id,
                            "Residual risk score does not match its ratings."
                        )
                    )

                elif recorded_residual_level != expected_residual_level:

                    findings.append(
                        create_finding(
                            "ERROR",
                            "risk_register.csv",
                            record_id,
                            "Residual risk classification is incorrect."
                        )
                    )

                else:

                    # The calculation is internally consistent.
                    # However, the validator cannot independently prove
                    # that controls have actually been implemented.
                    # That requires supporting evidence and human review.
                    findings.append(
                        create_finding(
                            "WARNING",
                            "risk_register.csv",
                            record_id,
                            (
                                "Residual calculation is consistent. "
                                "Verify implemented-control evidence "
                                "before accepting the residual rating."
                            )
                        )
                    )

            except (ValueError, TypeError):

                findings.append(
                    create_finding(
                        "ERROR",
                        "risk_register.csv",
                        record_id,
                        (
                            "Residual likelihood, impact or score is invalid. "
                            "Ratings must be integers between 1 and 5."
                        )
                    )
                )

    # -------------------------------------------------------------
    # Step 8: Return all validation findings.
    # -------------------------------------------------------------

    # Return every finding so that the reporting function can
    # summarise the entire register in one validation run.
    return findings


# ---------------------------------------------------------------------
# 9. ASSUMPTION REGISTER VALIDATION
# ---------------------------------------------------------------------

def validate_assumption_register(records, risk_records):
    """
    Validate the assumption register and its references to project risks.

    Checks identifier format and uniqueness, required information,
    identification dates, controlled statuses and risk references.

    Parameters
    ----------
    records : list
        Records loaded from assumption_register.csv.

    risk_records : list
        Records loaded from risk_register.csv.

    Returns
    -------
    list
        Validation findings for the assumption register.
    """

    findings = []
    register_name = "assumption_register.csv"

    # Store identifiers already encountered to detect duplicates.
    seen_ids = set()

    # Build a set of valid risk IDs for cross-reference validation.
    valid_risk_ids = {
        record.get("risk_id", "").strip()
        for record in risk_records
        if record.get("risk_id", "").strip()
    }

    # Define fields that must contain values.
    required_fields = [
        "assumption_id",
        "date_raised",
        "assumption_statement",
        "basis_and_rationale",
        "evidence",
        "verification_method",
        "verification_status",
        "owner",
        "status",
        "consequence_if_false",
    ]

    # Validate each assumption independently.
    for record in records:

        assumption_id = record.get("assumption_id", "").strip()

        # ---------------------------------------------------------
        # Step 1: Validate the assumption identifier.
        # ---------------------------------------------------------

        if not validate_identifier(assumption_id, r"ASM-\d{3}"):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    assumption_id or "UNKNOWN",
                    "Assumption ID must follow the pattern ASM-###."
                )
            )

        elif assumption_id in seen_ids:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    assumption_id,
                    "Duplicate assumption identifier."
                )
            )

        else:

            seen_ids.add(assumption_id)

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    assumption_id,
                    "Assumption identifier is valid and unique."
                )
            )

        # ---------------------------------------------------------
        # Step 2: Validate required information.
        # ---------------------------------------------------------

        findings.extend(
            validate_required_fields(
                record,
                required_fields,
                register_name,
                assumption_id or "UNKNOWN"
            )
        )

        # ---------------------------------------------------------
        # Step 3: Validate the identification date.
        # ---------------------------------------------------------

        date_raised = record.get("date_raised", "").strip()

        if validate_iso_date(date_raised):

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    assumption_id,
                    "Assumption identification date is valid."
                )
            )

        else:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    assumption_id,
                    "Invalid date_raised. Expected YYYY-MM-DD."
                )
            )

        # ---------------------------------------------------------
        # Step 4: Validate the verification status.
        # ---------------------------------------------------------

        verification_status = record.get(
            "verification_status", ""
        ).strip()

        if verification_status not in ASSUMPTION_VERIFICATION_STATUSES:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    assumption_id,
                    f"Unrecognised verification status: {verification_status}."
                )
            )

        elif verification_status in {
            "Pending verification",
            "Initially verified",
            "Implementation pending",
        }:

            findings.append(
                create_finding(
                    "WARNING",
                    register_name,
                    assumption_id,
                    f"Assumption verification is not yet complete: {verification_status}."
                )
            )

        elif verification_status == "Invalidated":

            findings.append(
                create_finding(
                    "WARNING",
                    register_name,
                    assumption_id,
                    "Assumption has been invalidated and requires management attention."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    assumption_id,
                    f"Verification status is recognised: {verification_status}."
                )
            )

        # ---------------------------------------------------------
        # Step 5: Validate the management status.
        # ---------------------------------------------------------

        management_status = record.get("status", "").strip()

        if management_status not in ASSUMPTION_MANAGEMENT_STATUSES:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    assumption_id,
                    f"Unrecognised management status: {management_status}."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    assumption_id,
                    f"Management status is valid: {management_status}."
                )
            )

        # ---------------------------------------------------------
        # Step 6: Validate related risk references.
        # ---------------------------------------------------------

        related_risks = record.get("related_risk_ids", "").strip()

        # A blank risk reference is permitted because an assumption
        # does not necessarily have an associated project risk.
        if related_risks:

            # Multiple risk IDs must be separated by semicolons.
            referenced_ids = [
                risk_id.strip()
                for risk_id in related_risks.split(";")
                if risk_id.strip()
            ]

            for risk_id in referenced_ids:

                if risk_id not in valid_risk_ids:

                    findings.append(
                        create_finding(
                            "ERROR",
                            register_name,
                            assumption_id,
                            f"Referenced risk does not exist: {risk_id}."
                        )
                    )

                else:

                    findings.append(
                        create_finding(
                            "PASS",
                            register_name,
                            assumption_id,
                            f"Related risk reference is valid: {risk_id}."
                        )
                    )

    return findings



# ---------------------------------------------------------------------
# 10. ASSUMPTION REVIEW LOG VALIDATION
# ---------------------------------------------------------------------

def validate_assumption_review_log(review_records, assumption_records):
    """
    Validate the assumption review log.

    Checks review identifiers, required information, dates,
    verification status transitions and assumption references.

    Parameters
    ----------
    review_records : list
        Records loaded from assumption_review_log.csv.

    assumption_records : list
        Records loaded from assumption_register.csv.

    Returns
    -------
    list
        Validation findings for the assumption review log.
    """

    findings = []
    register_name = "assumption_review_log.csv"

    # Track review identifiers to detect duplicate records.
    seen_ids = set()

    # Build a set of assumption IDs that may be referenced.
    valid_assumption_ids = {
        record.get("assumption_id", "").strip()
        for record in assumption_records
        if record.get("assumption_id", "").strip()
    }

    # Define the fields that every review record must contain.
    # next_review_date is intentionally excluded because it may
    # legitimately remain blank.
    required_fields = [
        "review_id",
        "assumption_id",
        "review_date",
        "review_type",
        "previous_status",
        "new_status",
        "evidence_reference",
        "findings",
        "decision",
        "reviewed_by",
        "approved_by",
    ]

    # Validate every review record independently.
    for record in review_records:

        review_id = record.get("review_id", "").strip()
        assumption_id = record.get("assumption_id", "").strip()

        # ---------------------------------------------------------
        # Step 1: Validate the review identifier.
        # ---------------------------------------------------------

        if not validate_identifier(
            review_id,
            r"REV-ASM-\d{3}-\d{3}"
        ):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    review_id or "UNKNOWN",
                    "Review ID must follow the pattern REV-ASM-###-###."
                )
            )

        elif review_id in seen_ids:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    review_id,
                    "Duplicate review identifier."
                )
            )

        else:

            seen_ids.add(review_id)

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    review_id,
                    "Review identifier is valid and unique."
                )
            )

        # ---------------------------------------------------------
        # Step 2: Validate required information.
        # ---------------------------------------------------------

        findings.extend(
            validate_required_fields(
                record,
                required_fields,
                register_name,
                review_id or "UNKNOWN"
            )
        )

        # ---------------------------------------------------------
        # Step 3: Validate the assumption reference.
        # ---------------------------------------------------------

        if assumption_id not in valid_assumption_ids:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    review_id,
                    f"Referenced assumption does not exist: {assumption_id}."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    review_id,
                    f"Assumption reference is valid: {assumption_id}."
                )
            )

        # ---------------------------------------------------------
        # Step 4: Validate the review date.
        # ---------------------------------------------------------

        review_date = record.get("review_date", "").strip()

        if validate_iso_date(review_date):

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    review_id,
                    "Review date is valid."
                )
            )

        else:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    review_id,
                    "Invalid review_date. Expected YYYY-MM-DD."
                )
            )

        # ---------------------------------------------------------
        # Step 5: Validate previous and new verification statuses.
        # ---------------------------------------------------------

        previous_status = record.get("previous_status", "").strip()
        new_status = record.get("new_status", "").strip()

        for field_name, status_value in [
            ("previous_status", previous_status),
            ("new_status", new_status),
        ]:

            if status_value not in ASSUMPTION_VERIFICATION_STATUSES:

                findings.append(
                    create_finding(
                        "ERROR",
                        register_name,
                        review_id,
                        f"Unrecognised {field_name}: {status_value}."
                    )
                )

            else:

                findings.append(
                    create_finding(
                        "PASS",
                        register_name,
                        review_id,
                        f"{field_name} is valid: {status_value}."
                    )
                )

        # ---------------------------------------------------------
        # Step 6: Validate the optional next review date.
        # ---------------------------------------------------------

        next_review_date = record.get(
            "next_review_date", ""
        ).strip()

        if next_review_date and not validate_iso_date(next_review_date):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    review_id,
                    "Invalid next_review_date. Expected YYYY-MM-DD."
                )
            )

        elif not next_review_date:

            findings.append(
                create_finding(
                    "WARNING",
                    register_name,
                    review_id,
                    "No next review date has been assigned."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    review_id,
                    "Next review date is valid."
                )
            )

    return findings
# ---------------------------------------------------------------------
# DECISION LOG CONTROLLED VOCABULARIES
# ---------------------------------------------------------------------

# Approval status describes the formal state of a decision.
# These values are defined in Decision Log Operating Procedure v1.1.

DECISION_APPROVAL_STATUSES = {
    "Proposed",
    "Pending Approval",
    "Approved",
    "Rejected",
    "Superseded",
    "Withdrawn",
}


# Implementation status describes the progress or operational
# effect of an approved decision.

DECISION_IMPLEMENTATION_STATUSES = {
    "Pending",
    "In progress",
    "Implemented",
    "In effect",
    "Blocked",
    "Not applicable",
}

# ---------------------------------------------------------------------
# 11. DECISION REGISTER VALIDATION
# ---------------------------------------------------------------------

def validate_decision_register(
    decision_records,
    risk_records,
    assumption_records
):
    """
    Validate the project decision register.

    Checks identifiers, required information, dates, controlled
    statuses and cross-references to risks and assumptions.

    Parameters
    ----------
    decision_records : list
        Records loaded from decision_log.csv.

    risk_records : list
        Records loaded from risk_register.csv.

    assumption_records : list
        Records loaded from assumption_register.csv.

    Returns
    -------
    list
        Validation findings for the decision register.
    """

    findings = []
    register_name = "decision_log.csv"

    # Track identifiers to detect duplicate decisions.
    seen_ids = set()

    # Build valid risk and assumption identifiers for cross-checking.
    valid_risk_ids = {
        record.get("risk_id", "").strip()
        for record in risk_records
        if record.get("risk_id", "").strip()
    }

    valid_assumption_ids = {
        record.get("assumption_id", "").strip()
        for record in assumption_records
        if record.get("assumption_id", "").strip()
    }

    # These fields must contain values for every decision.
    # decision_date and alternatives_considered are intentionally
    # excluded because the procedure permits them to be blank.
    required_fields = [
        "decision_id",
        "date_recorded",
        "decision_title",
        "decision_statement",
        "context_and_rationale",
        "decision_maker",
        "approved_by",
        "status",
        "implementation_status",
        "impact",
        "evidence_reference",
    ]

    # Validate each decision independently.
    for record in decision_records:

        decision_id = record.get("decision_id", "").strip()

        # ---------------------------------------------------------
        # Step 1: Validate the decision identifier.
        # ---------------------------------------------------------

        if not validate_identifier(decision_id, r"DEC-\d{3}"):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id or "UNKNOWN",
                    "Decision ID must follow the pattern DEC-###."
                )
            )

        elif decision_id in seen_ids:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    "Duplicate decision identifier."
                )
            )

        else:

            seen_ids.add(decision_id)

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    "Decision identifier is valid and unique."
                )
            )

        # ---------------------------------------------------------
        # Step 2: Validate required information.
        # ---------------------------------------------------------

        findings.extend(
            validate_required_fields(
                record,
                required_fields,
                register_name,
                decision_id or "UNKNOWN"
            )
        )

        # ---------------------------------------------------------
        # Step 3: Validate the date recorded.
        # ---------------------------------------------------------

        date_recorded = record.get("date_recorded", "").strip()

        if validate_iso_date(date_recorded):

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    "Decision recording date is valid."
                )
            )

        else:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    "Invalid date_recorded. Expected YYYY-MM-DD."
                )
            )

        # ---------------------------------------------------------
        # Step 4: Validate the optional decision date.
        # ---------------------------------------------------------

        decision_date = record.get("decision_date", "").strip()

        if decision_date and not validate_iso_date(decision_date):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    "Invalid decision_date. Expected YYYY-MM-DD."
                )
            )

        elif not decision_date:

            # A blank decision date is permitted when the actual date
            # has not been established.
            #
            # Do not invent or infer a decision date merely to complete
            # the register.
            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    "Decision date is blank and has not been inferred."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    "Decision date is valid."
                )
            )

        # ---------------------------------------------------------
        # Step 5: Validate the approval status.
        # ---------------------------------------------------------

        approval_status = record.get("status", "").strip()

        if approval_status not in DECISION_APPROVAL_STATUSES:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    f"Unrecognised decision approval status: {approval_status}."
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    f"Decision approval status is valid: {approval_status}."
                )
            )

        # ---------------------------------------------------------
        # Step 6: Validate the implementation status.
        # ---------------------------------------------------------

        implementation_status = record.get(
            "implementation_status", ""
        ).strip()

        if implementation_status not in DECISION_IMPLEMENTATION_STATUSES:

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    (
                        "Unrecognised implementation status: "
                        f"{implementation_status}."
                    )
                )
            )

        elif implementation_status in {"Pending", "In progress", "Blocked"}:

            findings.append(
                create_finding(
                    "WARNING",
                    register_name,
                    decision_id,
                    (
                        "Decision implementation requires attention: "
                        f"{implementation_status}."
                    )
                )
            )

        else:

            findings.append(
                create_finding(
                    "PASS",
                    register_name,
                    decision_id,
                    (
                        "Implementation status is valid: "
                        f"{implementation_status}."
                    )
                )
            )

        # ---------------------------------------------------------
        # Step 7: Check approval and implementation consistency.
        # ---------------------------------------------------------

        # A decision cannot be implemented before it is approved.
        if (
            implementation_status in {"Implemented", "In effect"}
            and approval_status != "Approved"
        ):

            findings.append(
                create_finding(
                    "ERROR",
                    register_name,
                    decision_id,
                    (
                        "A decision marked Implemented or In effect "
                        "must have Approved status."
                    )
                )
            )

        # ---------------------------------------------------------
        # Step 8: Validate related risk references.
        # ---------------------------------------------------------

        related_risks = record.get("related_risk_ids", "").strip()

        if related_risks:

            referenced_risks = [
                item.strip()
                for item in related_risks.split(";")
                if item.strip()
            ]

            for risk_id in referenced_risks:

                if risk_id not in valid_risk_ids:

                    findings.append(
                        create_finding(
                            "ERROR",
                            register_name,
                            decision_id,
                            f"Referenced risk does not exist: {risk_id}."
                        )
                    )

                else:

                    findings.append(
                        create_finding(
                            "PASS",
                            register_name,
                            decision_id,
                            f"Related risk reference is valid: {risk_id}."
                        )
                    )

        # ---------------------------------------------------------
        # Step 9: Validate related assumption references.
        # ---------------------------------------------------------

        related_assumptions = record.get(
            "related_assumption_ids", ""
        ).strip()

        if related_assumptions:

            referenced_assumptions = [
                item.strip()
                for item in related_assumptions.split(";")
                if item.strip()
            ]

            for assumption_id in referenced_assumptions:

                if assumption_id not in valid_assumption_ids:

                    findings.append(
                        create_finding(
                            "ERROR",
                            register_name,
                            decision_id,
                            (
                                "Referenced assumption does not exist: "
                                f"{assumption_id}."
                            )
                        )
                    )

                else:

                    findings.append(
                        create_finding(
                            "PASS",
                            register_name,
                            decision_id,
                            (
                                "Related assumption reference is valid: "
                                f"{assumption_id}."
                            )
                        )
                    )

    return findings



# ---------------------------------------------------------------------
# 12. CENTRAL GOVERNANCE REGISTER VALIDATION
# ---------------------------------------------------------------------

def validate_all_registers():
    """
    Validate all four project governance registers.

    The function coordinates the individual validators and combines
    their findings into one consolidated validation result.

    Returns
    -------
    list
        Combined PASS, WARNING and ERROR findings.
    """

    findings = []

    # -------------------------------------------------------------
    # Step 1: Define the required schema for each register.
    # -------------------------------------------------------------

    required_schemas = {

        "risk_register.csv": [
            "risk_id",
            "date_raised",
            "category",
            "risk_statement",
            "cause",
            "potential_consequences",
            "evidence_and_rationale",
            "inherent_likelihood",
            "inherent_impact",
            "inherent_score",
            "inherent_level",
            "existing_controls",
            "treatment_approach",
            "treatment_actions",
            "risk_owner",
            "target_date",
            "status",
            "residual_likelihood",
            "residual_impact",
            "residual_score",
            "residual_level",
            "review_date",
            "review_history",
        ],

        "assumption_register.csv": [
            "assumption_id",
            "date_raised",
            "assumption_statement",
            "basis_and_rationale",
            "evidence",
            "verification_method",
            "verification_status",
            "owner",
            "status",
            "consequence_if_false",
            "related_risk_ids",
        ],

        "assumption_review_log.csv": [
            "review_id",
            "assumption_id",
            "review_date",
            "review_type",
            "previous_status",
            "new_status",
            "evidence_reference",
            "findings",
            "decision",
            "reviewed_by",
            "approved_by",
            "next_review_date",
        ],

        "decision_log.csv": [
            "decision_id",
            "date_recorded",
            "decision_date",
            "decision_title",
            "decision_statement",
            "context_and_rationale",
            "alternatives_considered",
            "decision_maker",
            "approved_by",
            "status",
            "implementation_status",
            "impact",
            "related_risk_ids",
            "related_assumption_ids",
            "evidence_reference",
        ],
    }

    # -------------------------------------------------------------
    # Step 2: Load all four registers.
    # -------------------------------------------------------------

    loaded_registers = {}

    for register_name in required_schemas:

        file_path = REGISTER_DIR / register_name

        headers, records = load_csv_register(file_path)

        loaded_registers[register_name] = {
            "headers": headers,
            "records": records,
        }

        # Validate the register's column structure.
        schema_findings = validate_required_columns(
            headers,
            required_schemas[register_name],
            register_name
        )

        findings.extend(schema_findings)

    # -------------------------------------------------------------
    # Step 3: Check whether each register has a valid schema.
    # -------------------------------------------------------------

    schema_validity = {}

    for register_name in required_schemas:

        schema_validity[register_name] = not any(
            finding["severity"] == "ERROR"
            and finding["register"] == register_name
            for finding in findings
        )

    # Retrieve the records for easier reference.
    risks = loaded_registers["risk_register.csv"]["records"]
    assumptions = loaded_registers["assumption_register.csv"]["records"]
    reviews = loaded_registers["assumption_review_log.csv"]["records"]
    decisions = loaded_registers["decision_log.csv"]["records"]

    # -------------------------------------------------------------
    # Step 4: Validate the risk register.
    # -------------------------------------------------------------

    if schema_validity["risk_register.csv"]:

        methodology = load_methodology()

        findings.extend(
            validate_risk_register(
                risks,
                methodology
            )
        )

    # -------------------------------------------------------------
    # Step 5: Validate the assumption register.
    # -------------------------------------------------------------

    # Risk references can only be checked reliably when the risk
    # register has a valid structure.
    if (
        schema_validity["assumption_register.csv"]
        and schema_validity["risk_register.csv"]
    ):

        findings.extend(
            validate_assumption_register(
                assumptions,
                risks
            )
        )

    # -------------------------------------------------------------
    # Step 6: Validate the assumption review log.
    # -------------------------------------------------------------

    if (
        schema_validity["assumption_review_log.csv"]
        and schema_validity["assumption_register.csv"]
    ):

        findings.extend(
            validate_assumption_review_log(
                reviews,
                assumptions
            )
        )

    # -------------------------------------------------------------
    # Step 7: Validate the decision register.
    # -------------------------------------------------------------

    # Decision cross-references depend on both the risk and
    # assumption registers having valid schemas.
    if (
        schema_validity["decision_log.csv"]
        and schema_validity["risk_register.csv"]
        and schema_validity["assumption_register.csv"]
    ):

        findings.extend(
            validate_decision_register(
                decisions,
                risks,
                assumptions
            )
        )

    # -------------------------------------------------------------
    # Step 8: Return the consolidated validation findings.
    # -------------------------------------------------------------

    return findings


