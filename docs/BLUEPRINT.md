# JobBloom product architecture

JobBloom takes a student from a resume to relevant openings, an evidence-based learning plan and application materials they control. The first implementation is local PDF extraction. The account, storage, AI and frontend designs below guide later milestones.

## Runtime and module boundaries

The Next.js client talks to a versioned FastAPI modular monolith. The same Python package will expose batch commands for scheduled board refreshes and background analysis. PostgreSQL holds the shared job catalog and owner-scoped records. Supabase supplies Auth, private object storage and pgvector. Gemini runs behind a server-side provider interface.

| Boundary | Responsibility |
| --- | --- |
| API routes and schemas | Authenticate when required, validate transport, expose typed request and response contracts, map failures to safe HTTP errors. |
| Services | Orchestrate extraction, profile review, ingestion, matching, learning, drafting, tracking and mentor retrieval. |
| Repositories | Encapsulate owner-scoped queries, transactions, deduplication, version checks and job leases. |
| Providers | Wrap the PDF parser, ATS APIs, private storage, Gemini generation and embeddings. Inject fake external services in development and tests. |
| Prompts | Keep versioned task instructions and expected Pydantic output schemas beside their AI use cases. Validate outputs before storing them. |

## Intake, identity and profile

1. Today, a client submits one multipart PDF to `POST /api/v1/resumes/extract`. The API caps incoming bytes, keeps the upload in memory, checks its type and sends it to a time-limited parser process. The response contains selectable text, page count and one-based indices for pages without text. Reading order depends on the PDF. An entirely image-based document needs OCR before upload.
2. In the account milestone, the student signs in through Supabase Auth. The API validates the bearer JWT signature, issuer, audience and expiry and derives ownership from its subject. Use row-level security (RLS) for private tables and bucket policies for owner-prefixed object keys. Reserve service credentials for narrowly scoped backend jobs.
3. On an authenticated save, allocate a resume version and private object key. Record processing status and page-level evidence. Retry by owner and version. Clean up orphaned objects after interrupted writes. A failed replacement leaves the last reviewed profile available.
4. Gemini proposes education, projects, experience and skills as typed facts with resume page references and evidence excerpts. Validate references against extracted text, show ambiguity and let the student edit and confirm facts. Store corrections and a profile version so a re-upload never silently replaces reviewed qualifications.

## Catalog, recommendations and explanations

One scheduled ingestion run leases each configured Greenhouse, Lever or Ashby board. Restrict outbound requests to known provider hosts. Apply timeouts, bounded retries and backoff. Parse provider JSON into normalized jobs and upsert by provider, board and external ID. Keep timestamps, source link, description hash and active status. Close missing jobs only after a successful, complete board refresh. A failed or partial refresh preserves the previous catalog.

Student searches use this shared catalog. Filter for active openings, role type, internship or graduate eligibility, location preferences and freshness. Mark unknown conditions explicitly. Shortlist the remaining jobs with deterministic matching before calling Gemini. Store score components, evidence, unmet stated requirements and uncertainty alongside the score. Show the match rationale and job source to the student.

Cache private analysis by owner, profile version, job content hash, model, prompt and scoring version. Preference changes invalidate shortlist results. Bound model requests and record retryable failures. If AI is unavailable, surface basic filtered results and identify any pending analysis. Use deterministic mock responses for the same provider contract in local runs.

## Learning and application workflow

For each requirement, distinguish demonstrated skill, missing resume evidence, student-confirmed learning need and unknown requirement. Ask about missing evidence. A student who already knows the skill can add a supporting project. A student who wants to learn it receives an ordered roadmap with prerequisites, specific concepts, vetted resource links, a practical project and a completion checkpoint. Keep the target job or role and the reason for each step visible.

Generate cover letters and recruiter email drafts from the reviewed profile and job. Associate every qualification claim with reviewed facts. Leave unknown contact fields empty. Track draft revisions, student edits and approval of the exact revision. Editing invalidates approval. The student copies or exports the approved draft and handles delivery. Save jobs independently of applying. Record application stage transitions and dates in an owner-scoped history.

## Personal career mentor

Chunk reviewed evidence, approved learning resources and relevant job text with source and version metadata. Index embeddings with pgvector. Apply the authenticated owner and allowed source filters inside retrieval, before similarity ranking. Use the retrieved passages as quoted data, cite sources in the response and ask for clarification when evidence is thin. Keep conversations and caches private. Invalidate or delete derived vectors when their source changes or is deleted.

## Persistence plan

| Domain | Principal records and constraints |
| --- | --- |
| Student | Auth user, preferences, resume versions, page evidence, reviewed profiles and versioned facts. Every private row carries owner identity. |
| Catalog | Boards, refresh runs and jobs. Unique board identity and provider posting key support retries. Students may read active jobs. Only ingestion writes them. |
| Analysis | Recommendations, match components, requirement assessments and learning plans. Link analysis to profile and job versions. |
| Applications | Saved jobs unique per student and job, application history, draft revisions and approvals tied to revision IDs. |
| Mentor | Source chunks with vectors, conversations and messages. Enforce ownership on reads, writes and retrieval functions. |

Use migrations, foreign keys, unique constraints and transactional status transitions. Keep private PDF bytes in Storage. Account and resume removal must cover objects, evidence, chats as applicable, embeddings and private cache entries. Exercise policies with two independent students before enabling shared use.

## Client experience

Next.js with TypeScript presents onboarding and resume review, a job feed and match detail, skill confirmation, a learning roadmap, an application workspace and the mentor. Use Tailwind CSS and shadcn/ui for accessible controls. Use a pastel palette with readable contrast, a friendly plant mascot and Motion transitions that respect reduced-motion preferences. Provide keyboard access and labeled upload progress, empty, partial-extraction and retry states. Keep essential actions accessible on mobile.

## Trust, cost and operations

Treat all incoming content and retrieved passages as untrusted. Escape text on display, separate system instructions from data and validate structured AI output and evidence links. Never give the mentor tools to send messages or modify applications. Minimize the evidence sent to Gemini and make that use visible before enabling AI processing.

Log operation names, safe reason codes, timings and aggregate provider usage. Exclude documents, prompts containing student data, filenames, tokens and secrets. Measure board freshness, parse failures, cache hits and AI costs. The local extractor limits time, size, pages, text and concurrent work. Before multi-user operation, add authenticated quotas, ingress limits and OS-enforced worker memory limits. Test cross-owner isolation, ingest idempotency, partial failures, source grounding, cache invalidation and manual approval.

## Reference review

The reference is a personal Python CLI. Its ATS parsing, deterministic prefilter, model providers and local JSON tracker illustrate a single-user workflow. No license grant was visible in the inspected root or README. This implementation is original. Recheck the exact upstream revision and its license before considering future reuse. [Repository](https://github.com/perryvegehan/PWP_jobhunt) · [Architecture description](https://github.com/perryvegehan/PWP_jobhunt#layout)
