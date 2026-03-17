import random
import pygame
from config import WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE, COLOR_RED


class Food:
    """Класс, представляющий еду"""

    def __init__(self, snake_body):
        self.position = self.generate_position(snake_body)

    def generate_position(self, snake_body):
        """Генерация позиции еды вне тела змейки"""
        max_x = WINDOW_WIDTH // CELL_SIZE - 1
        max_y = WINDOW_HEIGHT // CELL_SIZE - 1

        while True:
            x = random.randint(0, max_x)
            y = random.randint(0, max_y)
            position = [x, y]

            if position not in snake_body:
                return position

    def respawn(self, snake_body):
        """Появление еды в новой точке"""
        self.position = self.generate_position(snake_body)

    def draw(self, screen):
        """Отрисовка еды"""
        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE
        rect = pygame.Rect(x, y, CELL_SIZE - 1, CELL_SIZE - 1)
        pygame.draw.rect(screen, COLOR_RED, rect)