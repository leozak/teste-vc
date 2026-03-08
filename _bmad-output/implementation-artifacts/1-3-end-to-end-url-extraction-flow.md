# Story 1.3: End-to-End URL Extraction Flow

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a user,
I want to submit a URL and see the extracted content displayed on the page,
so that I can proceed to generate posts from the page content.

## Acceptance Criteria

1. User can enter a URL in the input field and click an **Extract** button.
2. While the extraction request is in progress, a loading spinner is shown and the button is disabled.
3. On success, the extracted content appears in a readable format.
4. The UI updates the state (e.g., Zustand store) with the extracted text so subsequent generation steps can access it.
5. If extraction fails (network error, invalid URL, etc.), an error toast is displayed with a clear actionable message and the input field is refocused.

## Tasks / Subtasks

- [x] Task 1: Wire up the **Extract** button to call the backend `/api/extract` endpoint.
  - [x] Subtask 1.1: Add an async handler in the frontend (e.g., `useExtract` hook) that sends the POST request.
  - [x] Subtask 1.2: Show a loading indicator while awaiting the response.
  - [x] Subtask 1.3: On success, store the extracted content in the global state (Zustand) and display it in the UI.
  - [x] Subtask 1.4: On error, dispatch a toast with the error message and focus the input field.
- [x] Task 2: Update the UI component hierarchy to include a section for displaying extracted content.
  - [x] Subtask 2.1: Create a new component `ExtractedContent` that reads from the store and renders the text.
  - [x] Subtask 2.2: Add placeholder skeleton UI for the loading state.
- [x] Task 3: Write integration tests for the end‑to‑end extraction flow (using Vitest).
  - [x] Subtask 3.1: Simulate a user entering a URL and clicking **Extract**.
  - [x] Subtask 3.2: Mock the backend response to return sample content.
  - [x] Subtask 3.3: Verify that the content appears and the loading spinner disappears.

## Dev Notes

- **Architecture:** Follow the existing frontend patterns – use `src/components/url/UrlInput.tsx` for the input and add a new `src/components/extraction/ExtractedContent.tsx` component.
- **Testing:** Use Vitest for unit tests of the hook, and Vitest for the UI integration test.
- **Styling:** Re‑use Tailwind utility classes for the spinner (`animate-spin`) and error toasts.

### Project Structure Notes

- Alignment with unified project structure (paths, modules, naming).
- No conflicts detected.

### References

- Architecture Decision Document (`architecture.md`): Section *Frontend Interaction Flow*.
- Epics file (`epics.md`): Story 1.3 details.

## Dev Agent Record

### Agent Model Used

{{agent_model_name_version}}

### Debug Log References

- None (initial creation).

### Completion Notes List

- Story file created with full context for implementation.

### File List

- frontend/src/components/extraction/ExtractionView.tsx
- frontend/src/hooks/useExtract.ts
- frontend/src/hooks/useExtract.test.ts
- frontend/src/components/extraction/ExtractionView.test.tsx
- frontend/src/store/extractStore.ts
- frontend/src/App.tsx
- backend/app/routes/extract.py
- docs/end-to-end.md
- frontend/package.json
- frontend/package-lock.json
- _bmad-output/implementation-artifacts/1-3-end-to-end-url-extraction-flow.md