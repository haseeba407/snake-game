import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Snake settings
BLOCK_SIZE = 20
SPEED = 10

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)


def show_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, GREEN, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])


def message(text, color):
    msg = font.render(text, True, color)
    screen.blit(msg, (120, HEIGHT // 2))


def game():

    snake_x = WIDTH // 2
    snake_y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    snake_length = 1

    food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)

    score = 0

    running = True
    game_over = False

    while running:

        while game_over:

            screen.fill(BLACK)
            message("Game Over! Press C to Play Again or Q to Quit", RED)
            show_score(score)
            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False
                    game_over = False

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        running = False
                        game_over = False

                    if event.key == pygame.K_c:
                        game()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x_change = -BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -BLOCK_SIZE
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = BLOCK_SIZE
                    x_change = 0

        snake_x += x_change
        snake_y += y_change

        # Wall collision
        if (
            snake_x < 0
            or snake_x >= WIDTH
            or snake_y < 0
            or snake_y >= HEIGHT
        ):
            game_over = True

        screen.fill(BLACK)

        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE])

        snake_head = [snake_x, snake_y]
        snake.append(snake_head)

        if len(snake) > snake_length:
            del snake[0]

        # Self collision
        for block in snake[:-1]:
            if block == snake_head:
                game_over = True

        draw_snake(snake)
        show_score(score)

        pygame.display.update()

        # Food collision
        if snake_x == food_x and snake_y == food_y:
            food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
            food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
            snake_length += 1
            score += 1

        clock.tick(SPEED)

    pygame.quit()


game()