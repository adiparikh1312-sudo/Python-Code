import pygame
import sys
pygame.init()
WIDTH = 1000
HEIGHT = 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wildlife Information Display")
background = pygame.image.load("/Users/adityaparikh/Desktop/Home/Python Code/Lesson31/background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
wildlife = pygame.image.load("/Users/adityaparikh/Desktop/Home/Python Code/Lesson31/elephant.png")
wildlife = pygame.transform.smoothscale(wildlife, (400, 400))
heading_font = pygame.font.SysFont("Arial", 45, bold=True)
fact_font = pygame.font.SysFont("Arial", 25)
small_font = pygame.font.SysFont("Arial", 20)
heading = heading_font.render(
    "AMAZING ELEPHANTS", True, (255, 255, 255)
)
fact = [
    "Elephants are the largest land animals",
    "on Earth. They have excellent memories",
    "and can communicate using low-frequency",
    "sounds that travel long distances!"
]
fact_text = [
    fact_font.render(line, True, (255, 255, 255))
    for line in fact
]
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))

    screen.blit(wildlife, (520, 180))

    screen.blit(heading, (60, 100))
    panel = pygame.Surface((430, 220), pygame.SRCALPHA)
    panel.fill((0, 0, 0, 170))
    screen.blit(panel, (50, 200))
    for i, line in enumerate(fact_text):
        screen.blit(line, (75, 235 + i * 40))
    footer = small_font.render(
        "WILDLIFE INFORMATION CENTRE", True, (255, 255, 255)
    )
    screen.blit(footer, (60, 570))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()
