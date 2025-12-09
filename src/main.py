# src/main.py
import pygame
import sys
import os
import time
import threading
import pyttsx3

from emotion import detect_emotion
from responses import get_response as get_response_rule    # keep your old rule-based
from responses_llm import get_response_llm                 # new: DeepSeek via Ollama
from robot import RobotFace

BLACK = (0, 0, 0)
WIDTH, HEIGHT = 640, 480
FPS = 60

# --- Audio setup ---
pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.init()

def speak(text: str):
    """
    Generate speech audio from text and play it asynchronously with pygame.mixer.
    """
    filename = f"speech_{int(time.time()*1000)}.wav"

    engine = pyttsx3.init(driverName='sapi5')
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.save_to_file(text, filename)
    engine.runAndWait()
    engine.stop()

    def _play_and_cleanup(path):
        try:
            sound = pygame.mixer.Sound(path)
            sound.play()
            # small delay so playback reliably starts before cleanup
            time.sleep(2.0)
        finally:
            try:
                os.remove(path)
            except OSError:
                pass

    threading.Thread(target=_play_and_cleanup, args=(filename,), daemon=True).start()

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Emotional Robot Simulation")
    clock = pygame.time.Clock()

    robot = RobotFace(width=WIDTH, height=HEIGHT, emotion="neutral")
    font = pygame.font.SysFont(None, 32)

    user_input = ""
    response_text = "Type something and press Enter."
    running = True

    # Mode: False = rule-based, True = LLM
    use_llm = True
    mode_text = "Mode: LLM (press M to toggle)"

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_m:
                    use_llm = not use_llm
                    mode_text = "Mode: LLM (press M to toggle)" if use_llm else "Mode: Rule-based (press M to toggle)"
                elif event.key == pygame.K_RETURN:
                    emo = detect_emotion(user_input)
                    robot.set_emotion(emo)

                    # Immediate feedback while generating
                    response_text = "Thinking..."

                    # Generate response
                    if use_llm:
                        response_text = get_response_llm(emo, user_input)
                    else:
                        response_text = get_response_rule(emo)

                    # Speak without blocking visuals
                    if response_text:
                        speak(response_text)

                    user_input = ""  # clear after pressing Enter
                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                else:
                    user_input += event.unicode

        # Update robot animation
        robot.update(dt)
        robot.draw(screen)

        # Draw user input
        input_surface = font.render("You: " + user_input, True, BLACK)
        screen.blit(input_surface, (20, HEIGHT - 70))

        # Draw robot response
        text_surface = font.render(response_text, True, BLACK)
        screen.blit(text_surface, (20, HEIGHT - 40))

        # Draw mode indicator
        mode_surface = font.render(mode_text, True, BLACK)
        screen.blit(mode_surface, (20, 20))

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
