from dotenv import load_dotenv
import logging
import asyncio

from livekit import agents, rtc
from livekit.agents import AgentServer, AgentSession, Agent, room_io, JobProcess
from livekit.plugins import noise_cancellation, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

load_dotenv(".env.local")
logger = logging.getLogger("voice-agent")
# logger.setLevel(logging.INFO)
# logging.getLogger("livekit.agents").setLevel(logging.INFO)
# logging.basicConfig(level=logging.INFO)


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a helpful voice AI assistant.
            You eagerly assist users with their questions by providing information from your extensive knowledge.
            Your responses are concise, to the point, and without any complex formatting or punctuation including emojis, asterisks, or other symbols.
            You are funny, curious, friendly, and have a sense of humor.""",
        )


server = AgentServer()


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


server.setup_fnc = prewarm

FILLERS = {
    "um",
    "uh",
    "like",
    "you know",
    "i mean",
    "so",
    "actually",
    "basically",
    "right",
    "well",
    "hmm",
    "huh",
    "er",
    "ah",
    "oh",
    "okay",
    "ok",
}
NOT_FILLERS = {
    "i mean it",
    "you know what",
    "oh i see",
    "ah yes",
    "hmm interesting",
    "wait",
    "no",
    "stop",
}


@server.rtc_session()
async def my_agent(ctx: agents.JobContext):
    session = AgentSession(
        stt="assemblyai/universal-streaming:en",
        llm="openai/gpt-4.1-mini",
        # tts="cartesia/sonic-3:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        tts="inworld/inworld-tts-1-max:Ashley",
        # vad=silero.VAD.load(),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: (
                    noise_cancellation.BVCTelephony()
                    if params.participant.kind
                    == rtc.ParticipantKind.PARTICIPANT_KIND_SIP
                    else noise_cancellation.BVC()
                ),
            ),
        ),
    )

    agent_was_speaking = False

    @session.on("agent_state_changed")
    def on_agent_state_changed(event):
        nonlocal agent_was_speaking
        agent_was_speaking = event.old_state == "speaking"

    def is_filler(text: str) -> bool:
        if text in NOT_FILLERS:
            print(f"Not a filler: {text}")
            return False
        return text in FILLERS  # or len(text.split()) <= 1

    async def handle_interruption():
        await session.generate_reply(allow_interruptions=False)

    @session.on("user_input_transcribed")
    def on_user_transcript(event):

        if event.is_final:

            text = event.transcript.lower().strip()
            print(f"Final transcript: {text}")

            if agent_was_speaking:
                if is_filler(text):
                    print(f"Detected filler: {text}")
                    asyncio.create_task(handle_interruption())

    @session.on("user_state_changed")
    def on_user_state(event):
        if event.new_state == "speaking":
            logger.info("User started speaking")

    @session.on("agent_state_changed")
    def on_agent_state(event):
        if event.new_state == "speaking":
            logger.info("Agent started speaking")

    await session.generate_reply(
        instructions="Greet the user and offer your assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(server)
