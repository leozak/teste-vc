from fastapi import APIRouter, HTTPException, JSONResponse
from ..models.extract import ExtractRequest
from ..services.scraper import fetch_and_extract_text
from ..services.cache import extract_cache

router = APIRouter()

@router.post("/api/extract")
async def extract(request: ExtractRequest):
    # Check cache first
    cached = extract_cache.get(request.url)
    if cached:
        return {"content": cached}

    # Perform extraction
    text = fetch_and_extract_text(str(request.url))
    if text is None:
        return JSONResponse(
    status_code=502,
    content={"errors": [{"code": "fetch_failed", "detail": "Failed to fetch or parse the URL"}]},
)

    # Store in cache and return
    extract_cache.set(str(request.url), text)
    return {"content": text}
