# live_config.py - settings shared by both voice agents
import os
import asyncio
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import search_notes, list_tasks

load_dotenv()
_api_key = os.getenv("GEMINI_API_KEY")
gemini = genai.Client(api_key=_api_key) if _api_key else None


def get_gemini_client():
    """Return a Gemini client using GEMINI_API_KEY from backend/.env."""
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set in backend/.env")
    return genai.Client(api_key=api_key)


MODEL = "gemini-3.8-live"

search_notes_tool = {
    "name": "search_notes",
    "description": "Search the student's PDF notes for a topic.",
    "parameters": {
        "type": "OBJECT",
        "properties": {"query": {"type": "STRING"}},
        "required": ["query"],
    },
}

list_tasks_tool = {
    "name": "list_tasks",
    "description": "Read and list all saved study tasks from tasks.txt.",
    "parameters": {
        "type": "OBJECT",
        "properties": {},
    },
}

VOICE_TOOLS = {
    "search_notes": search_notes,
    "list_tasks": list_tasks,
}

CONFIG = {
    "response_modalities": ["AUDIO"],              # Gemini talks back
    "system_instruction": "You are Study Buddy, a friendly voice tutor. "
        "Keep answers short, like a real conversation. Reply in simple Hindi if the "
        "student speaks Hindi, or simple English otherwise. Use search_notes "
        "for anything about the student's notes (and say which file you used) and "
        "list_tasks to check saved to-dos.",
    "tools": [{"function_declarations": [search_notes_tool, list_tasks_tool]}],
    "input_audio_transcription": {},               # text of what you said
    "output_audio_transcription": {},              # text of what it said
}


async def answer_tool_call(session, tool_call):
    replies = []
    for fc in tool_call.function_calls:
        print(f"  🛠️  {fc.name}({fc.args})")
        fn = VOICE_TOOLS.get(fc.name)
        if fn:
            result = await asyncio.to_thread(fn, **(fc.args or {}))
        else:
            result = "Unknown tool"
        replies.append(
            types.FunctionResponse(
                id=fc.id,
                name=fc.name,
                response={"result": result},
            )
        )
    await session.send_tool_response(function_responses=replies)

