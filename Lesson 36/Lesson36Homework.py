
import pygame
import sys
import random

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rocket Fireball Shooter")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 50, 20)
ORANGE = (255, 140, 0)
BLUE = (30, 120, 255)
YELLOW = (255, 230, 0)

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)

rocket_width = 50
rocket_height = 60

rocket_x = WIDTH // 2 - rocket_width // 2
rocket_y = HEIGHT - 80
rocket_speed = 7

bullets = []
bullets_speed = 9

fireballs = []
fireball_radius = 20
fireball_speed = 2

score = 0
lives = 3
level = 1

game_over = False

level_message = False
level_message_time = 0


def create_fireball():
    x = random.randint(fireball_radius, WIDTH - fireball_radius)
    y = random.randint(-150, -30)
    fireballs.append([x, y])


def reset_game():
    global rocket_x, bullets, fireballs, score
    global lives, level, game_over
    global rocket_speed, bullets_speed, fireball_speed
    global level_message

    rocket_x = WIDTH // 2 - rocket_width // 2

    bullets = []
    fireballs = []

    score = 0
    lives = 3
    level = 1

    rocket_speed = 7
    bullets_speed = 9
    fireball_speed = 2

    game_over = False
    level_message = False

    for _ in range(5):
        create_fireball()


def draw_rocket(x, y):
    pygame.draw.polygon(
        screen, BLUE,
        [
            (x + rocket_width // 2, y),
            (x, y + rocket_height),
            (x + rocket_width, y + rocket_height)
        ]
    )

    pygame.draw.circle(
        screen, WHITE,
        (x + rocket_width // 2, y + 25), 7
    )

    pygame.draw.polygon(
        screen, ORANGE,
        [
            (x + 12, y + rocket_height),
            (x + 25, y + rocket_height + 15),
            (x + 38, y + rocket_height)
        ]
    )


def draw_fireball(x, y):
    pygame.draw.circle(screen, RED, (x, y), fireball_radius)
    pygame.draw.circle(screen, ORANGE, (x, y), 13)
    pygame.draw.circle(screen, YELLOW, (x, y), 7)


def draw_life_rocket(x, y):
    pygame.draw.polygon(
        screen, BLUE,
        [
            (x + 10, y),
            (x, y + 20),
            (x + 20, y + 20)
        ]
    )

    pygame.draw.polygon(
        screen, ORANGE,
        [
            (x + 5, y + 20),
            (x + 10, y + 28),
            (x + 15, y + 20)
        ]
    )


reset_game()

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                bullet_x = rocket_x + rocket_width // 2
                bullet_y = rocket_y
                bullets.append([bullet_x, bullet_y])

            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            rocket_x -= rocket_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            rocket_x += rocket_speed

        rocket_x = max(0, min(WIDTH - rocket_width, rocket_x))

        for bullet in bullets[:]:

            bullet[1] -= bullets_speed

            if bullet[1] < 0:
                bullets.remove(bullet)

        for fireball in fireballs[:]:

            fireball[1] += fireball_speed

            if fireball[1] + fireball_radius >= HEIGHT:

                fireballs.remove(fireball)
                lives -= 1

                if lives <= 0:
                    game_over = True
                    break

                create_fireball()

        for bullet in bullets[:]:

            for fireball in fireballs[:]:

                distance = (
                    (bullet[0] - fireball[0]) ** 2 +
                    (bullet[1] - fireball[1]) ** 2
                ) ** 0.5

                if distance < fireball_radius + 5:

                    if bullet in bullets:
                        bullets.remove(bullet)

                    if fireball in fireballs:
                        fireballs.remove(fireball)

                    score += 1

                    create_fireball()

                    if score % 5 == 0:

                        level += 1

                        rocket_speed += 1
                        bullets_speed += 1
                        fireball_speed += 0.5

                        level_message = True
                        level_message_time = pygame.time.get_ticks()

                    break

    screen.fill(BLACK)

    if not game_over:
        draw_rocket(rocket_x, rocket_y)

    for bullet in bullets:
        pygame.draw.circle(
            screen, YELLOW,
            (bullet[0], bullet[1]), 5
        )

    for fireball in fireballs:
        draw_fireball(fireball[0], fireball[1])

    score_text = font.render(
        f"Score: {score}", True, WHITE
    )

    screen.blit(score_text, (20, 20))

    level_text = font.render(
        f"Level: {level}", True, WHITE
    )

    screen.blit(level_text, (20, 60))

    lives_text = font.render(
        "Lives:", True, WHITE
    )

    screen.blit(lives_text, (WIDTH - 180, 20))

    for i in range(lives):
        draw_life_rocket(WIDTH - 90 + i * 30, 22)

    if level_message and not game_over:

        if pygame.time.get_ticks() - level_message_time < 1500:

            level_up_text = big_font.render(
                "LEVEL UP!", True, YELLOW
            )

            screen.blit(
                level_up_text,
                (
                    WIDTH // 2 - level_up_text.get_width() // 2,
                    200
                )
            )

        else:
            level_message = False

    if game_over:

        game_over_text = big_font.render(
            "GAME OVER", True, RED
        )

        final_score_text = font.render(
            f"Final Score: {score}", True, WHITE
        )

        restart_text = font.render(
            "Press R to Restart", True, WHITE
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                200
            )
        )

        screen.blit(
            final_score_text,
            (
                WIDTH // 2 - final_score_text.get_width() // 2,
                280
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                340
            )
        )

    pygame.display.update()

pygame.quit()
sys.exit()
