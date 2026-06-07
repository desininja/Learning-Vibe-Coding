import pygame
import time
from pathlib import Path


def play_audio(file_path: str) -> None:
    pygame.mixer.init()
    audio = Path(file_path)
    if not audio.exists():
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    pygame.mixer.music.load(str(audio))
    pygame.mixer.music.play()

    print(f"Playing: {audio.name}")
    while pygame.mixer.music.get_busy():
        time.sleep(0.5)

    print("Done.")
    pygame.mixer.quit()


def main():
    audio_path = Path(__file__).parent.parent / "aag.mp3"
    play_audio(str(audio_path))


if __name__ == "__main__":
    main()
