
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Sprite Destroyer")

clock = pygame.time.Clock()

# Player
player = pygame.Rect(380, 500, 40, 40)

# Seven enemies
enemies = []

for i in range(7):
    x = random.randint(0, 760)
    y = random.randint(0, 450)
    enemies.append(pygame.Rect(x, y, 40, 40))

score = 0

font = pygame.font.SysFont(None, 36)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    # Keep player inside screen
    player.x = max(0, min(player.x, 760))
    player.y = max(0, min(player.y, 560))

    # Check collisions
    for enemy in enemies:
        if player.colliderect(enemy):
            score += 1

            enemy.x = random.randint(0, 760)
            enemy.y = random.randint(0, 450)

    # Draw everything
    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, (0, 100, 255), player)

    for enemy in enemies:
        pygame.draw.rect(screen, (255, 0, 0), enemy)

    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (20, 20))

    pygame.display.update()

    clock.tick(60)

pygame.quit()
