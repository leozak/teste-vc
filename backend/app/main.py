from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv
from fastapi.exceptions import RequestValidationError

# Load environment variables from .env if present
load_dotenv()

app = FastAPI(title="Teste Backend")

# Exception handler for JSON:API validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={"errors": [{"code": "invalid_url", "detail": "Invalid URL supplied"}]},
    )

# Configure CORS to allow frontend origin
origins = ["http://localhost:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health_check():
    return JSONResponse(content={"status": "ok"})

# Include API routers
from .routes import extract
app.include_router(extract.router)
