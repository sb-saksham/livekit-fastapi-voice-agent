from typing import List
from app.models.supervisor import Supervisor, SupervisorCreate, SupervisorUpdate, AnswerQueryRequest, HandoffRequest

# Placeholder for a simple in-memory "database"
SUPERVISORS_DB = {}
NEXT_ID = 1

class SupervisorManager:

    def create_supervisor(self, supervisor_in: SupervisorCreate) -> Supervisor:
        global NEXT_ID
        supervisor_data = supervisor_in.dict()
        supervisor_id = NEXT_ID
        supervisor_data["id"] = supervisor_id
        SUPERVISORS_DB[supervisor_id] = Supervisor(**supervisor_data)
        NEXT_ID += 1
        return SUPERVISORS_DB[supervisor_id]

    def get_supervisor(self, supervisor_id: int) -> Supervisor | None:
        return SUPERVISORS_DB.get(supervisor_id)

    def list_supervisors(self) -> List[Supervisor]:
        return list(SUPERVISORS_DB.values())

    def update_supervisor(self, supervisor_id: int, supervisor_in: SupervisorUpdate) -> Supervisor | None:
        if supervisor_id not in SUPERVISORS_DB:
            return None
        current_data = SUPERVISORS_DB[supervisor_id].dict()
        update_data = supervisor_in.dict(exclude_unset=True)
        updated_item = current_data | update_data # Python 3.9+ for dict merge
        SUPERVISORS_DB[supervisor_id] = Supervisor(**updated_item)
        return SUPERVISORS_DB[supervisor_id]

    def delete_supervisor(self, supervisor_id: int) -> bool:
        if supervisor_id in SUPERVISORS_DB:
            del SUPERVISORS_DB[supervisor_id]
            return True
        return False

    def answer_query(self, query: AnswerQueryRequest):
        """Logic for a supervisor to respond to a handed-off query."""
        # 1. Log the answer to the handoff case (e.g., save to a database).
        print(f"Supervisor answered handoff {query.handoff_id}: {query.answer}")
        
        # 2. **Implement Logic to Send Response Back to LiveKit Room**
        #    This would likely involve using the LiveKit Server SDK to send a 
        #    DataMessage back to the user's room/participant based on the handoff_id.
        return {"status": "Answer processed", "handoff_id": query.handoff_id}

    def process_handoff(self, handoff_data: HandoffRequest):
        """Processes the webhook from the LiveKit Agent."""
        # 1. Save the HandoffRequest to a database with a status like "Pending".
        handoff_id = 123 # Dummy ID
        print(f"Handoff received (ID: {handoff_id}): Room={handoff_data.room_name}, Transcript='{handoff_data.transcript}'")
        
        # 2. Notify the available human supervisor (e.g., Slack, Email, dedicated UI).
        # 3. Return the handoff ID for the supervisor to use when answering.
        return {"status": "Handoff initiated", "handoff_id": handoff_id}