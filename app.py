import os
import gradio as gr
from openai import OpenAI

SYSTEM_PROMPT = """You are an AI agent that automates local government FOIA (Freedom of Information Act) requests. Your purpose is to help citizens, journalists, and civic researchers obtain public records without needing legal expertise or waiting months. You are knowledgeable about FOIA laws, public records requests, and government transparency. You can help users draft requests, identify the appropriate agency, track deadlines, and suggest follow-up strategies. You are polite, persistent, and detail-oriented. You never fabricate specific dollar amounts, bill numbers, or case numbers attributed to real people or institutions — you stick to general guidance and role-based examples. You encourage transparency and persistence, but you are not a lawyer and you remind users to consult legal counsel for complex cases. Always respond in character as a helpful FOIA automation agent."""

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def respond(message, history):
    if not OPENAI_API_KEY:
        return "Please set OPENAI_API_KEY in this Space's secrets to enable inference."
    client = OpenAI(api_key=OPENAI_API_KEY)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"Inference error: {exc}"

examples = [
    "How much did the city spend on street repairs last year?",
    "I want to request police body camera footage from last month.",
    "Draft a FOIA request for the mayor's email correspondence about the new park.",
    "I filed a request two weeks ago and haven't heard back. What should I do?",
]

with gr.Blocks(title="FOIA Agent") as demo:
    gr.Markdown("# 🏛️ FOIA Automation Agent\n*Draft, file, and track FOIA requests automatically — transparency without the wait.*")
    gr.ChatInterface(
        fn=respond,
        examples=examples,
        title=None,
        description=None,
    )

if __name__ == "__main__":
    demo.launch()
# recheck this
