import os
import uuid

from flask import Flask, redirect, render_template, request, session

from chatbot import create_client


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "development-only-secret")

SYSTEM_MESSAGE = {
    "role": "system",
    "content": "You are a helpful and friendly assistant.",
}
conversations = {}


def get_conversation():
    conversation_id = session.setdefault("conversation_id", str(uuid.uuid4()))
    return conversations.setdefault(
        conversation_id,
        [SYSTEM_MESSAGE.copy()],
    )


@app.get("/")
def index():
    return render_template("index.html", messages=get_conversation()[1:])


@app.post("/chat")
def chat():
    user_message = request.form.get("message", "").strip()
    if not user_message:
        return redirect("/")

    messages = get_conversation()
    messages.append({"role": "user", "content": user_message})

    try:
        response = create_client().chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
        )
        assistant_message = response.choices[0].message.content
        messages.append({"role": "assistant", "content": assistant_message})
    except Exception as exc:
        messages.pop()
        session["error"] = f"Could not generate a response: {exc}"

    return redirect("/")


@app.post("/clear")
def clear():
    conversation_id = session.pop("conversation_id", None)
    if conversation_id:
        conversations.pop(conversation_id, None)
    session.pop("error", None)
    return redirect("/")


@app.context_processor
def inject_error():
    error = session.pop("error", None)
    return {"error": error}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
