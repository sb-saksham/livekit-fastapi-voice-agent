from fastapi import APIRouter, Depends
from app.models.supervisor import HandoffRequest
from app.services.supervisor_manager import SupervisorManager

router = APIRouter()
manager = SupervisorManager()

def get_manager():
    return manager

@router.post("")
def agent_handoff_webhook(handoff_data: HandoffRequest, mgr: SupervisorManager = Depends(get_manager)):
    """
    Webhook endpoint invoked by the LiveKit Agent when a conversation needs to be 
    handed off to a human supervisor.
    """
    # Note: In a production app, you might want a custom security check here 
    # to ensure the request is coming from your trusted agent worker.
    
    result = mgr.process_handoff(handoff_data)
    return result