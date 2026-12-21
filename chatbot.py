import os
from openai import OpenAI


def create_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set.")

    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )


def run_chat():
    client = create_client()
    messages = [
        {"role": "system", "content": "You are a helpful and friendly assistant."}
    ]

    print("Chatbot ready! Type 'quit' to exit.\n")

    while True:
        user_input = input("You ").strip()
        if user_input.lower() == "quit":
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=messages,
            )
            reply = response.choices[0].message.content
        except Exception as exc:
            print(f"Error: {exc}\n")
            messages.pop()
            continue

        print("Bot:", reply, "\n")
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    run_chat()