from fastapi import FastAPI

from jobfit.config import settings
from jobfit.routers import health, jobs

app = FastAPI(title=settings.app_name)

app.include_router(health.router)
app.include_router(jobs.router)
