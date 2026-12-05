# msai6320-paper-presentation
MSAI6320 NLP: paper presentation notebook (The Illusion of Thinking)

## Running the presentation

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m jupyter lab presentation.ipynb
```

The notebook carries the saved experiment results inside it, so no model is needed. Run all cells first (the replay controls need a live kernel).
Raw results are in `results/export/`; the experiment scripts are in `experiments/`.
