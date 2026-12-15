# Diabetes Classification API

This educational example trains a logistic-regression classifier on the publicly
available Pima Indians diabetes dataset. It is not a medical diagnostic tool.

## Run locally

From this directory, install the dependencies and start the API:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn api:app --reload
```

The API downloads the dataset when it starts, so an internet connection is
required. Interactive API documentation is available at
<http://127.0.0.1:8000/docs>.

## Test with Postman

Create a `POST` request to `http://127.0.0.1:8000/predict`, set
`Content-Type` to `application/json`, and use this raw JSON body:

```json
{
  "pregnancies": 2,
  "glucose": 120,
  "blood_pressure": 70,
  "skin_thickness": 25,
  "insulin": 80,
  "bmi": 28.5,
  "diabetes_pedigree_function": 0.5,
  "age": 30
}
```

A successful response includes the predicted outcome and the model's estimated
diabetes probability.

## Run the Streamlit frontend

Start FastAPI in one terminal:

```powershell
.\venv\Scripts\python.exe -m uvicorn api:app --reload
```

In a second terminal, start Streamlit:

```powershell
.\venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit (usually
<http://localhost:8501>). The frontend sends the entered values to the FastAPI
`POST /predict` endpoint. Keep FastAPI running while using the frontend.
