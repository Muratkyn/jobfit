from fastapi import APIRouter

from jobfit.schemas import Job, JobCreate

router = APIRouter(prefix="/jobs", tags=["jobs"])

# Temporary in-memory "database": lost when the server restarts.
jobs: list[Job] = []


@router.post("", response_model=Job, status_code=201)
def create_job(job_in: JobCreate) -> Job:
    job = Job(id=len(jobs) + 1, **job_in.model_dump())
    jobs.append(job)
    return job
