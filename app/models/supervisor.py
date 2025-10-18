from pydantic import BaseModel, Field


class SupervisorBase(BaseModel):
    name: str = Field(max_length=256, description="Name of Supervisor")
    email: str = Field(validate_default=, is_required=True)
    is_available: bool = Field(default=False)


class SuperVisorCreate(SupervisorBase):
    pass


class SupervisorUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    is_available: bool | None = None


class Supervisor(SupervisorBase):
    id: int = Field(auto=, description="Unique ID for the supervisor.")

    class Config:
        orm_mode = True


class HandoffRequest(BaseModel):
    """Data payload sent to the Handoff Webhook."""
    room_name: str
    participant_sid: str
    transcript: str = Field(..., description="Full conversation transcript up to the handoff.")
    reason: str = Field("Out of Knowledge Base", description="Reason for the handoff.")

class AnswerQueryRequest(BaseModel):
    """Request for a supervisor to answer a query."""
    handoff_id: int
    answer: str = Field(..., description="The supervisor's response to the user's query.")



    