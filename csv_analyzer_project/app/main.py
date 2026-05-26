from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pandas as pd
import matplotlib.pyplot as plt
import uuid
from pathlib import Path

app = FastAPI(title="CSV Analyzer")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
TEMPLATE_DIR = BASE_DIR / "templates"

STATIC_DIR.mkdir(exist_ok=True)
TEMPLATE_DIR.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATE_DIR)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.post("/upload", response_class=HTMLResponse)
async def upload_file(request: Request, file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    stats = df.describe(include='all').to_html(classes="table")

    numeric_cols = df.select_dtypes(include='number').columns

    chart_path = None

    if len(numeric_cols) > 0:
        plt.figure(figsize=(6, 4))
        df[numeric_cols[0]].plot(kind='hist')
        filename = f"{uuid.uuid4()}.png"
        chart_path = f"/static/{filename}"
        plt.savefig(STATIC_DIR / filename)
        plt.close()

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "request": request,
            "table": df.head(20).to_html(classes="table"),
            "stats": stats,
            "chart": chart_path
        }
    )