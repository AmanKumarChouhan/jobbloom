# JobBloom frontend code map

Start with `frontend/app/page.tsx`. It chooses the welcome scene, crossing scene or dashboard. React state in this file tracks the journey stage, selected filename, saved job IDs, completed task IDs, skill answers, chosen role and daily study budget. Those values are kept in memory for the current page session.

## Main files

| File | What it does |
| --- | --- |
| `app/page.tsx` | Owns the journey and student interaction state. A run number ignores an outdated result after the student starts again. |
| `components/Journey.tsx` | Shows the resume picker, drag and drop, explorer, crossing signals and stage controls. |
| `components/World.tsx` and `lib/valley.ts` | Draw the landscape into a low-resolution canvas. The drawing is seeded so the scenery stays still when resized. |
| `public/explorer.svg`, `public/resume.svg` and `app/icon.svg` | Original pixel art for the explorer, resume and sprout logo. |
| `components/Dashboard.tsx` | Renders skill groups and job cards. Its button handlers update bookmarks, confirmations and details. |
| `components/Roadmap.tsx` | Shows the role-specific tasks, study estimate and practical project. The estimate divides remaining task hours by the chosen daily budget. |
| `components/Panel.tsx` | Provides a keyboard-friendly native dialog for job details, demo application and profile. |
| `lib/types.ts` and `lib/mock-data.ts` | Define the data shape and the fictional student, jobs, evidence, plans and projects. |
| `app/demo-profile/route.ts` and `lib/career-client.ts` | Serve and load the synthetic profile. The page depends on the `CareerClient` interface so a real API adapter can be added later. |
| `app/globals.css` and `app/dashboard.css` | Set colors, fonts, pixel borders, responsive layouts and motion rules. |
| `tests/journey.spec.ts` | Exercises the user journey and checks six viewport sizes with Playwright. |

## Request and state flow

```text
Choose PDF or Explore demo
        ↓
page.tsx starts a new run
        ↓
demoClient.load() → GET /demo-profile → synthetic CareerData
        ↓
upload → analyzing → matching → ready
        ↓
Dashboard and Roadmap read the same typed data
```

The PDF picker checks metadata only. The `File` object stays inside the picker and is never passed to `demoClient`. The progress stages describe a simulation. Skip animation waits for the sample response. Errors show Retry and Replace file. CSS `prefers-reduced-motion` removes movement while keeping stage labels.

To connect real results later, implement a second `CareerClient` that calls authenticated backend routes and returns the `CareerData` shape. Derive upload, analysis and matching stages from actual task status. Verify a student session before uploading a resume, and map evidence and eligibility fields from reviewed backend records. Keep the mock adapter available for tests and the demo.

## Three practical exercises

1. **Add a sample role.** Add a fifth job in `lib/mock-data.ts` with a unique ID, eligibility, readiness label, required skills and a plain-English reason. Add a matching plan if it needs learning. Verify that the dashboard and role selector render it and that `npm run typecheck` passes.
2. **Change the journey palette.** Edit the grass, sky and paper colors in `app/globals.css` and `lib/valley.ts`. Inspect the welcome, crossing and dashboard at 390px and 1440px. Keep text and focus outlines easy to read.
3. **Add a learning task.** Add a new task to the API internship plan in `lib/mock-data.ts`. Check how the total hours, study days and progress bar change when you mark it complete or change the daily budget. Extend the Playwright plan test with one assertion for the new total.
