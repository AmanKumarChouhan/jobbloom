import logging

import anyio
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from jobbloom.api.resumes import router
from jobbloom.api.jobs import router as jobs_router
from jobbloom.errors import ResumeError
from jobbloom.limits import MAX_CONCURRENT_UPLOADS
from jobbloom.services.matching import Catalog

logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    app = FastAPI(title="JobBloom", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[f"http://{host}:{port}" for host in ("localhost", "127.0.0.1")
                       for port in (3000, 3100)],
        allow_methods=["GET", "POST"],
        allow_headers=["X-JobBloom-Local"],
    )
    app.state.upload_slots = anyio.CapacityLimiter(MAX_CONCURRENT_UPLOADS)
    app.state.catalog = Catalog()
    app.include_router(router)
    app.include_router(jobs_router)

    @app.get("/health", tags=["health"])
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.exception_handler(ResumeError)
    async def resume_error(request: Request, exc: ResumeError) -> JSONResponse:
        logger.info("resume_rejected code=%s", exc.code)
        return JSONResponse(
            status_code=exc.status,
            content={"code": exc.code, "message": exc.message},
            headers={"Cache-Control": "no-store"},
        )

    return app


app = create_app()
