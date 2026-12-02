"""
PiDog Final Show
Ollama AI Brain

Provides a simple function for sending questions
to a local Ollama model.
"""

import json
import urllib.request
import urllib.error


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "llama3.2:1b"


def ask_pidog(question):

    prompt = f"""
You are PiDog, a friendly AI-powered robotic dog
demonstrating artificial intelligence and robotics.

Answer the user's question briefly and naturally.

IMPORTANT RULES:

Keep answers under 3 short sentences.

Do not use roleplay actions in asterisks.

Do not say things like "wags tail" or "beeps".

Do not describe physical actions that you cannot actually perform.

Speak clearly for a live classroom demonstration.

When appropriate, mention your abilities: robotics, movement,
computer vision, object recognition, and artificial intelligence.

User question:
{question}
"""

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:

        request = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(data).encode("utf-8"),
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        with urllib.request.urlopen(
            request,
            timeout=60
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        answer = result.get(
            "response",
            ""
        ).strip()

        if not answer:

            return (
                "I am sorry, I could not generate "
                "an answer."
            )

        return answer

    except urllib.error.URLError:

        return (
            "My local AI brain is currently unavailable. "
            "Please make sure Ollama is running."
        )

    except Exception as error:

        print(f"⚠️ Ollama error: {error}")

        return (
            "Sorry, I had a problem processing "
            "that question."
        )


# =================================================
# TEST AI BRAIN
# =================================================

if __name__ == "__main__":

    print("🤖 Testing PiDog Ollama Brain...\n")

    question = input("Ask PiDog a question: ")

    answer = ask_pidog(question)

    print(f"\n🐶 PiDog: {answer}")