from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.product import ProductRequest
from app.services.preprocessing import preprocess_text
from app.services.generation import generate_product_info
from app.services.export import create_json_output


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="Product Information Extraction",
    description="Extract structured product information using Gemini",
    version="1.0.0"
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "templates" / "index.html")


@app.post("/api/extract")
def extract_product(request: ProductRequest):

    if not request.comment.strip():
        raise HTTPException(
            status_code=400,
            detail="Product description cannot be empty."
        )

    if not request.api_key.strip():
        raise HTTPException(
            status_code=400,
            detail="API Key is required."
        )

    try:
        cleaned_text = preprocess_text(request.comment)

        product_info = generate_product_info(
            comment=cleaned_text,
            api_key=request.api_key
        )

        result = create_json_output(
            original_text=request.comment,
            product_info=product_info
        )

        return result

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Product extraction failed. Please check your API Key, quota, and try again."
        )