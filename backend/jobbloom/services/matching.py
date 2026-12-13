import asyncio
import logging
from datetime import datetime, timezone
from time import monotonic

import httpx

from jobbloom.errors import ResumeError
from jobbloom.providers.jobs import BOARDS, Board, fetch_board
from jobbloom.schemas.jobs import Job, MatchResult
from jobbloom.schemas.resumes import ExtractedResume
from jobbloom.services.skills import mentions

logger = logging.getLogger(__name__)


class Catalog:
    """One public snapshot per local API process, shared across concurrent searches."""

    def __init__(self, transport: httpx.AsyncBaseTransport | None = None, boards=BOARDS):
        self.boards = boards
        self.transport = transport
        self.cached = {}
        self.lock = asyncio.Lock()
        self.expires = 0.0
        self.jobs: list[Job] = []
        self.unavailable: list[str] = []
        self.checked_at = datetime.now(timezone.utc)

    async def refresh(self) -> None:
        async with self.lock:
            if monotonic() < self.expires:
                return
            async with httpx.AsyncClient(timeout=12, transport=self.transport) as client:
                limit = asyncio.Semaphore(12)
                async def load(board: Board):
                    cached = self.cached.get(board)
                    if cached and monotonic() < cached[0]:
                        return cached[1]
                    try:
                        async with limit:
                            jobs = await fetch_board(client, board)
                        self.cached[board] = (monotonic() + 1800, jobs)
                        return jobs
                    except (httpx.HTTPError, TimeoutError, ValueError, AttributeError, RecursionError, KeyError, IndexError, TypeError):
                        logger.warning("board_unavailable company=%s", board.company)
                        return None

                batches = await asyncio.gather(*(load(board) for board in self.boards))
            self.unavailable = sorted({b.company for b, jobs in zip(self.boards, batches) if jobs is None})
            self.jobs = list({j.url: j for jobs in batches if jobs for j in jobs}.values())
            self.checked_at = datetime.now(timezone.utc)
            self.expires = monotonic() + (900 if self.unavailable else 1800)


async def match_resume(resume: ExtractedResume, catalog: Catalog) -> MatchResult:
    skills = mentions(resume.text)
    if not skills:
        raise ResumeError("no_skills", "No supported skill terms found in this PDF.")
    await catalog.refresh()
    if not catalog.jobs and len(catalog.unavailable) == len({b.company for b in catalog.boards}):
        raise ResumeError("boards_down", "Job boards unavailable. Please try again later.", 503)
    evidence = set(skills)
    ranked = [(len(evidence.intersection(job.skills)), job) for job in catalog.jobs]
    ranked.sort(key=lambda pair: (-pair[0], not pair[1].early_career, pair[1].title))
    return MatchResult(skills=skills, jobs=[job for count, job in ranked if count],
                       scanned=len(catalog.jobs), unavailable=catalog.unavailable,
                       checked_at=catalog.checked_at, pages_without_text=resume.pages_without_text)
