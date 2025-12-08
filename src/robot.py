# src/robot.py
import pygame
from dataclasses import dataclass

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 220, 0)
BLUE = (90, 160, 255)
RED = (255, 100, 100)
GREY = (210, 210, 210)

# Emotion background top/bottom colors for gradient
EMOTION_BG = {
    "happy": ((255, 255, 200), (255, 220, 0)),
    "sad": ((150, 200, 255), (90, 160, 255)),
    "angry": ((255, 180, 180), (255, 100, 100)),
    "neutral": ((230, 230, 230), (210, 210, 210)),
}

def draw_gradient(screen, top_color, bottom_color):
    width, height = screen.get_size()
    for y in range(height):
        ratio = y / height
        r = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
        g = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
        b = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (width, y))

@dataclass
class RobotFace:
    width: int = 640
    height: int = 480
    emotion: str = "neutral"
    blink_timer: float = 0.0
    blink_state: bool = False

    def draw(self, screen: pygame.Surface):
        # Gradient background based on emotion
        top, bottom = EMOTION_BG.get(self.emotion, EMOTION_BG["neutral"])
        draw_gradient(screen, top, bottom)

        center_x = self.width // 2
        center_y = self.height // 2

        # Head with metallic outline
        pygame.draw.circle(screen, (200, 200, 210), (center_x, center_y), 160)
        pygame.draw.circle(screen, (100, 100, 120), (center_x, center_y), 160, 6)

        # Eyes
        eye_y = center_y - 40
        eye_dx = 60
        eye_radius = 20
        if self.blink_state:
            # Closed eyes
            pygame.draw.line(screen, BLACK, (center_x - eye_dx - eye_radius, eye_y),
                             (center_x - eye_dx + eye_radius, eye_y), 4)
            pygame.draw.line(screen, BLACK, (center_x + eye_dx - eye_radius, eye_y),
                             (center_x + eye_dx + eye_radius, eye_y), 4)
        else:
            # Eye whites
            pygame.draw.circle(screen, WHITE, (center_x - eye_dx, eye_y), eye_radius)
            pygame.draw.circle(screen, WHITE, (center_x + eye_dx, eye_y), eye_radius)
            # Pupils
            pygame.draw.circle(screen, BLACK, (center_x - eye_dx, eye_y), 8)
            pygame.draw.circle(screen, BLACK, (center_x + eye_dx, eye_y), 8)
            # Highlights
            pygame.draw.circle(screen, (180, 180, 255), (center_x - eye_dx - 4, eye_y - 4), 3)
            pygame.draw.circle(screen, (180, 180, 255), (center_x + eye_dx - 4, eye_y - 4), 3)

        # Mouth shape by emotion
        mouth_y = center_y + 60
        if self.emotion == "happy":
            pygame.draw.arc(screen, BLACK, (center_x - 70, mouth_y - 40, 140, 80),
                            3.14, 6.28, 5)  # smile
            # Cheeks
            pygame.draw.circle(screen, (255, 180, 180), (center_x - 90, center_y + 20), 20)
            pygame.draw.circle(screen, (255, 180, 180), (center_x + 90, center_y + 20), 20)
        elif self.emotion == "sad":
            pygame.draw.arc(screen, BLACK, (center_x - 70, mouth_y - 10, 140, 80),
                            3.14, 6.28, 5)  # frown
        elif self.emotion == "angry":
            # straight mouth
            pygame.draw.line(screen, BLACK, (center_x - 60, mouth_y),
                             (center_x + 60, mouth_y), 5)
            # eyebrows
            brow_y = eye_y - 20
            pygame.draw.line(screen, BLACK, (center_x - eye_dx - 25, brow_y + 10),
                             (center_x - eye_dx + 15, brow_y - 10), 5)
            pygame.draw.line(screen, BLACK, (center_x + eye_dx - 15, brow_y - 10),
                             (center_x + eye_dx + 25, brow_y + 10), 5)
        else:
            # neutral mouth
            pygame.draw.line(screen, BLACK, (center_x - 50, mouth_y),
                             (center_x + 50, mouth_y), 5)

        # Antenna
        pygame.draw.line(screen, (120, 120, 140), (center_x, center_y - 160),
                         (center_x, center_y - 200), 6)
        pygame.draw.circle(screen, (255, 50, 50), (center_x, center_y - 200), 12)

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
