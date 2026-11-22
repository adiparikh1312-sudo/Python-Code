import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")
CLOCK = pygame.time.Clock()

FONT = pygame.font.SysFont("Arial", 40)

try:
    background = pygame.image.load("background.png")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except:
    background = pygame.Surface((WIDTH, HEIGHT))
    background.fill((200, 230, 255))

try:
    pet_image = pygame.image.load(r"/Users/adityaparikh/Desktop/Home/Python Code/Lesson34/pet.png").convert_alpha()
    pet_image = pygame.transform.scale(pet_image, (60, 60))
except:
    pet_image = pygame.Surface((60, 60))
    pet_image.fill((255, 150, 100))

pet_rect = pet_image.get_rect(center=(100, 100))
pet_speed = 5

food_group = pygame.sprite.Group()

class Food(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill((255, 220, 0))
        self.rect = self.image.get_rect(center=(x, y))

food_positions = [
    (200, 150), (400, 100), (600, 200),
    (150, 350), (350, 400), (650, 450),
    (500, 300), (250, 500)
]

for position in food_positions:
    food_group.add(Food(*position))

running = True

while running:
    CLOCK.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        pet_rect.x -= pet_speed
    if keys[pygame.K_RIGHT]:
        pet_rect.x += pet_speed
    if keys[pygame.K_UP]:
        pet_rect.y -= pet_speed
    if keys[pygame.K_DOWN]:
        pet_rect.y += pet_speed

    pet_rect.x = max(0, min(pet_rect.x, WIDTH - pet_rect.width))
    pet_rect.y = max(0, min(pet_rect.y, HEIGHT - pet_rect.height))

    for food in food_group:
        if pet_rect.colliderect(food.rect):
            food.kill()

    SCREEN.blit(background, (0, 0))
    food_group.draw(SCREEN)
    SCREEN.blit(pet_image, pet_rect)

    if len(food_group) == 0:
        message = FONT.render("You collected all the food!", True, (0, 150, 0))
        message_rect = message.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        SCREEN.blit(message, message_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()