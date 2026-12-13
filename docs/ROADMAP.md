# Development roadmap

Milestones are ordered by dependency. Each gate describes the behavior to verify before moving on.

| Milestone | Deliverable | Acceptance gate | Status |
| --- | --- | --- | --- |
| 1. Backend and resume extraction | Local FastAPI service, PDF intake, typed result, safe errors, engineering and product docs | A real multipart upload returns text. Automated tests exercise privacy, malformed documents and resource limits without credentials. | Complete |
| 1a. Pixel Career Journey prototype | Original pixel art, simulated journey, synthetic dashboard and learning plans | Upload selection, crossing, card actions and plans work across desktop and mobile. Browser tests and frontend checks pass. | Complete |
| 2. Private student workspace | Supabase Auth, PostgreSQL migrations, RLS, private Storage, resume versions and deletion | Two student accounts cannot access each other's records or files. Expired tokens fail. Interrupted saves and retries preserve the last good version. | Next |
| 3. Reviewed student profile | Versioned Gemini extraction, deterministic fake, page evidence and student corrections | Unverified claims are flagged. Rerunning extraction preserves reviewed edits. Fake-provider tests run offline. | Planned |
| 4. Shared job catalog | Scheduled Greenhouse, Lever and Ashby adapters, normalized jobs and refresh status | One refresh serves multiple students. Replays produce no duplicates. Failed boards preserve existing jobs. | Planned |
| 5. Recommendations and learning | Job and internship filters, explained match scores, skill confirmation and actionable roadmaps | Only shortlisted jobs incur AI analysis. Cache invalidation follows input changes. Missing evidence prompts confirmation. Each learning step has a resource and project checkpoint. | Planned |
| 6. Application workspace | Saved jobs, status history, grounded cover letters and editable recruiter emails | Unknown contacts stay empty. Editing a draft resets approval. A student can manually export an approved revision and record progress. | Planned |
| 7. Career mentor | Owner-scoped pgvector retrieval and cited, contextual responses | Retrieval isolation holds across accounts. Replies cite available evidence and handle questions it cannot answer. | Planned |
| 8. Responsive student experience | Next.js onboarding, discovery, learning, drafts, tracker and mentor with a plant mascot | Complete the main student journey on mobile and desktop. Check keyboard navigation, contrast, reduced motion and failure states. | Planned |
| 9. Release readiness | Deployment configuration, bounded parser workers, quotas, operational visibility and recovery | Exercise restore and deletion, load and privacy checks. Obtain explicit approval before public deployment. | Planned |

Use local substitutes while building each backend contract. Verify live Supabase, ATS and Gemini integrations separately when the corresponding milestone and permissions are in scope.
