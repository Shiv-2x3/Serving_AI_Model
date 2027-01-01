# Insurance Premium Category Prediction

This project predicts an insurance premium category from a person's demographic,
financial, and lifestyle details. It includes a FastAPI prediction service, a
Streamlit web interface, and a notebook for preparing and training the model.

## Project files

- `main.py` - FastAPI service, input validation, and prediction endpoint.
- `Frontend.py` - Streamlit interface that sends inputs to the API.
- `model.pkl` - trained scikit-learn model loaded by the API.
- `insurance.csv` - dataset used in the training notebook.
- `Building_model.ipynb` - feature engineering, model training, and serialization.

## Requirements

Use Python with support for the project dependencies. Install the application
packages with:

```bash
python -m pip install fastapi "uvicorn[standard]" pandas "pydantic>=2" scikit-learn streamlit requests
```

The API expects `model.pkl` to be in the same directory as `main.py`.

## Run locally

Start the API from the project directory:

```bash
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API
documentation is available at `http://127.0.0.1:8000/docs`.

In another terminal, start the Streamlit interface:

```bash
streamlit run Frontend.py
```

By default, the interface sends prediction requests to
`http://127.0.0.1:8000/predict`. To use another API address, set
`PREDICTION_API_URL` before starting Streamlit:

```bash
PREDICTION_API_URL=http://127.0.0.1:8000/predict streamlit run Frontend.py
```

## API

### `GET /health`

Returns a simple health check:

```json
{"status": "ok"}
```

### `POST /predict`

Example request:

```json
{
  "age": 30,
  "weight": 65,
  "height": 1.7,
  "income_lpa": 10,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

`height` is in meters, `weight` is in kilograms, and `income_lpa` is annual
income in lakhs per annum. `occupation` must be one of `retired`, `freelancer`,
`student`, `government_job`, `business_owner`, `unemployed`, or `private_job`.
The API validates the input and derives BMI, age group, lifestyle risk, and city
tier before passing model features to the classifier.

The response contains the predicted category:

```json
{"predicted_category": "<predicted category>"}
```

## Model workflow

`Building_model.ipynb` reads `insurance.csv`, derives BMI, age group, lifestyle
risk, and city tier features, and trains a preprocessing-and-classification
pipeline. The notebook saves the trained model as `model.pkl`, which the API
loads when it starts.
