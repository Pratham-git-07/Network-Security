
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from io import BytesIO
import pandas as pd
import joblib
import uuid

app = FastAPI(title="Network Security - Phishing Detection")

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_ROOT / "Artifacts" / "trained" / "model.pkl"
OUTPUT_DIR = PROJECT_ROOT / "prediction_output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

templates = Jinja2Templates(directory=str(PROJECT_ROOT / "templates"))

# Load model
model = joblib.load(MODEL_PATH)

EXPECTED_FEATURES = list(model.feature_names_in_)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request, file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a CSV file.")

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(status_code=400, detail="Uploaded CSV is empty.")

        input_df = pd.read_csv(BytesIO(contents))

        if input_df.empty:
            raise HTTPException(status_code=400, detail="CSV contains no records.")

        prediction_df = input_df.drop(
            columns=["CLASS_LABEL", "id"],
            errors="ignore"
        )

        missing_features = [
            col for col in EXPECTED_FEATURES
            if col not in prediction_df.columns
        ]

        if missing_features:
            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "error": f"Missing required features: {', '.join(missing_features)}"
                },
                status_code=400
            )

        prediction_df = prediction_df[EXPECTED_FEATURES]

        predictions = model.predict(prediction_df)

        output_df = input_df.copy()
        output_df["predicted_class"] = predictions

        output_filename = f"prediction_{uuid.uuid4().hex}.csv"
        output_path = OUTPUT_DIR / output_filename

        output_df.to_csv(output_path, index=False)

        return templates.TemplateResponse(
            "result.html",
            {
                "request": request,
                "total_records": len(output_df),
                "output_filename": output_filename
            }
        )

    except HTTPException:
        raise

    except Exception as e:
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "error": f"Prediction failed: {str(e)}"
            },
            status_code=500
        )


@app.get("/download/{filename}")
async def download(filename: str):

    # Prevent directory traversal and allow only generated CSV files
    if Path(filename).name != filename or not filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Invalid filename.")

    file_path = OUTPUT_DIR / filename

    if not file_path.is_file():
        raise HTTPException(status_code=404, detail="Output file not found.")

    return FileResponse(
        path=file_path,
        filename="output.csv",
        media_type="text/csv"
    )
