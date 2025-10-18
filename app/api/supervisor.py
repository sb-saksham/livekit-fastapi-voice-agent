from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.supervisor import Supervisor, SupervisorCreate, SupervisorUpdate, AnswerQueryRequest
from app.services.supervisor_manager import SupervisorManager

router = APIRouter()
manager = SupervisorManager()

# Dependency to get the manager instance
def get_manager():
    return manager

@router.post("/", response_model=Supervisor, status_code=201)
def create_supervisor(supervisor: SupervisorCreate, mgr: SupervisorManager = Depends(get_manager)):
    """Create a new human supervisor."""
    return mgr.create_supervisor(supervisor)

@router.get("/", response_model=List[Supervisor])
def list_supervisors(mgr: SupervisorManager = Depends(get_manager)):
    """List all registered supervisors."""
    return mgr.list_supervisors()

@router.get("/{supervisor_id}", response_model=Supervisor)
def get_supervisor(supervisor_id: int, mgr: SupervisorManager = Depends(get_manager)):
    """Retrieve a single supervisor by ID."""
    supervisor = mgr.get_supervisor(supervisor_id)
    if not supervisor:
        raise HTTPException(status_code=404, detail="Supervisor not found")
    return supervisor

@router.put("/{supervisor_id}", response_model=Supervisor)
def update_supervisor(supervisor_id: int, supervisor_update: SupervisorUpdate, mgr: SupervisorManager = Depends(get_manager)):
    """Update an existing supervisor's details."""
    supervisor = mgr.update_supervisor(supervisor_id, supervisor_update)
    if not supervisor:
        raise HTTPException(status_code=404, detail="Supervisor not found")
    return supervisor

@router.delete("/{supervisor_id}", status_code=204)
def delete_supervisor(supervisor_id: int, mgr: SupervisorManager = Depends(get_manager)):
    """Delete a supervisor."""
    if not mgr.delete_supervisor(supervisor_id):
        raise HTTPException(status_code=404, detail="Supervisor not found")

@router.post("/answer_query")
def answer_query(query: AnswerQueryRequest, mgr: SupervisorManager = Depends(get_manager)):
    """Endpoint for a supervisor to post their response to a handed-off query."""
    # In a real app, this would be secured (e.g., token-protected)
    return mgr.answer_query(query)