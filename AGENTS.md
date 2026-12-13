# Engineering JobBloom

Build for college students. Work backend-first and finish the active milestone in `docs/ROADMAP.md` before starting another. Read `docs/PROGRESS.md` for the last verified state. Update progress and the README when behavior or setup changes.

## Implementation

- Keep one modular FastAPI backend. Put HTTP transport in `api`, Pydantic contracts in `schemas`, use cases in `services` and integrations in `providers`. Introduce repositories with persistence and versioned prompts with AI features.
- Use PostgreSQL through Supabase, Supabase Auth and private Storage, Gemini and pgvector as described in the blueprint. Supply deterministic fake adapters for credential-free development. The resume extractor runs locally.
- Fetch each configured ATS board centrally. Upsert normalized jobs, apply deterministic filters and send only shortlisted candidates for AI analysis. Scope private caches by owner and input version.
- Use the established Next.js, TypeScript, Tailwind CSS, shadcn/ui and Motion stack when frontend work begins. Support keyboard use, reduced motion and small screens.

## Data and student control

- Treat uploads, job descriptions and retrieved documents as untrusted data. Bound work before parsing or inference. Keep documents out of instructions, tool arguments that trigger actions, logs and exception details.
- Derive the student identity from the verified session. Scope private reads, writes, vectors and storage paths to that student. Keep provider credentials and service role keys server-side.
- Ground qualifications in student-confirmed facts or resume evidence. An unmentioned skill lacks evidence. Ask the student to confirm proficiency before recording a knowledge gap.
- Use only sourced or student-provided recruiter addresses. Generate editable drafts with an explicit approval step. Sending and submission stay with the student.
- Use synthetic test fixtures. Keep resumes, extracted text, tokens and local environment files out of Git. Check upstream license terms before copying code, prompts or fixtures.

## Verification and release

Install dependencies in an isolated Python environment and run `python -m pytest -q` from the repository root. Test the HTTP entry point, malformed inputs, limits and private-data boundaries. Record actual results and any outstanding blockers. Get approval before using paid services, pushing to a remote or deploying publicly.
