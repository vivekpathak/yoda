SHELL=/bin/bash

dist:
	source .venv/bin/activate && pyinstaller -F status-report.py


.venv:
	python3 -m venv .venv


deps: .venv
	source .venv/bin/activate && pip install -r requirements.txt

clean :
	rm -rf dist *.pyc
