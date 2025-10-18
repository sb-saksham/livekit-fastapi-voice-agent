import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    LIVEKIT_URL: str = os.getenv("LIVEKIT_URL", "ws://localhost:7880")
    LIVEKIT_API_KEY: str = os.getenv("LIVEKIT_API_KEY", "")
    LIVEKIT_API_SECRET: str = os.getenv("LIVEKIT_API_SECRET", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    ELEVEN_API_KEY: str = os.getenv("ELEVEN_API_KEY", "")

    # Webhook
    AGENT_HANDOFF_WEBHOOK: str = os.getenv("AGENT_HANDOFF_WEBHOOK", "")
    # AGENT_HANDOFF_WEBHOOK: str = ""


settings = Settings()