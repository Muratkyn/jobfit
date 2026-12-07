from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    app: str


class JobCreate(BaseModel):
    title: str
    company: str
    description: str


class Job(JobCreate):
    id: int
