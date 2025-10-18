import logging
import asyncio
import httpx # Used to invoke the Handoff Webhook

from livekit import agents
from livekit.agents import Agent, AgentSession, JobContext, function_tool
from livekit.plugins import openai, elevenlabs, silero
from app.core.config import settings
from app.models.supervisor import HandoffRequest

logger = logging.getLogger("dlai-agent")

class Assistant(Agent):
    def __init__(self) -> None:
        # Configuration is loaded from livekit.agents by default or can be explicitly passed
        llm = openai.LLM(model="gpt-4o")
        stt = openai.STT()
        tts = elevenlabs.TTS()
        silero_vad = silero.VAD.load()

        super().__init__(
            instructions="""
                You are a helpful assistant communicating via voice. 
                Your purpose is to answer simple queries about specific topics.
                If the user asks about a topic outside your knowledge base or requires complex human assistance, 
                you MUST use the 'transfer_to_human' tool immediately.
            """,
            stt=stt,
            llm=llm,
            tts=tts,
            vad=silero_vad,
        )

    @function_tool
    async def transfer_to_human(self, reason: str) -> None:
        """
        Transfers the conversation to a human supervisor when the agent cannot answer
        the question (e.g., it's outside the agent's knowledge base or requires special permissions).
        The agent will be stopped after this tool is called.
        """
        
        # 1. Prepare Handoff Data
        room_name = self.room.name
        participant_sid = self.room.local_participant.sid
        # Get the full transcript from the ChatContext
        full_transcript = "\n".join([f"{msg.role}: {msg.text}" for msg in self.chat_ctx.messages if msg.text])

        handoff_data = HandoffRequest(
            room_name=room_name,
            participant_sid=participant_sid,
            transcript=full_transcript,
            reason=reason
        )

        logger.info(f"Invoking handoff webhook for reason: {reason}")
        
        # 2. Invoke the Handoff Webhook (FastAPI endpoint)
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    settings.AGENT_HANDOFF_WEBHOOK,
                    json=handoff_data.dict(),
                    timeout=5.0
                )
                response.raise_for_status()
                logger.info(f"Handoff webhook successful: {response.json()}")
            except httpx.HTTPStatusError as e:
                logger.error(f"Handoff webhook failed: HTTP error: {e}")
            except httpx.RequestError as e:
                logger.error(f"Handoff webhook failed: Request error: {e}")
        
        # 3. Interrupt the agent and signal a stop (handoff is complete)
        await self.session.say("I'm transferring you to a human supervisor now. Please wait.")
        await self.session.interrupt()
        # Raise an exception or use an appropriate mechanism to stop the agent's main loop
        raise agents.StopJobException("Handed off to human supervisor.")

async def entrypoint(ctx: JobContext):
    # This is the entrypoint that LiveKit uses to start the agent job
    await ctx.connect()
    session = AgentSession()

    await session.start(
        room=ctx.room,
        agent=Assistant()
    )