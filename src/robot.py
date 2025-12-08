#Pygame drawing code 

import pygame
from dataclasses import dataclass

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 220, 0)
BLUE = (90, 160, 255)
RED = (255, 100, 100)
GREY = (210, 210, 210)

EMOTION_BG = {
    "happy": YELLOW,
    "sad": BLUE,
    "angry": RED,
    "neutral": GREY
}

@dataclass
class RobotFace:
    width: int = 640
    height: int = 480
    emotion: str = "neutral"
    blink_timer: float = 0.0
    blink_state: bool = False

    def draw(self, screen: pygame.Surface):
        bg = EMOTION_BG.get(self.emotion, GREY)
        screen.fill(bg)

        center_x = self.width // 2
        center_y = self.height // 2

        # Head
        pygame.draw.circle(screen, WHITE, (center_x, center_y), 160)

        # Eyes (blink)
        eye_y = center_y - 40
        eye_dx = 60
        eye_radius = 16
        if self.blink_state:
            # Draw closed eyes as lines
            pygame.draw.line(screen, BLACK, (center_x - eye_dx - eye_radius, eye_y),
                             (center_x - eye_dx + eye_radius, eye_y), 4)
            pygame.draw.line(screen, BLACK, (center_x + eye_dx - eye_radius, eye_y),
                             (center_x + eye_dx + eye_radius, eye_y), 4)
        else:
            pygame.draw.circle(screen, BLACK, (center_x - eye_dx, eye_y), eye_radius)
            pygame.draw.circle(screen, BLACK, (center_x + eye_dx, eye_y), eye_radius)

        # Mouth shape by emotion
        mouth_y = center_y + 60
        if self.emotion == "happy":
            pygame.draw.arc(screen, BLACK, (center_x - 70, mouth_y - 40, 140, 80),
                            3.14, 6.28, 5)  # smile
        elif self.emotion == "sad":
            pygame.draw.arc(screen, BLACK, (center_x - 70, mouth_y - 10, 140, 80),
                            3.14, 6.28, 5)  # frown
        elif self.emotion == "angry":
            # straight line, plus eyebrows
            pygame.draw.line(screen, BLACK, (center_x - 60, mouth_y),
                             (center_x + 60, mouth_y), 5)
            brow_y = eye_y - 20
            pygame.draw.line(screen, BLACK, (center_x - eye_dx - 25, brow_y + 10),
                             (center_x - eye_dx + 15, brow_y - 10), 5)
            pygame.draw.line(screen, BLACK, (center_x + eye_dx - 15, brow_y - 10),
                             (center_x + eye_dx + 25, brow_y + 10), 5)
        else:
            # neutral mouth
            pygame.draw.line(screen, BLACK, (center_x - 50, mouth_y),
                             (center_x + 50, mouth_y), 5)

    def update(self, dt: float):
        # simple blink every ~3 seconds
        self.blink_timer += dt
        if self.blink_timer > 2.8:
            self.blink_state = True
        if self.blink_timer > 3.0:
            self.blink_state = False
            self.blink_timer = 0.0

    def set_emotion(self, emotion: str):
        self.emotion = emotion
