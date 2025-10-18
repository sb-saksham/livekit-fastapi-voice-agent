from fastapi import FastAPI
from app.api import supervisor, handoff
# from app.workers import agent_job # Only if you run the worker inside the app

app = FastAPI(
    title="LiveKit Voice Agent App",
    description="Backend for managing LiveKit Voice Agents and Human Supervisors.",
    version="1.0.0",
)

# Include API routers
app.include_router(supervisor.router, prefix="/api/v1/supervisor", tags=["Supervisor"])
app.include_router(handoff.router, prefix="/api/v1/handoff", tags=["Handoff"])

@app.get("/")
def health_check():
    return {"status": "ok", "service": "LiveKit Voice Agent Backend"}

# --- LiveKit Worker/Job Invocation ---
# In a production environment, you would typically run the worker separately.
# For local testing, you might run it via a separate script or cli.
# The LiveKit Agent Job is defined in app/workers/agent_job.py
# and usually runs via the LiveKit CLI tool or within a dedicated worker process.