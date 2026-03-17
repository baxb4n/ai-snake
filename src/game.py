import sys
import pygame

from config import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    FPS,
    CELL_SIZE,
    COLOR_BLACK,
    COLOR_WHITE,
    COLOR_RED,
    COLOR_GRAY,
    DIRECTION_UP,
    DIRECTION_DOWN,
    DIRECTION_LEFT,
    DIRECTION_RIGHT,
)
from snake import Snake
from food import Food
from utils import setup_logger, load_highscore, save_highscore


class Game:
    """Главный класс игры"""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Змейка")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.game_over_font = pygame.font.Font(None, 48)

        self.logger = setup_logger()
        self.highscore = load_highscore()

        self.logger.info("Игра запущена")
        self.reset_game()

    def reset_game(self):
        """Сброс игры"""
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.score = 0
        self.game_over = False
        self.logger.info("Новая игра началась")

    def handle_events(self):
        """Обработка событий"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.logger.info("Пользователь закрыл окно игры")
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.logger.info("Пользователь нажал ESC и вышел из игры")
                    return False

                if self.game_over and event.key == pygame.K_r:
                    self.logger.info("Перезапуск игры по клавише R")
                    self.reset_game()
                    continue

                if not self.game_over:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(DIRECTION_UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(DIRECTION_DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(DIRECTION_LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(DIRECTION_RIGHT)

        return True

    def update(self):
        """Обновление логики"""
        if self.game_over:
            return

        self.snake.move()

        if self.snake.check_collision():
            self.game_over = True
            self.logger.info(f"Игра окончена. Счёт: {self.score}")

            if self.score > self.highscore:
                self.highscore = self.score
                save_highscore(self.highscore)
                self.logger.info(f"Новый рекорд: {self.highscore}")

            return

        if self.snake.body[0] == self.food.position:
            self.snake.grow_snake()
            self.food.respawn(self.snake.body)
            self.score += 1
            self.logger.info(f"Змейка съела еду. Текущий счёт: {self.score}")

            if self.score > self.highscore:
                self.highscore = self.score
                save_highscore(self.highscore)
                self.logger.info(f"Рекорд обновлён: {self.highscore}")

    def draw_grid(self):
        """Отрисовка сетки"""
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRAY, (x, 0), (x, WINDOW_HEIGHT))

        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRAY, (0, y), (WINDOW_WIDTH, y))

    def draw_score(self):
        """Отображение счёта и рекорда"""
        score_text = self.font.render(f"Счёт: {self.score}", True, COLOR_WHITE)
        highscore_text = self.font.render(f"Рекорд: {self.highscore}", True, COLOR_WHITE)

        self.screen.blit(score_text, (10, 10))
        self.screen.blit(highscore_text, (10, 40))

    def draw_game_over(self):
        """Экран окончания игры"""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))

        game_over_text = self.game_over_font.render("ИГРА ОКОНЧЕНА", True, COLOR_RED)
        text_rect = game_over_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 40)
        )
        self.screen.blit(game_over_text, text_rect)

        final_score_text = self.font.render(f"Ваш счёт: {self.score}", True, COLOR_WHITE)
        score_rect = final_score_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        )
        self.screen.blit(final_score_text, score_rect)

        highscore_text = self.font.render(
            f"Лучший результат: {self.highscore}", True, COLOR_WHITE
        )
        highscore_rect = highscore_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 35)
        )
        self.screen.blit(highscore_text, highscore_rect)

        restart_text = self.font.render("Нажмите R для перезапуска", True, COLOR_WHITE)
        restart_rect = restart_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 70)
        )
        self.screen.blit(restart_text, restart_rect)

    def draw(self):
        """Отрисовка всех элементов"""
        self.screen.fill(COLOR_BLACK)
        self.draw_grid()
        self.food.draw(self.screen)
        self.snake.draw(self.screen)
        self.draw_score()

        if self.game_over:
            self.draw_game_over()

        pygame.display.flip()

    def run(self):
        """Главный игровой цикл"""
        running = True

        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        self.logger.info("Программа завершена")
        pygame.quit()
        sys.exit()