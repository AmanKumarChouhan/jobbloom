from fastapi import APIRouter, Request

from jobbloom.providers.jobs import DIRECTORY
from jobbloom.schemas.jobs import JobFeed

router = APIRouter(prefix="/api/v1/jobs", tags=["jobs"])


@router.get("/directory")
def directory() -> dict[str, list[str]]:
    return DIRECTORY


@router.get("/feed", response_model=JobFeed)
async def feed(request: Request) -> JobFeed:
    catalog = request.app.state.catalog
    await catalog.refresh()
    return JobFeed(jobs=catalog.jobs, companies=sorted({board.company for board in catalog.boards}),
                   careers=DIRECTORY, unavailable=catalog.unavailable, checked_at=catalog.checked_at)
