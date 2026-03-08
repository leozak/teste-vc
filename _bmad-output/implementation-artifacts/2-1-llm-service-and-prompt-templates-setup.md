# Story 2.1: LLM Service and Prompt Templates Setup

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a developer,
I want a configurable LLM service with versioned prompt templates,
so that we can generate high-quality summaries and posts consistently and adjust prompts easily.

## Acceptance Criteria

1. Given the LLM service is initialized, when I call `generate_summary(content: string)`, then it returns a concise summary of the content (max 200 tokens) and uses the prompt template `v1-summarize`.
2. Given I call `generate_posts(content: string, context: string, count: int = 6)`, then it returns an array of exactly `count` posts, each post under 280 characters, contextually relevant to the content, and uses the prompt template `v1-posts`.
3. Given the prompt template version is updated, when a new version is deployed, then the service uses the new template without code changes and previous cached results remain valid for their TTL.
4. Given the LLM API fails (rate limit, network error), when a generation request is made, then the service retries with exponential backoff (1s, 2s, 4s) up to 3 attempts and if all retries fail, raises a `LLMError` with structured error info.

## Tasks / Subtasks

- [ ] Implement LLM service wrapper with methods `generate_summary` and `generate_posts` (AC: 1,2)
  - [ ] Add prompt template files for `v1-summarize` and `v1-posts`
  - [ ] Write unit tests for both methods covering success and error cases
- [ ] Implement template version detection and hot-reload mechanism (AC: 3)
  - [ ] Add caching layer respecting TTL and invalidation on template change
- [ ] Implement exponential backoff retry logic for LLM API calls (AC: 4)
  - [ ] Create custom error class `LLMError`
  - [ ] Write integration tests simulating API failures

## Dev Notes

- Relevant architecture patterns and constraints: Backend service in `backend/llm_service/` using LangChain and Groq integration, async HTTP calls, environment variable `LLM_API_KEY`.
- Source tree components to touch: `backend/app/routers/generate.py`, `backend/services/llm_service.py`, prompt template files under `backend/prompts/`.
- Testing standards summary: Use `pytest` with `pytest-asyncio` for async functions, mock external LLM API with `respx` or similar.

### Project Structure Notes

- Alignment with unified project structure (paths, modules, naming) – place new service under `backend/services/` and expose via router.
- Detected conflicts or variances (with rationale): Ensure existing `backend/services/` naming does not clash; if a `llm_service` already exists, extend rather than duplicate.

### References

- Source: epics.md#Story-2.1-LLM-Service-and-Prompt-Templates-Setup
- Architecture notes: architecture.md#LLM‑integration-section (if applicable)

## Dev Agent Record

### Agent Model Used

{{agent_model_name_version}}

### Debug Log References

N/A

### Completion Notes List

- Story file generated and placed in implementation‑artifacts.
- Sprint status to be updated accordingly.

### File List

- 2-1-llm-service-and-prompt-templates-setup.md