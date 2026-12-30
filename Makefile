PY ?= python
test:
	$(PY) -m pytest -q tests
mock:
	$(PY) kaggle_run.py --mock --out data_mock && $(PY) -m pivot.theory_sim figs_mock && $(PY) -m pivot.analyze --data data_mock --figs figs_mock --results RESULTS_mock.md
smoke:
	$(PY) kaggle_run.py --config config_smoke.yaml --out data_smoke --cpu && $(PY) -m pivot.analyze --config config_smoke.yaml --data data_smoke --figs figs_smoke --results RESULTS_smoke.md
kaggle:
	$(PY) kaggle/push.py
analyze:
	$(PY) -m pivot.analyze --data data --figs figs
theory:
	$(PY) -m pivot.theory_sim figs
