

dist:
	pip install pyinstaller && pip install pyinstaller status-report.py


.venv:
	python3 -m venv .venv


install_deps: .venv
	source .venv/bin/activate && pip install -r requirements.txt
