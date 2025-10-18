import logging
from livekit import agents
from livekit.agents import WorkerOptions
from app.services.livekit_agent import entrypoint

# Logger for the worker
logger = logging.getLogger("livekit-worker")

def start_worker():
    """
    Function to run the LiveKit Worker. 
    This is what you would execute via a separate worker process/CLI.
    """
    logger.info("Starting LiveKit Agent Worker...")
    
    # WorkerOptions is the configuration for how the LiveKit Worker should run.
    worker_options = WorkerOptions(
        entrypoint_fnc=entrypoint,
        # worker_name="voice-assistant-worker", # optional custom name
    )

    # This function blocks and starts listening for jobs from the LiveKit server.
    # In a real deployment, you would run this command via a separate script or cli.
    agents.cli.run_app(worker_options) 

if __name__ == "__main__":
    # Example of how to run the worker locally (requires the LiveKit server to be running)
    start_worker()