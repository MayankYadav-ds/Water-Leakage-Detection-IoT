# Smart Water Leakage Detection and Prediction System

This workspace now contains a complete end-to-end smart water monitoring stack with:

- CSV-based ML training
- FastAPI real-time IoT ingestion
- SQLite persistence
- AI leak prediction and anomaly scoring
- automatic valve control decisions
- alert management
- PDF report generation
- React + Vite dashboard
- Google Maps segment visualization

## Project structure

```text
.
├── backend/
│   ├── main.py
│   ├── model.py
│   ├── database.py
│   ├── reporting.py
│   ├── sample_data.py
│   ├── schemas.py
│   ├── train_model.py
│   ├── requirements.txt
│   ├── artifacts/
│   ├── data/
│   └── reports/
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── .env.example
│   ├── public/
│   └── src/
└── requirements.txt
```

## Backend features

- Loads CSV data with pandas
- fills missing values using forward fill and backward fill
- engineers pressure, flow, lag, rolling, vibration, and trend features
- trains:
  - `RandomForestClassifier` when `leak_label` exists
  - `IsolationForest` when `leak_label` is missing
- saves:
  - `backend/artifacts/leak_model.pkl`
  - `backend/artifacts/scaler.pkl`
  - `backend/artifacts/model_metadata.json`
- stores live predictions in SQLite
- raises alerts when leak probability is above `0.80`
- computes severity as `LOW`, `MEDIUM`, or `HIGH`
- returns valve control actions through API
- generates PDF reports through `GET /generate-report`

## API endpoints

- `POST /sensor-data`
- `POST /control-valve`
- `GET /data`
- `GET /alerts`
- `GET /dashboard`
- `GET /generate-report`
- `GET /health`

## Frontend features

- live telemetry table
- pressure and flow charts with Recharts
- leak probability trend
- alert panel
- valve control card
- Google Maps segment markers
- dark, responsive command-center UI

## 1. Install backend dependencies

```bash
python -m pip install -r requirements.txt
```

## 2. Train the model from CSV

If you already have your own CSV:

```bash
python -m backend.train_model --csv backend/data/your_dataset.csv
```

If you want a working sample dataset generated automatically:

```bash
python -m backend.train_model --generate-sample
```

This will create a realistic CSV in `backend/data/sample_training_data.csv` and train the model artifacts.

## 3. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload
```

Backend base URL:

```text
http://127.0.0.1:8000
```

## 4. Start the React dashboard

Inside `frontend/.env`, add:

```text
VITE_API_BASE_URL=http://127.0.0.1:8000
VITE_GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

Then run:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://127.0.0.1:5173
```

## Example sensor ingestion payload

```json
{
  "timestamp": "2026-04-13T14:30:00",
  "pressure": 61.4,
  "flow_rate": 39.2,
  "vibration": 0.92,
  "temperature": 26.8,
  "pipe_segment_id": 3
}
```

## Example usage flow

1. Train the model with your CSV or the generated sample CSV.
2. Start the FastAPI server.
3. Send sensor data to `POST /sensor-data`.
4. Open the React dashboard.
5. Review live telemetry, leak alerts, valve actions, and the segment map.
6. Download a PDF from `GET /generate-report`.

## Notes

- The backend auto-generates and trains a sample CSV on startup if no model artifacts exist yet.
- The dashboard works without the mobile app already present in the repo.
- Google Maps requires a valid API key for the live map component.
