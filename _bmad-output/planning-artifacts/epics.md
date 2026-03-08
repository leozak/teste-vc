---
stepsCompleted: [1, 2, 3, 4]
inputDocuments: ['prd.md', 'architecture.md']
---

# teste - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for teste, decomposing the requirements from the PRD, Architecture into implementable stories.

## Requirements Inventory

### Functional Requirements

FR1: Usuário pode inserir uma URL para processar  
FR2: Sistema valida se a URL é válida antes de processar  
FR3: Sistema extrai conteúdo relevante da página  
FR4: Sistema gera resumo do conteúdo da URL  
FR5: Sistema gera 6 posts baseados no conteúdo  
FR6: Sistema usa modelo de linguagem para geração de conteúdo  
FR7: Usuário pode enviar orientações para refinar posts  
FR8: Usuário pode fazer perguntas sobre o conteúdo da página ou tópicos relacionados  
FR9: Sistema gera novos posts apenas quando explicitamente solicitado  
FR10: Sistema responde perguntas sem gerar novos posts  
FR11: Sistema exibe resumo da página  
FR12: Sistema exibe 6 posts em cards individuais  
FR13: Usuário pode copiar cada post para área de transferência  
FR14: Sistema exibe estado de carregamento durante processamento  
FR15: Sistema exibe mensagens de erro com orientação de ação  
FR16: Sistema exibe feedback de sucesso após copiar

### NonFunctional Requirements

NFR1 (Performance): Tempo de resposta < 5s para geração de posts (medido via APM)  
NFR2 (Performance): Streaming com latência < 1s para primeira mensagem (medido via logs)  
NFR3 (Security): API Keys armazenadas em variáveis de ambiente (.env) (validado via code review)  
NFR4 (Security): .gitignore configurado para não commitear credenciais (validado via pre-commit hooks)  
NFR5 (Accessibility): WCAG 2.1 AA compliance (validado via axe-core automated tests + manual audit)

### Additional Requirements

- Monorepo structure (frontend/backend separated)
- FastAPI com CORS configurado para origem do frontend
- Health endpoint (`/api/health`)
- Streaming SSE implementation
- Rate limiting: 60 req/min por IP (slowapi)
- EventSource API no frontend (nativo, sem biblioteca externa)
- Zustand para state management
- React Query para server state
- Vitest + React Testing Library para testes unitários
- Playwright para E2E
- pytest + pytest-asyncio para backend tests
- Deployment: Vercel/Netlify (frontend) + Railway/Render (backend)
- Docker optional (docker-compose.yml)

### FR Coverage Map

FR1: Epic 1 - URL input  
FR2: Epic 1 - URL validation  
FR3: Epic 1 - Content extraction  
FR4: Epic 2 - Summary generation  
FR5: Epic 2 - 6 posts generation  
FR6: Epic 2 - LLM integration  
FR7: Epic 3 - Refinement guidance  
FR8: Epic 3 - Content questions  
FR9: Epic 3 - Conditional post generation  
FR10: Epic 3 - Question answering  
FR11: Epic 4 - Summary display  
FR12: Epic 4 - Posts cards  
FR13: Epic 4 - Copy functionality  
FR14: Epic 5 - Loading states  
FR15: Epic 5 - Error messages  
FR16: Epic 5 - Copy success feedback

## Epic List

### Epic 0: Project Setup and Foundation

**User Outcome:** Developer has a fully initialized monorepo with all dependencies installed and basic configuration ready for development.

**Value:** Provides the foundation for all subsequent development - without this, no stories can be implemented.

**FRs covered:** (None - infrastructure prerequisite)

**Implementation Notes:**
- Follow architecture document's initialization commands exactly
- Create monorepo structure with frontend/backend separation
- Install all dependencies, set up environment files
- Verify CORS configuration and health endpoint
- This story must be completed before any other story

---

### Epic 1: Extração de Conteúdo de URL

**User Outcome:** O usuário pode inserir uma URL e obter todo o conteúdo relevante da página extraído e disponível para processamento.

**Value:** Esta é a fundação do fluxo - sem conteúdo extraído, não há material para gerar posts. Permite que o usuário traga qualquer URL para ser processada.

**FRs covered:** FR1, FR2, FR3

**Implementation Notes:**
- Follow architecture document's initialization commands exactly
- Create monorepo structure with frontend/backend separation
- Install all dependencies, set up environment files
- Verify CORS configuration and health endpoint
- This story must be completed before any other story

#### Story 0.1: Project Setup from Starter Template

**As a** developer,  
**I want** to initialize the project using the defined starter templates,  
**So that** I have a working foundation with all dependencies and basic configuration.

**Acceptance Criteria:**

**Given** I have Node.js, Python, and Git installed  
**When** I run the project initialization commands from architecture.md  
**Then** the monorepo structure exists with `/frontend` and `/backend` directories  
**And** frontend dependencies are installed (`npm install` completes successfully)  
**And** backend virtual environment is created and all packages from requirements.txt are installed  
**And** both `npm run dev` (frontend) and `uvicorn app.main:app --reload` (backend) start without errors  
**And** CORS is configured to allow frontend origin (http://localhost:5173)  
**And** `.env.example` files are present in both frontend/backend with required variables clearly listed  
**And** the health endpoint `/api/health` returns 200 OK  
**And** the frontend dev server proxies API requests correctly to backend

**Given** the project is initialized  
**When** I check the directory structure  
**Then** it matches the complete project structure defined in architecture.md  
**And** all configuration files (vite.config.ts, tailwind.config.js, etc.) are properly set up  
**And** basic ESLint/Pylint configurations are in place (if specified in architecture)

---

#### Story 1.1: URL Input Component with Client-Side Validation

**As a** user,  
**I want** to enter a URL in an input field with real-time validation feedback,  
**So that** I can correct formatting errors before submitting.

**Acceptance Criteria:**

**Given** I am on the application home page  
**When** I focus on the URL input field and type an invalid URL (e.g., "example")  
**Then** the input should show an error message "Please enter a valid HTTP/HTTPS URL"  
**And** the submit button should be disabled

**Given** I correct the URL to a valid format (e.g., "https://example.com")  
**When** the input blurs or I continue typing  
**Then** the error message should disappear  
**And** the submit button should become enabled

---

#### Story 1.2: Backend URL Validation and Content Extraction API

**As a** system,  
**I need** to validate incoming URLs and extract clean textual content from web pages,  
**So that** only valid, accessible pages are processed.

**Acceptance Criteria:**

**Given** a valid HTTP/HTTPS URL in the request body  
**When** POST `/api/extract` is called  
**Then** the server validates the URL format using Pydantic  
**And** returns a 200 response with extracted text content  
**And** caches the result for 5 minutes

**Given** an invalid URL (non-http, malformed)  
**When** POST `/api/extract` is called  
**Then** the server returns a 400 error with JSON:API error format  
**And** the error details indicate the validation issue

**Given** a URL that cannot be fetched (timeout, 404, etc.)  
**When** POST `/api/extract` is called  
**Then** the server returns a 502 error with appropriate message  
**And** logs the failure with request ID

---

#### Story 1.3: End-to-End URL Extraction Flow

**As a** user,  
**I want** to submit a URL and see the extracted content displayed,  
**So that** I can proceed to generate posts from the page content.

**Acceptance Criteria:**

**Given** I am on the home page with a valid URL entered  
**When** I click the "Extract" button  
**Then** the UI shows a loading spinner  
**And** the POST `/api/extract` request is sent

**Given** the extraction API responds successfully  
**When** the response is received  
**Then** the loading spinner disappears  
**And** the extracted content summary appears in the UI  
**And** the Zustand store is updated with the extracted text  
**And** the generation button becomes enabled

**Given** the extraction API responds with an error  
**When** the error is received  
**Then** an error toast is shown with actionable message  
**And** the input field is cleared for retry

---

### Epic 2: Geração de Conteúdo com IA

### Epic 2: Geração de Conteúdo com IA

**User Outcome:** O usuário recebe automaticamente um resumo da página e 6 posts sugeridos, todos baseados no conteúdo extraído e alinhados com o propósito da URL.

**Value:** Transforma conteúdo bruto em posts prontos para uso, economizando tempo de criação manual.

**FRs covered:** FR4, FR5, FR6

**Implementation Notes:**
- Backend: `/api/generate` streaming endpoint, LangChain + ChatGroq integration, prompt templates
- Frontend: PostList component, streaming display, incremental rendering
- NFRs: Performance (<5s generation), Streaming latency (<1s first message)

#### Story 2.1: LLM Service and Prompt Templates Setup

**As a** developer,  
**I want** a configurable LLM service with versioned prompt templates,  
**So that** we can generate high-quality summaries and posts consistently and adjust prompts easily.

**Acceptance Criteria:**

**Given** the LLM service is initialized  
**When** I call `generate_summary(content: string)`  
**Then** it returns a concise summary of the content (max 200 tokens)  
**And** uses the prompt template `v1-summarize`

**Given** I call `generate_posts(content: string, context: string, count: int = 6)`  
**Then** it returns an array of exactly `count` posts  
**And** each post is under 280 characters  
**And** posts are contextually relevant to the content  
**And** uses the prompt template `v1-posts`

**Given** the prompt template version is updated  
**When** I deploy the new version  
**Then** the service uses the new template without code changes  
**And** previous cached results remain valid for their TTL

**Given** the LLM API fails (rate limit, network error)  
**When** a generation request is made  
**Then** the service retries with exponential backoff (1s, 2s, 4s) up to 3 attempts  
**And** if all retries fail, raises a `LLMError` with structured error info

---

#### Story 2.2: Streaming Generate API Endpoint

**As a** frontend client,  
**I want** to stream generated posts incrementally via Server-Sent Events,  
**So that** I can display posts as they're generated rather than waiting for all 6 at once.

**Acceptance Criteria:**

**Given** a POST request to `/api/generate` with valid extracted content  
**When** the endpoint receives the request  
**Then** it returns a `text/event-stream` response  
**And** sends an initial `summary` event with the page summary  
**And** sends individual `post` events for each of the 6 posts with `{post, index}` payload  
**And** sends a final `done` event  
**And** each event is sent as JSON with proper SSE formatting: `event: <type>\ndata: <json>\n\n`

**Given** a client disconnects during streaming  
**When** the connection is closed  
**Then** the server stops streaming and cleans up resources  
**And** does not continue unnecessary LLM calls

**Given** the LLM service encounters an error mid-stream  
**When** the error occurs  
**Then** the server sends an `error` event with `{code, message}`  
**And** closes the stream gracefully  
**And** logs the error with request ID

**Given** multiple concurrent requests from different sessions  
**When** they all invoke `/api/generate`  
**Then** each response is isolated to its own connection  
**And** rate limiting is enforced (60 req/min per IP)

---

#### Story 2.3: Frontend Streaming Posts Display

**As a** user,  
**I want** to see posts appear one by one as they're generated,  
**So that** I have immediate visual feedback and can start reviewing posts without waiting for the full generation.

**Acceptance Criteria:**

**Given** I have extracted content and click "Generate Posts"  
**When** the generation starts  
**Then** a streaming indicator shows in the UI  
**And** the Zustand store sets `streaming: true` and `currentPostIndex: 0`

**Given** the first SSE `summary` event arrives  
**When** it's processed by the `useStream` hook  
**Then** the summary is displayed in the summary section  
**And** placeholder skeleton UI appears for the 6 posts

**Given** a `post` event arrives with `index: 1`  
**When** the event is processed  
**Then** PostCard #1 is populated with the post text  
**And** the skeleton for that card is replaced  
**And** `currentPostIndex` updates to 1

**Given** all 6 `post` events have arrived  
**When** the `done` event is received  
**Then** the streaming indicator disappears  
**And** `streaming: false` in Zustand store  
**And** copy buttons become enabled for all posts

**Given** an `error` event arrives during streaming  
**When** it's processed  
**Then** an error toast shows with actionable message  
**And** streaming state is reset  
**And** user can retry generation

---

### Epic 3: Revisão e Refinamento Interativo

### Epic 3: Revisão e Refinamento Interativo

**User Outcome:** O usuário pode interagir com o sistema para pedir ajustes nos posts (ex: "tornar mais formal") ou fazer perguntas sobre o conteúdo da página, recebendo respostas contextuais.

**Value:** Permite personalização e exploração - o usuário não está limitado aos primeiros posts gerados, pode refinar e aprender mais.

**FRs covered:** FR7, FR8, FR9, FR10

**Implementation Notes:**
- Backend: `/api/chat` streaming endpoint, session management, context preservation
- Frontend: ChatInterface component, chat input, message history display
- Distinção clara: pedidos de "mais posts" vs perguntas informativas (FR9 vs FR10)

#### Story 3.1: Session Management for Conversation Context

**As a** system,  
**I need** to maintain conversation state and history across chat interactions,  
**So that** the LLM has context of previous interactions when answering follow-up questions.

**Acceptance Criteria:**

**Given** a user starts a new extraction/generation session  
**When** the first message is sent to the chat endpoint  
**Then** a new session is created with a unique ID  
**And** the session stores: extracted content, generated summary, initial posts, chat history

**Given** a user sends a follow-up message (e.g., "Make the first post more formal")  
**When** the chat endpoint receives the message with session ID  
**Then** the session retrieves previous context (content, posts, chat history)  
**And** passes this context to the LLM for coherent responses  
**And** appends the new message to chat history

**Given** a session exists for 30 minutes without activity  
**When** a background cleanup job runs  
**Then** the session is removed from memory  
**And** any associated cache entries are invalidated

**Given** a session ID is invalid or expired  
**When** a chat request is made with that session ID  
**Then** the server returns a 404 error with message "Session not found or expired"  
**And** the frontend prompts the user to start a new extraction

---

#### Story 3.2: Streaming Chat API Endpoint with Intent Detection

**As a** frontend client,  
**I want** to send chat messages and receive streaming responses,  
**So that** I can have a real-time conversation about the content and request post refinements.

**Acceptance Criteria:**

**Given** a valid session ID and user message  
**When** POST `/api/chat` is called with `{session_id, message, intent: 'refine' | 'question'}`  
**Then** the server returns `text/event-stream` response  
**And** sends `chunk` events for progressive response display  
**And** sends a final `done` event

**Given** the intent is 'refine' (user wants new/adjusted posts)  
**When** the chat endpoint processes the message  
**Then** it calls the LLM with refinement prompt (modify existing posts or generate new ones)  
**And** returns newly generated posts in the response  
**And** updates the session's stored posts

**Given** the intent is 'question' (user asks about content)  
**When** the chat endpoint processes the message  
**Then** it calls the LLM with Q&A prompt (answer based on extracted content)  
**And** returns an informative answer (not new posts)  
**And** adds the Q&A to chat history but does not modify posts

**Given** the user sends a message without explicit intent  
**When** the chat endpoint receives it  
**Then** it auto-detects intent using keyword analysis or LLM classification  
**And** processes accordingly (refine or question)

**Given** rate limit exceeded or LLM error during chat  
**When** processing fails  
**Then** the server sends an `error` event with appropriate code and retry suggestion  
**And** closes the stream gracefully

---

#### Story 3.3: Frontend Chat Interface with Streaming

**As a** user,  
**I want** to type questions or refinement requests and see responses stream in real-time,  
**So that** I can have a natural, interactive conversation while refining my posts.

**Acceptance Criteria:**

**Given** I have completed a generation (Epic 2)  
**When** I scroll to or open the chat interface  
**Then** a chat input field appears at the bottom of the page  
**And** previous chat history (if any) is loaded from Zustand store  
**And** the session ID is associated with the current content

**Given** I type a message (e.g., "Make the posts more humorous") and press Enter  
**When** the message is submitted  
**Then** my message appears immediately in the chat history as a user message  
**And** the input field is cleared and disabled during response  
**And** a loading indicator shows "Thinking..."  
**And** the `useChat` hook calls POST `/api/chat` with session_id and detected intent

**Given** the streaming response starts arriving  
**When** `chunk` events are received  
**Then** the assistant's response appears incrementally (typewriter effect)  
**And** the chat input remains disabled until `done` event

**Given** the `done` event is received  
**When** streaming completes  
**Then** the input field is re-enabled  
**And** the assistant's response is finalized in the chat history  
**And** if the response includes new posts (refinement), the Zustand posts array is updated  
**And** the PostList component re-renders to show updated posts

**Given** an error occurs during chat  
**When** the `error` event is received  
**Then** an error toast shows "Chat failed: [message]. Please try again."  
**And** the chat input is re-enabled for retry

---

#### Story 3.4: Intent Detection UI and Refinement Trigger

**As a** user,  
**I want** clear options to request more posts or ask questions without confusion,  
**So that** the system correctly interprets my intent and provides the right type of response.

**Acceptance Criteria:**

**Given** the posts generation is complete  
**When** the chat interface is visible  
**Then** the chat input has placeholder text "Ask about the content or request more posts..."  
**And** a suggestion chip appears below: "Generate 3 more posts" or "Ask a question"

**Given** I click the suggestion "Generate 3 more posts"  
**When** the click is handled  
**Then** the chat input is pre-filled with "Please generate 3 more posts about this topic"  
**And** the intent is explicitly set to 'refine'  
**And** submission triggers the refinement flow

**Given** I type "What is the main argument of this article?"  
**When** I submit the message  
**Then** the system detects 'question' intent via keyword analysis (what, explain, summarize)  
**And** the chat request includes `intent: 'question'`

**Given** I type "Rewrite the first post in a more professional tone"  
**When** I submit the message  
**Then** the system detects 'refine' intent via keywords (rewrite, more, change)  
**And** the chat request includes `intent: 'refine'`  
**And** the LLM receives the specific post index to modify

**Given** I have multiple posts and want to refine a specific one  
**When** I hover over a PostCard and click a "Refine" button (optional feature)  
**Then** the chat input opens with a pre-context message referencing that post index  
**And** the refinement applies specifically to that post

---

### Epic 4: Exibição e Utilização dos Posts

### Epic 4: Exibição e Utilização dos Posts

**User Outcome:** O usuário visualiza claramente o resumo e os 6 posts em formato de cards individuais, podendo copiar qualquer post para a área de transferência com um clique.

**Value:** Finalidade prática - tornar os posts acessíveis, legíveis e prontos para colar no Twitter.

**FRs covered:** FR11, FR12, FR13

**Implementation Notes:**
- Frontend: PostCard component com copy button, clipboard API integration, visual feedback
- Zustand state: posts array, summary display
- Copy-to-clipboard deve incluir success feedback (FR16)

#### Story 4.1: Summary and Posts Display Layout

**As a** user,  
**I want** to see the page summary and 6 posts displayed in a clean, organized layout,  
**So that** I can quickly read and evaluate the generated content.

**Acceptance Criteria:**

**Given** the extraction and generation are complete  
**When** the main content area renders  
**Then** a summary section shows the page summary text at the top  
**And** a grid of 6 PostCard components appears below (or in a single column on mobile)  
**And** each PostCard shows: post number (1-6), post text, and a copy button

**Given** the posts are being streamed (Epic 2)  
**When** not all posts have arrived yet  
**Then** placeholders/skeletons appear for posts not yet received  
**And** arriving posts replace their skeletons incrementally

**Given** I view the page on a narrow mobile screen  
**When** the layout responds to screen size  
**Then** posts stack in a single column for easy scrolling  
**And** the summary section remains readable without horizontal overflow

**Given** no posts have been generated yet  
**When** the page loads initially  
**Then** a friendly empty state shows "Enter a URL to get started"  
**And** possibly example URLs or a demo video

---

#### Story 4.2: Post Card Component with Copy Button

**As a** user,  
**I want** each post displayed in a card with a copy button,  
**So that** I can easily copy individual posts to my clipboard.

**Acceptance Criteria:**

**Given** a post is displayed in a PostCard  
**When** I view the card  
**Then** the full post text is visible (truncated with "Show more" if > 140 chars)  
**And** a "Copy" button is present (icon or text)  
**And** the button has an accessible label "Copy post to clipboard"

**Given** I click/activate the Copy button  
**When** the click is handled  
**Then** `navigator.clipboard.writeText(postText)` is called  
**And** the button text/icon changes to "Copied!" for 2 seconds  
**And** a success toast appears: "Post copied to clipboard"

**Given** the clipboard API fails (permissions, browser support)  
**When** copy is attempted  
**Then** the button shows an error state  
**And** an error toast appears: "Could not copy. Please select and copy manually."  
**And** the full post text remains selectable for manual copy

**Given** I have copied a post  
**When** I paste into Twitter  
**Then** the full post text (including any hashtags/mentions) is correctly pasted  
**And** character count is accurate

---

#### Story 4.3: Posts State Management and Updates

**As a** user,  
**I want** posts to be stored in a central state and update when new posts are generated (refinement),  
**So that** I always see the current set of posts without page reloads.

**Acceptance Criteria:**

**Given** posts have been generated (Epic 2)  
**When** the Zustand store initializes  
**Then** `posts` array contains exactly 6 post strings  
**And** each post has a corresponding index (0-5)  
**And** `summary` contains the page summary

**Given** a refinement occurs (Epic 3 chat)  
**When** the chat returns new posts  
**Then** the `posts` array in Zustand is fully replaced with the new array  
**And** PostList component re-renders all PostCards with new content  
**And** scroll position is preserved (if possible)  
**And** copy buttons reset to "Copy" state

**Given** I copy a post  
**When** the copy succeeds  
**Then** the `toast` state is set with `{message: "Copied!", type: "success"}`  
**And** a Toast component displays for 3 seconds  
**And** the toast disappears automatically

**Given** an error occurs while fetching posts  
**When** the error is caught in the API layer  
**Then** the `error` state in Zustand is set with an error message  
**And** an ErrorToast shows "Failed to generate posts: [message]"  
**And** the user can retry via the Generate button

---

### Epic 5: Experiência do Usuário e Feedback

### Epic 5: Experiência do Usuário e Feedback

**User Outcome:** O usuário recebe feedback visual claro durante todo o processo (loading, progresso) e, em caso de erros, mensagens orientadoras que explicam o problema e sugerem ações corretivas.

**Value:** Polimento da experiência - reduz frustração, aumenta confiança no sistema, e melhora usabilidade geral.

**FRs covered:** FR14, FR15, FR16

**Implementation Notes:**
- Loading states: skeleton UI, button spinners, streaming progress indicators
- Error handling: Toast notifications, actionable messages (ex: "URL inválida, por favor corrija")
- Success feedback: Toast após copy, confirmação visual
- Cross-cutting: Aplicado em todos épicos anteriores

#### Story 5.1: Loading States and Skeleton UI

**As a** user,  
**I want** to see clear loading indicators during async operations,  
**So that** I know the system is working and don't feel confused or abandoned.

**Acceptance Criteria:**

**Given** I click the "Extract" button  
**When** the API request is in progress  
**Then** the button shows a spinner and becomes disabled with text "Extracting..."  
**And** the URL input field is disabled during the request

**Given** the generation is in progress (streaming posts)  
**When** I've clicked "Generate Posts"  
**Then** a progress indicator shows at the top of the posts section  
**And** each PostCard that hasn't received content yet shows skeleton loading (animate-pulse)  
**And** the summary area shows "Generating summary..." with skeleton text

**Given** the streaming is active  
**When** posts arrive incrementally  
**Then** each arriving post replaces its skeleton smoothly  
**And** a counter shows "Generating post 3 of 6..." (optional)

**Given** any operation completes  
**When** loading finishes  
**Then** all spinners and skeleton UIs are replaced with actual content  
**And** buttons return to enabled state  
**And** focus is managed appropriately (e.g., focus first post after generation)

**Given** I navigate away from the page during a long operation  
**When** I return or the component unmounts  
**Then** any ongoing requests are properly cancelled/cleaned up  
**And** no memory leaks occur

---

#### Story 5.2: Error Handling with Actionable Messages

**As a** user,  
**I want** to receive clear, actionable error messages when something goes wrong,  
**So that** I understand the problem and know how to fix it.

**Acceptance Criteria:**

**Given** I submit an invalid URL (e.g., missing protocol, unreachable domain)  
**When** the extraction API returns an error  
**Then** an error toast appears with message: "Could not extract content: [specific reason]"  
**And** the toast includes a suggested action: "Please check the URL and try again"  
**And** the URL input field is focused for correction  
**And** the error persists until I dismiss it or fix the issue

**Given** the LLM API fails (rate limit, timeout)  
**When** generation is requested  
**Then** an error toast shows: "AI service is busy. Please wait a moment and retry."  
**And** the Generate button shows "Retry" instead of "Generate"  
**And** the error is logged with request ID for debugging

**Given** I lose network connectivity  
**When** an API call fails due to offline status  
**Then** an error toast shows: "Network connection lost. Please check your internet and retry."  
**And** a "Retry" button is available in the toast

**Given** an unexpected error occurs  
**When** the error bubbles to the global error boundary  
**Then** a user-friendly error page/overlay shows: "Something went wrong. Our team has been notified."  
**And** a "Return to Home" button allows restarting the flow  
**And** the error details are sent to monitoring (Sentry or console with full stack)

**Given** I'm using a screen reader (accessibility)  
**When** an error appears  
**Then** the error message is announced via `aria-live="polite"` regions  
**And** the message is clear and actionable without visual context

**Given** multiple errors occur in sequence  
**When** new errors arrive  
**Then** error toasts stack appropriately (max 3 visible)  
**And** older toasts auto-dismiss after 10 seconds  
**And** I can manually dismiss any toast

---

#### Story 5.3: Success Feedback and Confirmation

**As a** user,  
**I want** to receive positive feedback when I complete actions successfully,  
**So that** I feel confident that my actions had the intended effect.

**Acceptance Criteria:**

**Given** I successfully copy a post to the clipboard  
**When** the copy operation completes  
**Then** a success toast appears for 3 seconds: "Post copied to clipboard!"  
**And** the Copy button temporarily shows "Copied!" (or checkmark icon)  
**And** after 2 seconds, the button returns to "Copy" state

**Given** the generation completes successfully  
**When** the `done` event is received  
**Then** a subtle success indicator shows (e.g., checkmark icons on all posts, or brief "Ready!" message)  
**And** the main CTA changes from "Generating..." to "Copy Posts" or "Start Over"

**Given** I submit the chat and the response is received  
**When** the streaming completes  
**Then** the chat input shows a brief "Sent" checkmark before returning to normal  
**And** focus returns to the chat input for continued conversation

**Given** a retry operation succeeds after a failure  
**When** the retry completes  
**Then** a success toast confirms: "Operation completed successfully"  
**And** any previous error toasts are dismissed

**Given** I complete an action that triggers a state change  
**When** the state change occurs  
**Then** appropriate animations provide visual feedback (button press, fade-ins, skeleton replacement)  
**And** these animations respect user's `prefers-reduced-motion` accessibility setting
