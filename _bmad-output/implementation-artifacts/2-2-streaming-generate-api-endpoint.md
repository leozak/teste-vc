# Story 2.2: Streaming Generate API Endpoint

Status: ready-for-dev

## Story

As a **frontend client**,
I want to **stream generated posts incrementally via Server‑Sent Events**,
so that I have **immediate visual feedback while posts are generated**.

## Acceptance Criteria

1. **POST `/api/generate`** with valid extracted content returns a `text/event-stream` response.
2. The response sends an initial **`summary`** event containing the page summary.
3. It then sends individual **`post`** events for each of the 6 posts with payload `{post, index}`.
4. A final **`done`** event is sent after all posts are streamed.
5. Each SSE event is correctly formatted as JSON (`event: <type>\ndata: <json>\n\n`).
6. If the client disconnects, the server stops streaming and releases resources.
7. If the LLM service errors mid‑stream, the server emits an **`error`** event with `{code, message}` and closes the stream gracefully.
8. Concurrent requests are isolated per connection and respect the rate limit of **60 req/min per IP**.
9. Proper logging of errors with request IDs is performed.

## Tasks / Subtasks

- [ ] **Task 1 – Implement endpoint** (AC: #)
  - [ ] Subtask 1.1: Define FastAPI route `/api/generate` returning `EventSourceResponse`.
  - [ ] Subtask 1.2: Integrate LLM service call and stream `summary` then `post` events.
- [ ] **Task 2 – Error handling & cleanup** (AC: #)
  - [ ] Subtask 2.1: Detect client disconnects and cancel streaming.
  - [ ] Subtask 2.2: Catch LLM errors, emit `error` SSE event, log with request ID.
- [ ] **Task 3 – Rate limiting & concurrency** (AC: #)
  - [ ] Subtask 3.1: Apply `slowapi` limit of 60 req/min per IP.
  - [ ] Subtask 3.2: Ensure each connection gets isolated stream context.

## Dev Notes

- **Architecture patterns:** Use FastAPI with `EventSourceResponse` (from `sse-starlette`). Ensure CORS allows frontend origin.
- **Performance:** Stream events as soon as they are ready to minimize latency; keep first `summary` event under 1 s.
- **Security:** Validate input payload schema with Pydantic. Sanitize any generated content before sending.
- **Testing:** Add unit tests for SSE formatting and integration tests for client disconnect handling.

### Project Structure Notes

- Backend endpoint file: `backend/app/routes/generate.py`.
- Add corresponding service layer in `backend/app/services/generation.py`.
- Register route in `backend/app/main.py`.
- Update OpenAPI docs to reflect SSE response schema.

### References

- **Source:** _bmad-output/planning-artifacts/epics.md#Story 2.2: Streaming Generate API Endpoint_

## Dev Agent Record

### Agent Model Used

{{agent_model_name_version}}

### Debug Log References

N/A

## Completion Notes List

- Story context generated with full acceptance criteria and dev guidance.

## File List

- `2-2-streaming-generate-api-endpoint.md` (this file)
