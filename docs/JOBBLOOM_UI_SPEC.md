# JobBloom — Pixel Career Journey

**Version:** 1.0 | **Status:** Proposed UI specification | **Milestone:** Interactive frontend prototype

## 1. Product objective

A playful, Minecraft-inspired career dashboard for college students. Upload a resume, discover roles that fit now or after learning, and get a personalized learning roadmap and portfolio projects. Retain JobBloom's existing FastAPI backend and evidence-first architecture. This milestone uses explicitly labeled synthetic data; it does not claim to analyze resumes or fetch live jobs.

## 2. Visual identity

Create an original pixel/voxel world: grassy blocks, earthy paths, stone panels, a cute backpack-wearing explorer, chunky buttons, subtle pixel shadows and an inventory-inspired skill grid. Do not use official Minecraft textures, logos, characters, sounds or copied screens. Use original SVG/CSS art and locally available or appropriately licensed assets.

| Token | Proposed value | Use |
|---|---|---|
| Sky | #D9EEFF | Scene background |
| Paper | #FFF9E8 | Main cards |
| Grass | #A7D77D | Ready-now accents |
| Gold | #F4CB68 | Near-match accents |
| Coral | #EAA09A | Stretch-role accents |
| Stone | #D5D9D2 | Neutral panels |
| Soil | #8B624A | Scene details |
| Ink | #25352B | Readable text and borders |
| Signal blue | #599BD9 | Analysis state |

Use a pixel-style heading font only where readable, and a regular sans-serif for job descriptions and controls. Color never conveys meaning alone: include text and distinct icons. Use visible keyboard focus, sufficient contrast, and reduced-motion support. Avoid flashing, blocking animations, and sound by default.

## 3. Screen A — Resume upload

```text
+------------------------------------------------------------------+
| JOBBLOOM [sprout]                      Dashboard | Saved | Profile |
+------------------------------------------------------------------+
|                      YOUR CAREER ADVENTURE                        |
|             Every skill unlocks a new opportunity.                |
|                                                                  |
|  +-------------------------+      [pixel explorer + backpack]    |
|  |     [document icon]     |                  O                   |
|  |   Drop your resume      |                 /|\ [bag]            |
|  |   PDF, up to 5 MiB      |                 / \                  |
|  |     [Upload resume]     |                                      |
|  +-------------------------+                                      |
|   [Explore demo instead]                                          |
+------------------------------------------------------------------+
```

- Drag-and-drop and keyboard-accessible file picker. Accept one PDF; show filename, remove/replace action, validation errors and consent/privacy information before any real processing.
- Use the existing backend limit (reported 5 MiB) as the prototype default; inspect actual configuration before integration. The server remains authoritative.
- In mock mode, selecting a file only triggers the demo locally; no upload, text extraction, external transfer or persistence. Do not display invented skills as if extracted from that student's file.
- A clearly marked demo button lets students explore without a resume.

## 4. Screen B — Zebra crossing progress sequence

```text
       RED          BLUE          GREEN       (stylized signal)
      [ o ]         [ o ]         [ o ]

  [explorer + bag]  ->  || || || ||  ->  [career world]
                         crossing
  [Upload] ---------- [Analyze] ---------- [Discover]
               Checking your resume...       [Skip animation]
```

The resume item moves into the explorer's backpack. The explorer waits at the red light; blue represents analysis (a fictional UI signal, not a real traffic convention); green means results are ready and the explorer crosses the zebra crossing. Use original pixel art, transform-based animations and calm transitions. In mock mode the stages are a short, labeled simulation. In live mode stage transitions follow actual API/task state; never imply that a failed or unfinished analysis succeeded. A skip control skips visuals, not processing. Reduced-motion mode uses a static stage indicator. Error state stays on the current stage with a clear retry/replace action. No forced minimum wait after results are ready.

## 5. Screen C — Career dashboard

```text
+------------------------------------------------------------------+
| JOBBLOOM   [Demo badge]          [Change resume] [Saved] [Profile]  |
| Welcome, explorer!     Your next career checkpoint awaits.        |
+------------------------+-----------------------------------------+
| YOUR SKILL INVENTORY   | YOUR OPPORTUNITIES                       |
|                        |                                         |
| [G] Skills you know    | [G] READY NOW                            |
| [Python] [SQL] [Git]   | +-------------------------------------+ |
| Evidence: project ...  | | Backend Intern | Example Co.       | |
|                        | | Why: Python and SQL demonstrated   | |
| [Y] Learn fast to apply| | [Details] [Apply now] [Save]        | |
| [REST APIs] [Testing]  | +-------------------------------------+ |
| Estimate / prerequisites                                         |
|                        | [Y] QUICK UPGRADES                       |
| [R] Skills to learn    | +-------------------------------------+ |
| [Docker] [Cloud]       | | API Intern | Example Co.           | |
| Confirm knowledge first| | Gap: testing; estimated 1 week      | |
| [I know this] [Learn]  | | [Details] [Apply now] [View plan]   | |
|                        | +-------------------------------------+ |
| [?] Needs confirmation | [R] STRETCH ROLES                       |
| [Unverified skills]    | | Platform Intern | Example Co.      | |
|                        | | Gap: containers, deployment        | |
|                        | | [Details] [View roadmap] [Save]     | |
+------------------------+-----------------------------------------+
| LEVEL-UP ROADMAP:  [1 Basics] -> [2 Practice] -> [3 Build]          |
| PROJECTS TO UNLOCK MORE ROLES: [API project] [Container project]  |
+------------------------------------------------------------------+
```

Desktop: approximately 32% skill column / 68% opportunities; stack vertically on small screens without horizontal scrolling. Show green, yellow, red in that order. Use an independent neutral review state for unknown eligibility; do not confuse unknown with red. Each skill shows evidence state and linked roles; unverified skills ask the student for confirmation. Skill confirmation in the demo is session-only and updates the mock UI, not a claim of measured proficiency.

### Job cards and actions

Every card includes title, company, job type, location/work mode, readiness label, reason, required/preferred gaps, eligibility state, deadline/freshness when available, and details/save actions. Details opens a panel with evidence and learning links. Green and yellow cards show **Apply now** (and yellow additionally shows **View plan**); red cards emphasize **View roadmap**, with the official application link available in details for eligible/review roles. In mock mode Apply now opens a clear demo explanation, never a fake application or fabricated external URL. In real mode use verified official employer links; never auto-apply. Mandatory conflicts are excluded or shown separately with reasons, never simply colored red. Unknown mandatory requirements go to a review group. Readiness is not a hiring probability.

## 6. Screen D — Level-up roadmap and projects

Allow selection of a yellow or red target role; show the plan for that role, associated skills, prerequisites, estimated effort, learning tasks, progress and completion controls. Include a daily time budget control (e.g. 1, 2 or 3 hours) that changes illustrative scheduling. Do not promise mastery by a deadline. Resources must come from a verified catalog in live mode; mock resources are labeled and should not invent URLs.

Project cards: name, difficulty, estimated effort, target skills, target role IDs, description, milestones, and a tangible deliverable (e.g. GitHub repo with tests). Example: build a FastAPI task API, then add pytest and Docker. Show which opportunities each project may help prepare for, not guaranteed unlocks. Completing a task does not prove competence; invite student to add evidence or self-assess.

## 7. Interaction / component map

Use the existing frontend if present; otherwise create Next.js + TypeScript + Tailwind frontend following the proposed stack, with no unnecessary libraries. Use CSS/SVG first for original pixel art and animation. Suggested components (adapt to repo conventions):

```text
frontend/
  app/page.tsx                    # journey state and composition
  components/journey/
    ResumeUpload.tsx
    PixelExplorer.tsx
    CrossingScene.tsx
    ProgressStage.tsx
  components/dashboard/
    SkillInventory.tsx
    SkillTile.tsx
    JobReadinessSection.tsx
    JobCard.tsx
    JobDetails.tsx
    Roadmap.tsx
    ProjectCard.tsx
  lib/
    types.ts                      # typed UI data contract
    mock-data.ts                  # synthetic profiles/jobs/plans
    career-client.ts              # mock implementation now; API adapter later
  tests/                          # follow existing conventions
```

Keep page state explicit: idle, file_selected, analyzing, matching, ready, error. Track selected target role, saved IDs, task progress and skill confirmations. Demo has no sensitive persistence. Buttons must work or be clearly marked unavailable; do not show inert fake functionality.

## 8. Suggested typed frontend contract (illustrative)

```ts
type EvidenceState = 'demonstrated' | 'partial' | 'unverified'
  | 'student_confirmed_missing' | 'not_applicable';
type Eligibility = 'met_known_criteria' | 'review' | 'conflict';
type Readiness = 'green' | 'yellow' | 'red';
interface Skill { id: string; name: string; state: EvidenceState;
  evidenceIds: string[]; relatedJobIds: string[]; }
interface JobCardData { id: string; title: string; company: string;
  location: string | null; jobType: string | null;
  eligibility: Eligibility; readiness: Readiness | null;
  reason: string; gapSkillIds: string[]; estimatedLearningHours: number | null;
  applicationUrl: string | null; deadline: string | null;
  lastVerifiedAt: string | null; }
interface RoadmapTask { id: string; skillId: string; title: string;
  hours: number | null; prerequisiteIds: string[]; resourceIds: string[]; }
interface Project { id: string; title: string; skillIds: string[];
  targetJobIds: string[]; difficulty: string; deliverable: string; }
```

Color groups in mock mode are explicit fixture values. In production, eligibility is determined independently from relevance; readiness should use evidence-backed requirements, student-confirmed gaps, time budget and measured ranking, not arbitrary LLM percentages. Unknowns remain reviewable. LLMs may generate grounded explanations, learning plans and email drafts through approved providers later; the core UI and matching must work without them. No ADK or other orchestration dependency is necessary for this milestone.

## 9. Acceptance criteria

- Existing backend and tests are preserved; no real resume sent anywhere by prototype.
- First screen shows an original blocky explorer, backpack and functional PDF selection/demo entry.
- Resume-to-bag, red → blue → green signal, and crossing animation work; skip, retry and reduced-motion work.
- Dashboard shows skill inventory and all three job groups, plus unknown-eligibility review and empty states.
- Details, save, demo Apply now, role-linked roadmap and project interactions work; demo data clearly labeled throughout.
- Desktop and mobile layouts are readable, keyboard accessible and do not overflow.
- Frontend lint/typecheck/build and relevant interaction tests run; backend regression tests run if available. Report actual results and any visual/browser verification gaps.
- Update README and project progress; include `docs/learning/` code map, request/state flow, modification exercises and instructions for running the frontend.

## 10. Scope and next integration

This milestone delivers a working frontend prototype only, not live job recommendations, resume analysis, production readiness, authentication or external AI. Inspect existing code, preserve implemented features, and keep mock/live boundaries explicit. Do not deploy or push without approval. Next milestone: connect the verified resume and job endpoints, add secure per-user task status and evidence-based matching results, then enable grounded roadmap/project generation and reviewed application email drafts. Keep the architecture modular and avoid adding ADK until a concrete agent workflow justifies it.
