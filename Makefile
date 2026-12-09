# ====================================================
# Online Retail Business Analytics
# Project automation commands
# ====================================================

# Python interpreter
# Using the project virtual environment ensures that commandsn
# run with the project's installed dependencies. 
PYTHON ?= .venv/bin/python

# Centralize the pytest command so it can be reused.
PYTEST = $(PYTHON) -m pytest 

# ===========================================================
# Declare targets that do not represent actual files.
# This prevents conflicts with file haaving the same names.
# ===========================================================

.PHONY: help test test-config test-registers validate-registers check
# ===========================================================
# HELP
# Display available Makefile commands.
# Add new targets to this list as  the project grows
# ===========================================================
help:
	@echo " Available project commands:"
	@echo " make help           - Display available commands."
	@echo " make test           - Run all project tests."
	@echo " make test-config 	- Run configuration tests only."
	@echo " make check  		- Run pip check."
	@echo " make test-registers   - Run governance register validation tests."
	@echo " make validate-registers - Validate all governance registers."

# ===============================================================
# TESTING
# ===============================================================
# Run every test inside the tests/ directory.
# -v displays individual test name and their results.
test:
	$(PYTEST) tests/ -v

# Run only the configuration module tests.
# Useful when modifying scr/configuration.py
test-config:
	$(PYTEST) tests/test_configuration.py -v 

# Run only the governance register validation tests.
# Useful when modifying src/register_validation.py.
test-registers:
	$(PYTEST) tests/test_register_validation.py -v

# Validate all project governance registers.
# Reports PASS, WARNING and ERROR findings.
validate-registers:
	$(PYTHON) scripts/validate_registers.py


check:
	$(PYTHON) -m pip check
# ==============================================================
# FUTURE COMMANDS
# ==============================================================

# Examples of commands you may add as the project develops:
#
# install:
# 		$(PYTHON) -m pip install -r requirements.txt
#
# format:
# 	$(PYTHON) -m black src/ tests/
#
# lint:
# 	$(PYTHON) -m flake8 src/ tests/
#
# notebook:
# 	$(PYTHON) -m jypyter notebook
#
# clean:
# 	rm -rf .pytest_cache
