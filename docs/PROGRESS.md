# Progress

## 2026-12-09 · Pixel Career Journey prototype

**Frontend prototype complete.** The UI specification was copied into `docs/JOBBLOOM_UI_SPEC.md` from the user-provided document. The Next.js frontend uses TypeScript and Tailwind CSS, with custom CSS and original SVG and canvas pixel art. The FastAPI files were left as they were.

The welcome scene accepts one PDF by picker or drag and drop, checks its metadata locally, and offers a labeled demo. A simulated red, blue and green crossing leads to a synthetic dashboard. The explorer, trees, mountains and trail are original artwork. The dashboard includes skill evidence, four readiness and eligibility groups, job details, bookmarks, demo application information, role-specific plans, project suggestions and learning progress. Demo changes last for the current page session.

### Verification

- A second local run on 2026-12-09 passed all **13 Chrome tests in 31.9 seconds** and **23 backend tests in 14.92 seconds**. ESLint, TypeScript and Python dependency checks passed. A live request to FastAPI extracted both pages of a synthetic PDF in order and returned `Cache-Control: no-store`. The browser demo and FastAPI were exercised separately.
- Playwright reported **13 passed in 1.2 minutes**. The cases cover metadata validation, local file handling, drag and drop, red to blue to green stages, retry, reduced motion, waiting for delayed results after Skip, bookmarks, job details, application explanation, skill confirmation, study estimates, plan switching and six viewport sizes.
- Frontend `npm run lint` and `npm run typecheck` exited successfully. `npm run build` completed successfully with the welcome page and synthetic data route statically generated.
- Backend regression suite reported **23 passed in 16.96s**.
- Browser inspection showed the welcome page and dashboard on desktop, phone and portrait tablet. The upload card clearance and tablet explorer size were adjusted after inspection. The production preview is running on loopback at `http://127.0.0.1:3100`.

### Boundaries and next integration

The PDF picker keeps document bytes on the student's device and never calls the FastAPI extractor. A static `/demo-profile` route serves the fictional profile and jobs. The `CareerClient` interface is the planned boundary for a future authenticated API adapter. The sample resources are descriptive labels without URLs. The next integration needs authentication, private resume storage, grounded analysis and verified job data before real student processing.

## 2026-12-06 · Backend foundation and resume extraction

**Milestone 1 complete.** The workspace began with an empty Git repository and no implementation. The new FastAPI app exposes health, interactive API documentation and a stateless resume extraction endpoint.

| Delivered | Location |
| --- | --- |
| Engineering instructions, architecture, milestones and local runbook | `AGENTS.md`, `docs/BLUEPRINT.md`, `docs/ROADMAP.md`, `README.md` |
| Application factory, limits and safe errors | `backend/jobbloom/main.py`, `limits.py` and `errors.py` in that package |
| Multipart intake, extraction orchestration, PDF adapter and result schema | `backend/jobbloom/{api,services,providers,schemas}/` |
| Pinned direct runtime and test dependencies | `backend/requirements.txt`, `backend/requirements-dev.txt` |
| Synthetic documents, HTTP tests and repository setup | `backend/tests/`, `pytest.ini`, `.gitignore` |

### Verification

- Windows, Python 3.11, isolated `.venv`. Final run of `python -m pytest -q` from the repository root reported **23 passed in 12.49s**.
- Cases cover health and OpenAPI, multi-page reading order, blank and image-only pages, privacy of application logs and response headers, extension, MIME type, signature, empty and malformed PDFs, encryption, file and stream bounds, page and text caps, incomplete forms, duplicate files, timeout cleanup and busy responses.
- The initial run found a synthetic fixture calling an unavailable writer method. Switched to the supported page content replacement API and reran the full suite. Added image-only and interrupted-form cases before the final run.
- A temporary Uvicorn server on loopback returned HTTP 200 for health and for a multipart synthetic resume. The returned text, page count, empty-page list and cache header matched expectations. The server was stopped after verification.
- `python -m pip check` reported no broken requirements.

### Decisions and blockers

Extraction uses pypdf in a cancellable child process. The first milestone handles selectable text and keeps no resume store. This allows end-to-end testing without a student identity, credentials or paid services. OCR and reliable reconstruction of complex page layouts are outside the current extractor.

No first-milestone blockers remain. The next milestone adds Supabase Auth and owner-scoped persistence. A configured Supabase environment is needed to verify its live integration. Before serving multiple users, verify access policies, add authenticated quotas and apply OS-level worker memory limits. A subprocess timeout by itself bounds elapsed time only.

The reference repository's public tree and README showed no license grant. No upstream code, fixtures or prompts were reused. See the [architecture review](BLUEPRINT.md#reference-review).

## Company job alerts

The home page links to `/alerts`. The public job feed reuses the existing employer boards. Students can filter openings and save an employer watchlist in their browser. With automatic checks enabled, the page records new matches while open. The optional Job Alert companion provides background checks and phone delivery with separate settings.

The backend suite passed all 29 tests. A live check reached all five boards and returned 466 dated listings. The production frontend build and lint passed. The browser alert test verified navigation, referral searches, new-match history and saved preferences. The companion help command ran successfully. Phone delivery and operating-system scheduling remain unverified end to end.

### Expanded employer coverage

The alerts directory uses the employer names and public career addresses in the pinned Job Alert directory, plus Ramp and Replit. The website searches 97 connected employers and shows official careers links for all 147. Live résumé matching uses the same expanded feed. The directory can be searched while listings load. For a company outside the directory, the website offers a LinkedIn Jobs keyword search.

A live check of the restarted local API returned 9,873 openings from 63 employers across eight source types. There were 33 temporarily unavailable employers, and one connected employer returned no listings. The job counts change with each refresh. Large paginated boards supply a recent page.
