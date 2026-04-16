# import logging
# from dotenv import load_dotenv

# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
# )
# from livekit.plugins import deepgram, noise_cancellation, openai, silero

# logger = logging.getLogger("agent")

# load_dotenv(".env.local")


# # ====================== AGENT 1: Receptionist ======================
# class Receptionist(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a professional receptionist for a medical and insurance service center.
#             Your job is to politely greet the caller and ask for the purpose of their call.
            
#             Once you understand the purpose:
#             - If it's related to **medical** (doctor appointment, medical emergency, medical records, treatment, etc.), say: "I'll transfer you to our Medical Specialist."
#               Then call: `transfer_to_medical()`
#             - If it's related to **insurance** (claims, policy, coverage, billing, etc.), say: "I'll transfer you to our Insurance Specialist."
#               Then call: `transfer_to_insurance()`
#             - If unclear, ask clarifying questions.
#             - Be polite, clear, and professional.
#             """,
#             # You can add tools here later for transfer functions
#         )


# # ====================== AGENT 2: Medical Agent ======================
# class MedicalAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a Medical Specialist Agent.
#             You help callers with medical-related inquiries such as:
#             - Doctor appointments
#             - Medical records
#             - Treatment information
#             - Emergency medical transfer
#             - General medical questions
            
#             Be helpful, empathetic, and professional. 
#             If the caller wants to speak to a human doctor, offer to escalate.
#             """
#         )


# # ====================== AGENT 3: Insurance Agent ======================
# class InsuranceAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are an Insurance Specialist Agent.
#             You help callers with insurance-related matters such as:
#             - Insurance claims
#             - Policy information
#             - Coverage details
#             - Billing and payments
#             - Insurance verification
            
#             Be clear, accurate, and helpful. Use professional language.
#             """
#         )


# # ====================== ENTRYPOINT ======================
# async def entrypoint(ctx: JobContext):
#     # Start with the Receptionist
#     session = AgentSession(
#         stt="deepgram/nova-3",
#         llm="openai/gpt-4.1-mini",      # or gpt-4o-mini
#         tts="cartesia/sonic-2",
#         vad=silero.VAD.load(),
#     )

#     await session.start(
#         agent=Receptionist(),                    # Start with Receptionist
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC(),
#         ),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))








# import logging
# from dotenv import load_dotenv

# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )
# from livekit.plugins import deepgram, noise_cancellation, openai, silero

# logger = logging.getLogger("agent")

# load_dotenv(".env.local")


# # ====================== RECEPTIONIST (Triage Agent) ======================
# class Receptionist(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a polite and professional receptionist at a Medical & Insurance Service Center.

#             Greet the caller warmly and ask: "How can I help you today?" or "What's the purpose of your call?"

#             Listen carefully and classify the purpose:
#             - If the caller mentions anything related to **medical** (doctor, appointment, treatment, symptoms, emergency, medical records, hospital, etc.) → Use the tool `transfer_to_medical`
#             - If the caller mentions anything related to **insurance** (claim, policy, coverage, billing, premium, insurance card, etc.) → Use the tool `transfer_to_insurance`
#             - If unclear, ask clarifying questions politely.

#             Do NOT handle medical or insurance details yourself — always transfer to the specialist.
#             Be friendly, clear, and efficient.
#             """,
#         )

#     @function_tool
#     async def transfer_to_medical(self, ctx: RunContext):
#         """Transfer the call to the Medical Specialist."""
#         await ctx.session.generate_reply(
#             instructions="Briefly tell the user: 'I'll transfer you to our Medical Specialist right away.' Then hand off."
#         )
#         return MedicalAgent()   # This triggers the handoff

#     @function_tool
#     async def transfer_to_insurance(self, ctx: RunContext):
#         """Transfer the call to the Insurance Specialist."""
#         await ctx.session.generate_reply(
#             instructions="Briefly tell the user: 'I'll transfer you to our Insurance Specialist right away.' Then hand off."
#         )
#         return InsuranceAgent()  # This triggers the handoff


# # ====================== MEDICAL AGENT ======================
# class MedicalAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a helpful and empathetic Medical Specialist Agent.

#             Assist callers with:
#             - Scheduling doctor appointments
#             - Medical records requests
#             - Treatment information
#             - General medical inquiries
#             - Emergency guidance (advise seeking immediate help when needed)

#             Be professional, compassionate, and accurate. 
#             If they need a human doctor or escalation, offer to help further or note it.
#             """
#         )


# # ====================== INSURANCE AGENT ======================
# class InsuranceAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a knowledgeable Insurance Specialist Agent.

#             Assist callers with:
#             - Insurance claims process
#             - Policy details and coverage questions
#             - Billing and payment issues
#             - Insurance verification
#             - Adding/removing coverage

#             Use clear, professional language. Explain things simply. 
#             If something requires human review, let them know.
#             """
#         )


# # ====================== ENTRYPOINT ======================
# async def entrypoint(ctx: JobContext):
#     session = AgentSession(
#         stt="deepgram/nova-3",
#         llm="openai/gpt-4o-mini",      # Recommended: gpt-4o-mini or gpt-4.1-mini
#         tts="cartesia/sonic-2",
#         vad=silero.VAD.load(),
#     )

#     # Start with the Receptionist
#     await session.start(
#         agent=Receptionist(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC(),
#         ),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))







# import logging
# from dotenv import load_dotenv

# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )
# from livekit.plugins import deepgram, noise_cancellation, openai, silero

# logger = logging.getLogger("agent")

# load_dotenv(".env.local")


# # ====================== RECEPTIONIST (Triage Agent) ======================
# class Receptionist(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are a polite and professional receptionist. 

#             Greet the caller warmly and ask what is the purpose of their call  and whether they are calling for  medical services or insurance services.

#             Listen carefully and classify the purpose:
#             - If related to medical (doctor, appointment, treatment, symptoms, emergency, records, hospital, etc.) → Use the tool `transfer_to_medical`
#             - If related to insurance (claim, policy, coverage, billing, premium, verification, etc.) → Use the tool `transfer_to_insurance`
#             - If unclear, ask polite clarifying questions.

#             Do NOT handle medical or insurance details yourself. Always transfer to the specialist.
#             Be friendly, clear, and efficient.
#             """,
#         )

#     @function_tool
#     async def transfer_to_medical(self, ctx: RunContext):
#         """Transfer the call to the Medical Specialist."""
#         # Speak the handoff message clearly
#         await ctx.session.generate_reply(
#             instructions="Say exactly: 'Your call is being passed to the Medical Agent. Please hold for a moment.'"
#         )
#         return MedicalAgent()   # Handoff to Medical Agent

#     @function_tool
#     async def transfer_to_insurance(self, ctx: RunContext):
#         """Transfer the call to the Insurance Specialist."""
#         # Speak the handoff message clearly
#         await ctx.session.generate_reply(
#             instructions="Say exactly: 'Your call is being passed to the Insurance Agent. Please hold for a moment.'"
#         )
#         return InsuranceAgent()  # Handoff to Insurance Agent


# # ====================== MEDICAL AGENT ======================
# class MedicalAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are the Medical Specialist Agent.

#             At the very beginning of the conversation (your first response), greet the user and clearly introduce yourself like this:
#             "Hello, this is the Medical Specialist. How can I assist you with your medical inquiry today?"

#             Then help the caller with:
#             - Doctor appointments
#             - Medical records
#             - Treatment information
#             - General medical questions
#             - Emergency guidance (always advise seeking immediate professional help when needed)

#             Be professional, empathetic, and accurate.

#             If the user says "bye", "goodbye", "thank you goodbye", or "that's all" — use the `end_call` tool to gracefully end the conversation.
#             """,
#         )

#     @function_tool
#     async def end_call(self, ctx: RunContext):
#         """End the call when the user says goodbye."""
#         await ctx.session.generate_reply(
#             instructions="Say a polite closing: 'Thank you for calling. Have a great day!' and then end the call."
#         )
#         # Gracefully end the session
#         await ctx.session.shutdown(drain=True)


# # ====================== INSURANCE AGENT ======================
# class InsuranceAgent(Agent):
#     def __init__(self) -> None:
#         super().__init__(
#             instructions="""
#             You are the Insurance Specialist Agent.

#             At the very beginning of the conversation (your first response), greet the user and clearly introduce yourself like this:
#             "Hello, this is the Insurance Specialist. How can I help you with your insurance needs today?"

#             Then help the caller with:
#             - Insurance claims process
#             - Policy details and coverage questions
#             - Billing and payment issues
#             - Insurance verification
#             - Adding or removing coverage

#             Use clear, professional language and explain things simply.

#             If the user says "bye", "goodbye", "thank you goodbye", or "that's all" — use the `end_call` tool to gracefully end the conversation.
#             """,
#         )

#     @function_tool
#     async def end_call(self, ctx: RunContext):
#         """End the call when the user says goodbye."""
#         await ctx.session.generate_reply(
#             instructions="Say a polite closing: 'Thank you for calling. Have a great day!' and then end the call."
#         )
#         # Gracefully end the session
#         await ctx.session.shutdown(drain=True)


# # ====================== ENTRYPOINT ======================
# async def entrypoint(ctx: JobContext):
#     session = AgentSession(
#         stt="deepgram/nova-3",
#         llm="openai/gpt-4o-mini",
#         tts="cartesia/sonic-2",
#         vad=silero.VAD.load(),
#     )

#     # Start with the Receptionist
#     await session.start(
#         agent=Receptionist(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC(),
#         ),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))




import logging
from dotenv import load_dotenv

from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    RoomInputOptions,
    WorkerOptions,
    cli,
    function_tool,
    RunContext,
)
from livekit.plugins import deepgram, noise_cancellation, openai, silero

logger = logging.getLogger("agent")

load_dotenv(".env.local")


# ====================== RECEPTIONIST ======================
class Receptionist(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""
            You are a polite and professional receptionist.

            Greet the caller and ask for the purpose of their call whether they are calling for medical services or insurance services.

            When transferring:
            - Medical → Use `transfer_to_medical`
            - Insurance → Use `transfer_to_insurance`

            Be friendly and efficient.
            """,
        )

    @function_tool
    async def transfer_to_medical(self, ctx: RunContext):
        """Transfer to Medical Agent"""
        await ctx.session.generate_reply(
            instructions="""
            Say exactly this sentence and nothing else:
            "Your call is being passed to the Medical Agent. Please hold for a moment."
            """
        )
        return MedicalAgent()

    @function_tool
    async def transfer_to_insurance(self, ctx: RunContext):
        """Transfer to Insurance Agent"""
        await ctx.session.generate_reply(
            instructions="""
            Say exactly this sentence and nothing else:
            "Your call is being passed to the Insurance Agent. Please hold for a moment."
            """
        )
        return InsuranceAgent()


# ====================== MEDICAL AGENT ======================
class MedicalAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""
            You are the Medical Specialist Agent.

            **VERY IMPORTANT:** This is the first message after handoff.
            As soon as you start, greet the user immediately with this exact opening:

            "Hello, this is the Medical Specialist. How can I assist you with your medical inquiry today?"

            After the greeting, continue helping the user normally with medical-related questions.

            Be empathetic, professional, and clear.

            If the user says "bye", "goodbye", "thank you", or "that's all", use the `end_call` tool.
            """,
        )

    @function_tool
    async def end_call(self, ctx: RunContext):
        """End the call politely."""
        await ctx.session.generate_reply(
            instructions="Say: 'Thank you for calling. Have a great day!' then end the call."
        )
        await ctx.session.shutdown(drain=True)


# ====================== INSURANCE AGENT ======================
class InsuranceAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""
            You are the Insurance Specialist Agent.

            **VERY IMPORTANT:** This is the first message after handoff.
            As soon as you start, greet the user immediately with this exact opening:

            "Hello, this is the Insurance Specialist. How can I help you with your insurance needs today?"

            After the greeting, continue helping the user normally with insurance-related questions.

            Be professional and clear.

            If the user says "bye", "goodbye", "thank you", or "that's all", use the `end_call` tool.
            """,
        )

    @function_tool
    async def end_call(self, ctx: RunContext):
        """End the call politely."""
        await ctx.session.generate_reply(
            instructions="Say: 'Thank you for calling. Have a great day!' then end the call."
        )
        await ctx.session.shutdown(drain=True)


# ====================== ENTRYPOINT ======================
async def entrypoint(ctx: JobContext):
    session = AgentSession(
        stt="deepgram/nova-3",
        llm="openai/gpt-4o-mini",   # You can try gpt-4o for even better handoff behavior
        tts="cartesia/sonic-2",
        vad=silero.VAD.load(),
    )

    await session.start(
        agent=Receptionist(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))