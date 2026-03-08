# Story 1.2: Backend URL Validation and Content Extraction API

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a system,
I need to validate incoming URLs and extract clean textual content from web pages,
so that only valid, accessible pages are processed.

## Acceptance Criteria

1. **Valid URL handling** – When a POST request to `/api/extract` includes a well‑formed HTTP/HTTPS URL, the endpoint validates the URL format using Pydantic and returns a **200** response with the extracted text.
2. **Invalid URL handling** – When the request contains an invalid or non‑HTTP URL, the endpoint returns a **400** error following the JSON:API error format with a clear message indicating the validation issue.
3. **Extraction failure handling** – If the URL cannot be fetched (timeout, 404, network error), the endpoint returns a **502** error with an appropriate error description.
4. **Caching** – Successful extractions are cached for **5 minutes** to avoid repeated network calls for the same URL.
5. **Security** – The endpoint must not expose internal errors or stack traces; all error messages are sanitized.

## Tasks / Subtasks

- [x] Task 1: Implement FastAPI route `/api/extract` in `backend/app/routes/extract.py`.
  - [x] Subtask 1.1: Define request schema with Pydantic (field `url: HttpUrl`).
  - [x] Subtask 1.2: Add URL validation logic leveraging Pydantic built‑in validators.
  - [x] Subtask 1.3: Integrate BeautifulSoup scraper (`backend/app/services/scraper.py`) to fetch and clean page text.
  - [x] Subtask 1.4: Implement caching layer (in‑memory LRU cache) with 5‑minute TTL.
  - [x] Subtask 1.5: Return JSON response `{ "content": "..." }` on success.
- [ ] Task 2: Add error handling to return proper JSON:API error objects for **400** and **502** cases.
- [x] Task 3: Write unit tests for the endpoint covering:
  - Valid URL (200 response, content returned).
  - Invalid URL format (400 error).
  - Extraction failure (502 error).
  - Cache hit scenario (second request returns cached result).
- [ ] Task 4: Update documentation (`docs/api.md`) with endpoint specification and examples.

## Dev Notes

- **Architecture:** Follow backend service pattern – route files in `backend/app/routes/`, business logic in `backend/app/services/`.
- **Testing:** Use `pytest` + `httpx.AsyncClient` for async endpoint testing; mock external HTTP requests with `responses` or `httpx-mock`.
- **Styling:** Not applicable (backend).

### Project Structure Notes

- Alignment with unified project structure (paths, modules, naming).
- No conflicts detected.

### References

- Architecture Decision Document (`architecture.md`): Section *Backend Architecture*.
- Epics file (`epics.md`): Story 1.2 details.

## Dev Agent Record

### Agent Model Used

{{agent_model_name_version}}

### Debug Log References

- None (initial creation).

### Completion Notes List

- Story file created with full context for implementation.

### File List

- `backend/app/models/extract.py`
- `backend/app/services/scraper.py`
- `backend/app/services/cache.py`
- `backend/app/routes/extract.py`
- `backend/app/main.py`
- `backend/tests/test_extract.py`
