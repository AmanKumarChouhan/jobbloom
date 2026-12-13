# JobBloom

JobBloom helps college students find suitable openings, understand what to learn and prepare applications grounded in their own experience. The repository contains a FastAPI resume extraction service and a playful, interactive frontend prototype.

## Resume upload demo

Choose **Upload resume**, select a PDF, then click **Find real jobs**. JobBloom reads the PDF locally, lists the skills it finds and shows openings that mention those skills. The walkthrough uses a fictional student resume.

![A student selects a sample PDF, starts matching, reviews detected skills, and finds an Applied Scientist Intern posting.](docs/resume-demo.gif)

## Job search demo

![JobBloom opens Job alerts, filters Groww listings by the keyword intern, and shows the employer application link.](docs/jobbloom-demo.gif)

## Preview the Pixel Career Journey

Install Node.js 20 or newer. In a terminal, run:

```powershell
cd frontend
npm install
npm run dev -- --port 3100
```

Open [the local preview](http://127.0.0.1:3100). Choose **Explore demo instead** to see the crossing animation and sample dashboard. For live matching, start the FastAPI backend as described below, select or drop a text-based PDF, and choose **Find real jobs**.

The dashboard shows three readiness groups, a separate eligibility review card, a skill inventory and two role-based learning plans. You can inspect jobs, bookmark them, see the demo application explanation, confirm skills and mark learning tasks complete. These changes last for the current page session. The sample roles and resources are labeled as synthetic.

Frontend checks run from `frontend/`:

```powershell
npm run lint
npm run typecheck
npm run build
npm test
```

The browser tests use a local Chrome installation. The [beginner code map](docs/learning/CODE_MAP.md) explains components, state, styling, animation and future API integration, and includes three modification exercises.

## Company job alerts

Start the backend and frontend with the commands in this guide, then select **Job alerts**
or open `http://127.0.0.1:3100/alerts`. Search without uploading a resume. Select companies
with **Find a company**, enter a role or city, and choose a posting window.
The website includes 147 employers. It checks 97 employers’ public feeds and links to the
official careers pages of the remaining 50. An empty watchlist searches every connected board.
Large paginated sources contribute a recent page. Availability and posting dates vary by site.
The same public listings also power résumé matching.
Undated listings appear under **All, including undated**. Each listing links to the employer
and LinkedIn people searches. Enter your college to enable alumni searches.

Automatic checks are opt-in and run every 30 minutes while the alerts page is open.
Preferences and up to 200 new matches are kept in this browser. Desktop notifications
require browser permission. The backend shares its public board cache with resume matching.

For custom board discovery, experience levels, optional phone
notifications and operating-system scheduling, run `python scripts/job_alert.py setup` from
the repository root. The launcher downloads and verifies the upstream script and directory on
first use. Its settings and history are separate from the web page. Enable phone delivery or
background checks during setup if wanted. Use `python scripts/job_alert.py uninstall` to
stop its scheduled checks. [Companion documentation](https://github.com/perryvegehan/job-alert)

## Run the FastAPI backend locally

From the repository root with Python 3.11 on Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn jobbloom.main:app --app-dir backend --host 127.0.0.1 --port 8000
```

On macOS or Linux, create the environment with `python3.11 -m venv .venv` and use `.venv/bin/python` in the remaining commands. For runtime dependencies alone, install `backend/requirements.txt`.

Open [the local API docs](http://127.0.0.1:8000/docs) to upload a PDF interactively. [Health](http://127.0.0.1:8000/health) returns `{"status":"ok"}`.

## Extract a resume

Send one multipart field named `file` to `POST /api/v1/resumes/extract`. Replace the example path with a local PDF.

```powershell
curl.exe -F "file=@C:\path\to\resume.pdf;type=application/pdf" http://127.0.0.1:8000/api/v1/resumes/extract
```

Example response for a one-page document:

```json
{
  "text": "Education\nCampus projects",
  "page_count": 1,
  "pages_without_text": []
}
```

Text follows the PDF's internal reading order. Check the result for multi-column layouts. For a mixed document, `pages_without_text` identifies pages that may need OCR. An image-only or blank document returns `422 no_text`.

| Limit | Local default |
| --- | --- |
| Upload | One `.pdf` file with `application/pdf` media type, at most 5 MiB |
| Request envelope | File limit plus 64 KiB, enforced as bytes arrive |
| Extraction | 25 pages and 100,000 output characters, including page separators |
| Work budget | 30 seconds to receive the form, 15 seconds to parse, four concurrent uploads per API process |

Errors return `{"code":"…","message":"…"}`. A malformed form returns 400, an upload timeout 408, a size or extraction limit 413, and an unsupported type or signature 415. An empty, malformed, password-protected or unreadable PDF returns 422. A full extraction queue returns 503 so the client can retry.

This milestone is intended for loopback development and has no account system. Uploads and extracted text stay in memory. Responses use `Cache-Control: no-store`. The service does not call an AI provider or retain documents for subsequent retrieval.

## Run the tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pip check
```

The suite generates synthetic PDFs and exercises the HTTP API and parser worker offline.

## Project guide

- [Engineering instructions](AGENTS.md)
- [Product architecture and reference review](docs/BLUEPRINT.md)
- [Milestones and acceptance gates](docs/ROADMAP.md)
- [Verified progress and blockers](docs/PROGRESS.md)
- [Frontend UI specification](docs/JOBBLOOM_UI_SPEC.md)
- [Beginner code map and exercises](docs/learning/CODE_MAP.md)

The application lives in `backend/jobbloom` and `frontend/`. API tests and synthetic fixtures live in `backend/tests`. Browser interaction tests live in `frontend/tests`.
