# Development tasks. Run `make help` for the list.
PYTHON     ?= python3
NODE       ?= node
VENV       ?= .venv
RUFF       ?= $(VENV)/bin/ruff
PDF_PYTHON ?= $(VENV)/bin/python
JS         := $(wildcard site/js/*.js site/js/content/*.js)

.PHONY: help setup setup-pdf run build test lint format pdf publish

help: ## List the tasks
	@grep -E "^[a-z-]+:.*## " $(MAKEFILE_LIST) | sed -E "s/:.*## /\t/"

setup: ## Create .venv with the lint tools (requirements-dev.txt)
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/pip install -r requirements-dev.txt

setup-pdf: setup ## Also install WeasyPrint for building the PDFs (needs Pango)
	$(VENV)/bin/pip install -r requirements-pdf.txt

run: ## Serve the site locally and run code with your own Python
	$(PYTHON) start.py

build: ## Regenerate site/js/content from tools/ (checks every answer with Python)
	$(PYTHON) tools/examstyle.py
	$(PYTHON) tools/analytical.py

test: ## Run the Python and Node tests
	$(PYTHON) -m unittest discover -s tests
	$(NODE) --test tests/

lint: ## ruff check + format check, and a syntax check of every site script
	$(RUFF) check .
	$(RUFF) format --check .
	@for f in $(JS); do $(NODE) --check $$f || exit 1; done

format: ## Format the Python code
	$(RUFF) format .

pdf: ## Build both cheat sheet PDFs into cheatsheets/
	$(PYTHON) -I cheatsheets/build_cheatsheet1.py
	$(PYTHON) -I cheatsheets/build_cheatsheet10.py
	cd cheatsheets && $(abspath $(PDF_PYTHON)) print_weasy.py cs1342-cheatsheet-1sheet.html cs1342-cheatsheet-1sheet.pdf
	cd cheatsheets && $(abspath $(PDF_PYTHON)) print_weasy.py cs1342-cheatsheet-10.html cs1342-cheatsheet-10.pdf

publish: ## Copy the built PDFs into site/downloads and update their dates
	$(PYTHON) tools/publish_cheatsheets.py
