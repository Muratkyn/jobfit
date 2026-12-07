from fastapi import APIRouter, HTTPException

from jobfit.schemas import Job, JobCreate

router = APIRouter(prefix="/jobs", tags=["jobs"])

# Temporary in-memory "database": lost when the server restarts.
jobs: list[Job] = []


@router.post("", response_model=Job, status_code=201)
def create_job(job_in: JobCreate) -> Job:
    job = Job(id=len(jobs) + 1, **job_in.model_dump())
    jobs.append(job)
    return job


@router.get("", response_model=list[Job])
def list_jobs() -> list[Job]:
    return jobs


@router.get("/{job_id}", response_model=Job)
def get_job(job_id: int) -> Job:
    for job in jobs:
        if job.id == job_id:
            return job
    raise HTTPException(status_code=404, detail="Job not found")