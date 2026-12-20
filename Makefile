PYTHON ?= python

.PHONY: validate test integrity demo

validate:
	$(PYTHON) scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json

test:
	$(PYTHON) -m unittest discover -s scripts/tests -v

integrity:
	$(PYTHON) scripts/check_repo.py

# Open the offline demo in your default browser (Windows/macOS/Linux).
demo:
	$(PYTHON) -c "import webbrowser, pathlib; webbrowser.open(pathlib.Path('demo/hui-yuan-tu/app/index.html').resolve().as_uri())"
