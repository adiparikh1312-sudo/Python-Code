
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
rocket_x = WIDTH//2 - rocket_width //2
rocket_y = HEIGHT - 80
rocket_speed = 7

bullets = []
bullets_speed = 9

fireballs = []
fireball_radius = 20
fireball_speed = 2

score = 0

game_over = False

def create_fireball():
    x = random.randint(fireball_radius, WIDTH - fireball_radius)
    y = random.randint(-150, -30)
    fireballs.append([x,y])

def reset_game():
    global rocket_x, bullets, score, game_over

    rocket_x = WIDTH//2 - rocket_width//2
    bullets = []
    fireballs = []
    score = 0
    game_over = False

    for _ in range(5):
        create_fireball()

def draw_rocket (x,y):
    pygame.draw.polygon(
        screen, BLUE,[
            (x + rocket_width//2, y),
            (x , y, + rocket_height),
            (x + rocket_width, y + rocket_height)
        ]
    )

    pygame.draw.circle(
        screen, WHITE,
        (x + rocket_width //2, y + 25), 7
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
    pygame. draw.circle(screen, RED, (x, y), fireball_radius)
    pygame.draw.circle(screen, ORANGE, (x, y), 13)
    pygame.draw.circle(screen, YELLOW, (x, y), 7)

reset_game()
running = True

while running:
    
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                bullet_x = rocket_x + rocket_width//2
                bullet_y = rocket_y
                bullets.append([bullet_x, bullet_y])

            if event.key == pygame.K_r and game_over:
                reset_game()
