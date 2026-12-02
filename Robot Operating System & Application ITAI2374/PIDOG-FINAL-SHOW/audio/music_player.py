"""
PiDog Final Show
Music Player

Supports:
- Simulation mode on Windows
- Real music playback later on Raspberry Pi
"""

import os
import platform


class MusicPlayer:

    def __init__(self):

        self.process = None

        self.simulation = (
            platform.system() == "Windows"
        )


    def play(self, music_file):

        if not os.path.exists(music_file):

            print(
                f"⚠️ Music file not found: {music_file}"
            )

            print(
                "🎵 Continuing without music."
            )

            return

        if self.simulation:

            print(
                f"🎵 [SIMULATION] Playing music: "
                f"{os.path.basename(music_file)}"
            )

            return

        try:

            import subprocess

            self.process = subprocess.Popen(
                [
                    "aplay",
                    music_file
                ]
            )

            print(
                f"🎵 Playing: "
                f"{os.path.basename(music_file)}"
            )

        except Exception as error:

            print(
                f"⚠️ Music playback error: {error}"
            )


    def stop(self):

        if self.simulation:

            print(
                "🎵 [SIMULATION] Music stopped."
            )

            return

        if self.process:

            try:

                self.process.terminate()

            except Exception:

                pass

            finally:

                self.process = None