
from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os
import time

load_dotenv(override=True)

MODEL_NAME = "gemini-3.5-flash-lite"

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

gemini = OpenAI(
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url=GEMINI_BASE_URL
)

system = [
    {"role": "system", "content": TWIN_SYSTEM_PROMPT}
]


def normalize_history(history):
    messages = []

    for item in history or []:
        if isinstance(item, dict):
            messages.append(item)
            continue

        if isinstance(item, (list, tuple)) and len(item) >= 2:
            user_message, assistant_message = item[:2]

            if user_message:
                messages.append({
                    "role": "user",
                    "content": user_message
                })

            if assistant_message:
                messages.append({
                    "role": "assistant",
                    "content": assistant_message
                })

    return messages


def stream_words(text, delay=0.035):
    words = text.split(" ")
    current = ""

    for word in words:
        current = word if not current else f"{current} {word}"
        yield current
        time.sleep(delay)


def chat(message, history):
    messages = (
        system
        + normalize_history(history)
        + [{"role": "user", "content": message}]
    )

    response = gemini.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=tools
    )

    while response.choices[0].finish_reason == "tool_calls":

        assistant_message = response.choices[0].message
        tool_calls = assistant_message.tool_calls

        results = handle_tool_calls(tool_calls)

        messages.append(assistant_message)
        messages.extend(results)

        response = gemini.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=tools
        )

    answer = response.choices[0].message.content or ""

    yield from stream_words(answer)


if __name__ == "__main__":

    demo = gr.ChatInterface(
        fn=chat,
        examples=EXAMPLES,
        title="Digital Twin",
        description="Talk to my AI twin about my career",

        chatbot=gr.Chatbot(
            show_label=False,
            elem_id="twin-chatbot",
            height="calc(100dvh - 280px)",
            min_height=560,
            max_height="none"
        ),

        textbox=gr.Textbox(
            placeholder="Type a message...",
            show_label=False,
            elem_id="twin-input",
            submit_btn=True,
            stop_btn=True
        ),

        fill_height=True,
        fill_width=True,
        save_history=True
    )

    demo.launch(
        css=CSS,
        js=JS,
        theme=gr.themes.Base()
    )
