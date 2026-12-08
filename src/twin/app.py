import gradio as gr
from dotenv import load_dotenv
from google import genai
from google.genai import types
from context import SYSTEM_PROMPT
from tool import save_eamil_address_to_file

load_dotenv()

client = genai.Client()
def chat(message, history):
    gemini_contents = []
    for msg in (history or []):
        if not isinstance(msg,dict):
            continue
        role = "model" if msg["role"] == "assistant" else "user"
        content = msg["content"]
        text = content[0]["text"] if isinstance(content, list) else content
        gemini_contents.append(
            types.Content(role=role, parts=[types.Part.from_text(text=text)])
        )
    gemini_contents.append(
        types.Content(role="user", parts=[types.Part.from_text(text=message)])
    )
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = gemini_contents,
        config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT or "",
            tools = [save_eamil_address_to_file],
        )
    )
    return response.text
if __name__ == "__main__":
    gr.ChatInterface(chat).launch()
