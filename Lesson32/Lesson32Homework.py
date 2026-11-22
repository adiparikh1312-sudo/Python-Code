
import pygame
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Sprite Adventure")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLUE = (40, 120, 255)
RED = (255, 60, 60)
BLACK = (0, 0, 0)

rect_width = 60
rect_height = 50

x = 100
y = 100
speed = 5

rectangle = pygame.Rect(x, y, rect_width, rect_height)

circle_x = 400
circle_y = 300
circle_radius = 45

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed

    if keys[pygame.K_RIGHT]:
        x += speed

    if keys[pygame.K_UP]:
        y -= speed

    if keys[pygame.K_DOWN]:
        y += speed

    x = max(0, min(x, WIDTH - rect_width))
    y = max(0, min(y, HEIGHT - rect_height))

    rectangle.x = x
    rectangle.y = y

    touching_circle = rectangle.colliderect(
        pygame.Rect(
            circle_x - circle_radius,
            circle_y - circle_radius,
            circle_radius * 2,
            circle_radius * 2
        )
    )

    touching_edge = (
        rectangle.left == 0 or
        rectangle.right == WIDTH or
        rectangle.top == 0 or
        rectangle.bottom == HEIGHT
    )

    visible = not touching_circle

    if touching_edge:
        rect_colour = RED
    else:
        rect_colour = BLUE

    screen.fill(WHITE)

    pygame.draw.circle(
        screen, BLACK,
        (circle_x, circle_y),
        circle_radius, 4
    )

    if visible:
        pygame.draw.rect(
            screen,
            rect_colour,
            rectangle
        )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()
