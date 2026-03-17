import pygame
from config import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    CELL_SIZE,
    COLOR_GREEN,
    COLOR_DARK_GREEN,
    DIRECTION_RIGHT,
)


class Snake:
    """Класс, представляющий змейку"""

    def __init__(self):
        start_x = WINDOW_WIDTH // (2 * CELL_SIZE)
        start_y = WINDOW_HEIGHT // (2 * CELL_SIZE)

        self.body = [
            [start_x, start_y],
            [start_x - 1, start_y],
            [start_x - 2, start_y],
        ]

        self.direction = DIRECTION_RIGHT
        self.next_direction = DIRECTION_RIGHT
        self.grow = False

    def change_direction(self, new_direction):
        """Изменение направления с проверкой на разворот на 180 градусов"""
        opposite = (-self.direction[0], -self.direction[1])
        if new_direction != opposite:
            self.next_direction = new_direction

    def move(self):
        """Перемещение змейки"""
        self.direction = self.next_direction

        head_x = self.body[0][0] + self.direction[0]
        head_y = self.body[0][1] + self.direction[1]
        new_head = [head_x, head_y]

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def grow_snake(self):
        """Увеличение длины змейки"""
        self.grow = True

    def check_collision(self):
        """Проверка столкновений со стеной или с собой"""
        head_x, head_y = self.body[0]

        max_x = WINDOW_WIDTH // CELL_SIZE - 1
        max_y = WINDOW_HEIGHT // CELL_SIZE - 1

        if head_x < 0 or head_x > max_x or head_y < 0 or head_y > max_y:
            return True

        if self.body[0] in self.body[1:]:
            return True

        return False

    def draw(self, screen):
        """Отрисовка змейки"""
        for i, segment in enumerate(self.body):
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE

            color = COLOR_DARK_GREEN if i == 0 else COLOR_GREEN
            rect = pygame.Rect(x, y, CELL_SIZE - 1, CELL_SIZE - 1)
            pygame.draw.rect(screen, color, rect) 