# The entry point (Simulation loop)
BLACK = (0, 0, 0)

import pygame
import sys
import time

from emotion import detect_emotion
from responses import get_response
from robot import RobotFace

WIDTH, HEIGHT = 640, 480
FPS = 60

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Emotional Robot Simulation")
    clock = pygame.time.Clock()

    robot = RobotFace(width=WIDTH, height=HEIGHT, emotion="neutral")
    font = pygame.font.SysFont(None, 32)

    user_input = ""       # text the user types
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
