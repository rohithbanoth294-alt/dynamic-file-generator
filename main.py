# Dynamic File Generator Application
# Excel generation feature development
from fastapi import FastAPI
from fastapi.responses import FileResponse
from file_generator import generate_file
from schemas import FileGenerationRequest

app = FastAPI(
    title="Dynamic File Generator API",
    description="Generate downloadable CSV, Excel, and PDF files from JSON data.",
    version="1.0.0",
)
@app.get("/")
def home():
    return {
        "message": "Welcome to the Dynamic File Generator API",
        "docs": "/docs",
        "supported_formats": ["csv", "excel", "pdf"],
    }
@app.post("/generate-file")
def create_file(request: FileGenerationRequest):
    file_path = generate_file(request)
    return FileResponse(
        path=file_path,
        filename=file_path.name,
    )
