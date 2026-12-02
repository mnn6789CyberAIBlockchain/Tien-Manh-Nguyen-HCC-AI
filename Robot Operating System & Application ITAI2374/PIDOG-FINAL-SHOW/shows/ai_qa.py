"""
PiDog Final Show
AI Question and Answer Demonstration

Uses Ollama when available.
Falls back to simulation responses when Ollama
is not available on the current computer.
"""

import os
import sys


# =================================================
# PROJECT ROOT IMPORT
# =================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


from pidog_controller import PiDogController
from ai.ollama_brain import ask_pidog


# =================================================
# AI Q&A SHOW
# =================================================

def run_ai_qa(dog):

    print("\n" + "=" * 60)
    print("🤖 PIDOG AI QUESTION & ANSWER")
    print("=" * 60)

    dog.set_light(
        "blue",
        bps=2
    )

    dog.speak(
        "Now it is time for my artificial intelligence demonstration."
    )

    dog.pause(1)

    dog.speak(
        "You can ask me a question. Type exit when you are finished."
    )

    dog.pause(1)

    # =================================================
    # QUESTION LOOP
    # =================================================

    while True:

        print("\n" + "-" * 55)

        question = input(
            "🎤 Audience question: "
        ).strip()

        # ---------------------------------------------
        # EXIT
        # ---------------------------------------------

        if question.lower() in [
            "exit",
            "quit",
            "stop"
        ]:

            print(
                "\n🐶 Ending AI demonstration..."
            )

            break

        # ---------------------------------------------
        # EMPTY QUESTION
        # ---------------------------------------------

        if not question:

            print(
                "⚠️ Please enter a question."
            )

            continue

        # ---------------------------------------------
        # LISTENING REACTION
        # ---------------------------------------------

        dog.set_light(
            "blue",
            bps=2
        )

        print(
            "\n🐶 PiDog is listening..."
        )

        dog.head_move(
            pitch=5,
            speed=70
        )

        dog.pause(0.5)

        # ---------------------------------------------
        # THINKING REACTION
        # ---------------------------------------------

        dog.set_light(
            "purple",
            bps=3
        )

        print(
            "🤖 PiDog is thinking..."
        )

        dog.head_move(
            yaw=15,
            speed=70
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=-15,
            speed=70
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=0,
            pitch=0,
            speed=70
        )

        # ---------------------------------------------
        # ASK AI
        # ---------------------------------------------

        try:

            answer = ask_pidog(question)

        except Exception as error:

            print(
                f"⚠️ AI error: {error}"
            )

            answer = (
                "Sorry, my AI system is not "
                "available right now."
            )

        # ---------------------------------------------
        # DISPLAY ANSWER
        # ---------------------------------------------

        print(
            f"\n🤖 PiDog: {answer}"
        )

        # ---------------------------------------------
        # SPEAK ANSWER
        # ---------------------------------------------

        dog.set_light(
            "green",
            bps=2
        )

        dog.speak(answer)

        # ---------------------------------------------
        # HAPPY REACTION
        # ---------------------------------------------

        dog.wag_tail(
            count=2,
            speed=90
        )

        dog.pause(1)

    # =================================================
    # ENDING
    # =================================================

    dog.set_light(
        "green",
        bps=2
    )

    dog.speak(
        "My artificial intelligence demonstration is complete."
    )

    dog.wag_tail(
        count=2,
        speed=90
    )

    dog.pause(1)

    return True


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    dog = PiDogController()

    try:

        run_ai_qa(dog)

    finally:

        dog.close()