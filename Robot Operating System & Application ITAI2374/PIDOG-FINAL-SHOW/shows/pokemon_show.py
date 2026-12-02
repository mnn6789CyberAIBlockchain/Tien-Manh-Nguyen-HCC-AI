"""
PiDog Final Show - Pokemon Performance
Structured approximately 60-second choreography.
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
from audio.music_player import MusicPlayer


# =================================================
# POKEMON SHOW
# =================================================

def run_pokemon_show(dog):

    print("\n" + "=" * 60)
    print("🐶 STARTING POKEMON PERFORMANCE")
    print("=" * 60)

    music = MusicPlayer()

    try:

        # =================================================
        # PREPARE
        # =================================================

        dog.lie_down()

        dog.pause(1)

        dog.set_light(
            "yellow",
            bps=2
        )

        dog.speak(
            "Get ready for my Pokemon performance!"
        )

        dog.pause(1)

        dog.stand()

        dog.pause(1)


        # =================================================
        # OPENING — LET'S DANCE!
        # =================================================

        print("\n🎵 LET'S DANCE!")

        dog.set_light(
            "yellow",
            bps=3
        )

        dog.speak(
            "Let's dance!"
        )

        dog.pause(0.5)


        # =================================================
        # START MUSIC
        # =================================================

        print("\n🎵 Starting Pokemon music...")

        music_file = os.path.join(
            PROJECT_ROOT,
            "music",
            "pokemon_song.wav"
        )

        music.play(music_file)

        dog.pause(1)


        # =================================================
        # LISTENING TO THE MUSIC
        # Head movement + high five / paw gesture
        # =================================================

        print("\n🎧 PiDog is listening to the music...")

        dog.set_light(
            "blue",
            bps=3
        )

        # Look toward one side

        dog.head_move(
            yaw=15,
            pitch=5,
            speed=80
        )

        dog.pause(0.5)


        # Paw / high five gesture near the head

        print(
            "🐾 PiDog raises its paw and listens to the music..."
        )

        dog.high_five(
            speed=80
        )

        dog.pause(1)


        # Head moves as if following the music

        dog.head_move(
            yaw=-20,
            pitch=5,
            speed=85
        )

        dog.pause(0.6)

        dog.head_move(
            yaw=20,
            pitch=5,
            speed=85
        )

        dog.pause(0.6)

        dog.head_move(
            yaw=0,
            pitch=0,
            speed=85
        )

        dog.pause(0.5)


        # =================================================
        # DANCE SECTION 1
        # =================================================

        print("\n🎵 PiDog starts dancing...")

        dog.set_light(
            "yellow",
            bps=2
        )

        dog.head_move(
            yaw=25,
            pitch=5,
            speed=90
        )

        dog.pause(0.8)

        dog.head_move(
            yaw=-25,
            pitch=5,
            speed=90
        )

        dog.pause(0.8)

        dog.head_move(
            yaw=0,
            pitch=0,
            speed=90
        )

        dog.wag_tail(
            count=3,
            speed=105
        )

        dog.pause(2)


                # =================================================
        # WALK TOWARD AUDIENCE
        # =================================================

        print("\n🐾 PiDog walks toward the audience...")

        dog.set_light(
            "blue",
            bps=2
        )

        # Walk forward twice

        dog.action(
            "forward",
            speed=80
        )

        dog.action(
            "forward",
            speed=80
        )

        dog.pause(2)

        # One final step forward

        dog.action(
            "forward",
            speed=75
        )

        dog.pause(2)

        dog.wag_tail(
            count=2,
            speed=105
        )

        dog.pause(1)


        # =================================================
        # POKEMON SPECIAL MOVE
        # =================================================

        print("\n⚡ Pokemon Special Move!")

        dog.set_light(
            "red",
            bps=3
        )

        dog.action(
            "push_up",
            speed=85,
        )

        dog.pause(2)

        dog.stand()

        dog.pause(1)


        # Dramatic head movement

        dog.set_light(
            "purple",
            bps=3
        )

        dog.head_move(
            yaw=20,
            pitch=0,
            speed=100
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=-20,
            pitch=0,
            speed=100
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=0,
            pitch=0,
            speed=100
        )

        dog.pause(1)


        # =================================================
        # FINAL DANCE
        # =================================================

        print("\n🎶 Final Pokemon dance...")

        dog.set_light(
            "blue",
            bps=3
        )

        # Three intentional dance cycles

        for _ in range(3):

            dog.head_move(
                yaw=15,
                pitch=0,
                speed=100
            )

            dog.pause(0.4)

            dog.head_move(
                yaw=-15,
                pitch=0,
                speed=100
            )

            dog.pause(0.4)


        dog.head_move(
            yaw=0,
            pitch=0,
            speed=100
        )

        dog.wag_tail(
            count=3,
            speed=110
        )

        dog.pause(2)


        # =================================================
        # GRAND FINALE — TWO HIGH FIVES
        # =================================================

        print("\n✋ GRAND FINALE: HIGH FIVES!")

        dog.set_light(
            "yellow",
            bps=3
        )

        dog.speak(
            "High five!"
        )

        dog.high_five(
            speed=85
        )

        dog.pause(2)


        dog.speak(
            "One more high five!"
        )

        dog.high_five(
            speed=85
        )

        dog.pause(2)


        # =================================================
        # FINISH
        # =================================================

        print("\n🎵 Pokemon music finished.")

        music.stop()

        dog.set_light(
            "green",
            bps=2
        )

        dog.wag_tail(
            count=3,
            speed=100
        )

        dog.speak(
            "Thank you for watching my Pokemon performance!"
        )

        dog.pause(1)

        dog.lie_down()

        print("\n✅ Pokemon performance complete!")


    finally:

        # Always stop music safely

        music.stop()


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    dog = PiDogController()

    try:

        run_pokemon_show(dog)

    finally:

        dog.close()