# Customer Review Sentiment Analyzer

A React app and FastAPI service for classifying review text as positive or negative. The service vectorizes text with a saved transformer and passes it to a serialized scikit-learn classifier.

## Run locally

From the repository root, with Python 3.11+ and [uv](https://docs.astral.sh/uv/) installed:

```sh
uv sync
uv run uvicorn main:app --port 8000
```

In a second terminal, use Node.js 22.12+ and run:

```sh
cd frontend
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open <http://localhost:5173> and submit a review. The UI calls `http://127.0.0.1:8000/predict`. API docs are at <http://127.0.0.1:8000/docs>.

The saved model and vectorizer support inference. The checked-in training notebook is empty, so training data, evaluation, and retraining steps are unavailable here.
