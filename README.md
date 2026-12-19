# Customer Review Sentiment Analyzer

A React app and FastAPI service for classifying review text as positive or negative. The service vectorizes text with a TF-IDF vocabulary of unigrams and bigrams, then applies logistic regression.

## Run locally

From the repository root, with Python 3.11+ and [uv](https://docs.astral.sh/uv/) installed:

```sh
uv sync --locked
uv run uvicorn main:app --port 8000
```

In a second terminal, use Node.js 22.12+ and run:

```sh
cd frontend
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open <http://localhost:5173> and submit a review. The UI calls `http://127.0.0.1:8000/predict`. API docs are at <http://127.0.0.1:8000/docs>.

## Training and evaluation

The [training notebook](model_training.ipynb) uses a local `IMDB Dataset.csv` with `review` and `sentiment` columns. Install Jupyter in the project environment to rerun it. The original exercise excludes reviews containing digits. It then normalizes text, removes duplicate reviews and splits the remaining 21,794 examples using stratification and seed 42. Only the 17,435 training examples determine the 8,000-term vocabulary.

| Classifier | Accuracy on 4,359 validation reviews | Positive-class F1 |
| --- | ---: | ---: |
| Logistic regression | 87.70% | 0.8845 |
| Multinomial naïve Bayes | 86.49% | 0.8730 |
| Decision tree | 71.71% | 0.7685 |

The notebook also inspects word weights and errors on reviews containing contrast words such as “but”. These scores describe the rerun on filtered movie reviews. Performance on general customer feedback is unknown.

## Serving the model

The API and notebook share [text cleaning](preprocessing.py). The API loads the fitted model and vectorizer from the validation run above, saved at the repository root with scikit-learn 1.9.0. The notebook writes a new pair under `artifacts/`. Replace both files together after retraining. Only load trusted joblib files. The dataset and review text are excluded.

Run `uv run python -m unittest discover -s tests` for smoke checks.
