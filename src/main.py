# The entry point (Simulation loop)
# src/main.py
import pygame
import sys
import os
import time
import pyttsx3

from emotion import detect_emotion
from responses import get_response
from robot import RobotFace

BLACK = (0, 0, 0)
WIDTH, HEIGHT = 640, 480
FPS = 60

# --- Audio setup ---
pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.init()

def speak(text: str):
    """
    Generate speech audio from text and play it with pygame.mixer.
    Works reliably on Windows using SAPI5.
    """
    # Unique filename for each utterance
    filename = f"speech_{int(time.time()*1000)}.wav"

    # Generate speech to file
    engine = pyttsx3.init(driverName='sapi5')
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.save_to_file(text, filename)
    engine.runAndWait()
    engine.stop()

    # Play with pygame mixer
    sound = pygame.mixer.Sound(filename)
    sound.play()

    # Wait until playback finishes
    #while pygame.mixer.get_busy():
        #pygame.time.delay(100)

    # Clean up file
    try:
        os.remove(filename)
    except OSError:
        pass

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Emotional Robot Simulation")
    clock = pygame.time.Clock()

    robot = RobotFace(width=WIDTH, height=HEIGHT, emotion="neutral")
    font = pygame.font.SysFont(None, 32)

    user_input = ""
    response_text = "Type something and press Enter."
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_RETURN:
                    emo = detect_emotion(user_input)
                    robot.set_emotion(emo)
                    response_text = get_response(emo)

                    # Speak response reliably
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

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
