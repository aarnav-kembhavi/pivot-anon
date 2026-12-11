PY ?= python
test:
	$(PY) -m pytest -q tests
mock:
	$(PY) kaggle_run.py --mock --out data_mock && $(PY) -m pivot.theory_sim figs_mock && $(PY) -m pivot.analyze --data data_mock --figs figs_mock --results RESULTS_mock.md
analyze:
	$(PY) -m pivot.analyze --data data --figs figs
theory:
	$(PY) -m pivot.theory_sim figs
