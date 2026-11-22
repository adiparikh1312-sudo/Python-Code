
import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Traffic Signal Simulator")
CLOCK = pygame.time.Clock()
FPS = 60

SKY = (190, 225, 245)
GRASS = (91, 160, 91)
ROAD = (58, 61, 66)
ROAD_LINE = (245, 245, 225)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
RED = (235, 65, 65)
YELLOW = (250, 205, 55)
GREEN = (55, 190, 95)
BLUE_CAR = (45, 125, 235)
ORANGE_CAR = (245, 145, 45)
PURPLE_CAR = (155, 95, 210)

FONT = pygame.font.SysFont("arial", 24, bold=True)
SMALL_FONT = pygame.font.SysFont("arial", 18)
BIG_FONT = pygame.font.SysFont("arial", 32, bold=True)

BOUNDARY_EVENT = pygame.USEREVENT + 1

ROAD_TOP = 235
ROAD_BOTTOM = 435
CAR_Y = 315
LEFT_BOUNDARY = 35
RIGHT_BOUNDARY = WIDTH - 185


class Car(pygame.sprite.Sprite):

    def __init__(self, x, y, colour):
        super().__init__()
        self.colour = colour
        self.velocity = 4
        self.direction = 1
        self.image = self.make_car_image(colour)
        self.rect = self.image.get_rect(midleft=(x, y))
        self._boundary_event_sent = False

    def make_car_image(self, colour):
        image = pygame.Surface((130, 62), pygame.SRCALPHA)

        pygame.draw.rect(image, colour, (8, 22, 112, 27), border_radius=9)

        pygame.draw.polygon(
            image, colour,
            [(31, 23), (48, 7), (88, 7), (105, 23)]
        )

        pygame.draw.polygon(
            image, (190, 225, 245),
            [(51, 11), (66, 11), (66, 22), (39, 22)]
        )

        pygame.draw.polygon(
            image, (190, 225, 245),
            [(72, 11), (86, 11), (99, 22), (72, 22)]
        )

        pygame.draw.circle(image, BLACK, (34, 49), 11)
        pygame.draw.circle(image, BLACK, (94, 49), 11)
        pygame.draw.circle(image, (190, 190, 190), (34, 49), 5)
        pygame.draw.circle(image, (190, 190, 190), (94, 49), 5)
        pygame.draw.circle(image, YELLOW, (115, 32), 4)

        return image

    def change_colour(self, colour):
        self.colour = colour
        center = self.rect.center
        self.image = self.make_car_image(colour)
        self.rect = self.image.get_rect(center=center)

    def update(self):
        self.rect.x += self.velocity * self.direction

        reached_right = self.direction == 1 and self.rect.right >= RIGHT_BOUNDARY
        reached_left = self.direction == -1 and self.rect.left <= LEFT_BOUNDARY

        if (reached_right or reached_left) and not self._boundary_event_sent:

            self.rect.right = min(self.rect.right, RIGHT_BOUNDARY) if reached_right else self.rect.right
            self.rect.left = max(self.rect.left, LEFT_BOUNDARY) if reached_left else self.rect.left

            event = pygame.event.Event(
                BOUNDARY_EVENT,
                {"side": "right" if reached_right else "left"}
            )

            pygame.event.post(event)
            self._boundary_event_sent = True

        if self._boundary_event_sent:

            if self.direction == 1 and self.rect.right < RIGHT_BOUNDARY - 12:
                self._boundary_event_sent = False

            elif self.direction == -1 and self.rect.left > LEFT_BOUNDARY + 12:
                self._boundary_event_sent = False


def draw_traffic_light(surface, x, y, active):

    pygame.draw.rect(surface, (45, 45, 48), (x, y, 76, 190), border_radius=14)

    pygame.draw.rect(
        surface, (100, 100, 105),
        (x + 8, y + 8, 60, 174), 3, border_radius=10
    )

    lights = [
        ("red", RED, (x + 38, y + 39)),
        ("yellow", YELLOW, (x + 38, y + 95)),
        ("green", GREEN, (x + 38, y + 151)),
    ]

    for name, colour, center in lights:

        shown = colour if name == active else tuple(max(35, int(c * 0.25)) for c in colour)

        pygame.draw.circle(surface, shown, center, 20)

        if name == active:
            pygame.draw.circle(surface, WHITE, center, 20, 2)

    pygame.draw.rect(surface, (75, 75, 75), (x + 31, y + 190, 14, 70))
    pygame.draw.rect(surface, (75, 75, 75), (x + 16, y + 254, 44, 10), border_radius=4)


def draw_scene(surface, car, signal, boundary_count, paused):

    surface.fill(SKY)

    pygame.draw.circle(surface, (255, 220, 95), (850, 85), 42)
    pygame.draw.rect(surface, GRASS, (0, ROAD_BOTTOM, WIDTH, HEIGHT - ROAD_BOTTOM))
    pygame.draw.rect(surface, ROAD, (0, ROAD_TOP, WIDTH, ROAD_BOTTOM - ROAD_TOP))

    pygame.draw.line(surface, WHITE, (0, ROAD_TOP), (WIDTH, ROAD_TOP), 5)
    pygame.draw.line(surface, WHITE, (0, ROAD_BOTTOM), (WIDTH, ROAD_BOTTOM), 5)

    for x in range(15, WIDTH, 90):
        pygame.draw.rect(surface, ROAD_LINE, (x, 330, 48, 7), border_radius=3)

    pygame.draw.line(surface, YELLOW, (LEFT_BOUNDARY, ROAD_TOP), (LEFT_BOUNDARY, ROAD_BOTTOM), 4)
    pygame.draw.line(surface, YELLOW, (RIGHT_BOUNDARY, ROAD_TOP), (RIGHT_BOUNDARY, ROAD_BOTTOM), 4)

    surface.blit(SMALL_FONT.render("LEFT", True, BLACK), (LEFT_BOUNDARY - 18, ROAD_TOP - 28))
    surface.blit(SMALL_FONT.render("RIGHT", True, BLACK), (RIGHT_BOUNDARY - 25, ROAD_TOP - 28))

    draw_traffic_light(surface, 850, 150, signal)
    car_group.draw(surface)

    pygame.draw.rect(surface, WHITE, (20, 18, 390, 115), border_radius=12)

    surface.blit(BIG_FONT.render("SMART TRAFFIC SIGNAL", True, BLACK), (38, 28))
    surface.blit(FONT.render(f"Signal: {signal.upper()}", True, BLACK), (38, 70))
    surface.blit(SMALL_FONT.render(f"Boundary events: {boundary_count}", True, BLACK), (38, 101))

    hint = "SPACE: pause/resume    R: reset    ESC: quit"
    surface.blit(SMALL_FONT.render(hint, True, BLACK), (20, HEIGHT - 32))

    if paused:
        overlay = BIG_FONT.render("PAUSED", True, WHITE)
        pygame.draw.rect(surface, (0, 0, 0, 150), (0, 0, WIDTH, HEIGHT))
        surface.blit(overlay, overlay.get_rect(center=(WIDTH // 2, HEIGHT // 2)))


car = Car(LEFT_BOUNDARY + 8, CAR_Y, BLUE_CAR)

car_group = pygame.sprite.Group()
car_group.add(car)

signal_states = ["green", "yellow", "red"]
car_colours = [BLUE_CAR, ORANGE_CAR, PURPLE_CAR]

signal_index = 0
signal = signal_states[signal_index]
boundary_count = 0
paused = False
running = True

while running:

    CLOCK.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_r:

                car.rect.midleft = (LEFT_BOUNDARY + 8, CAR_Y)
                car.direction = 1
                car._boundary_event_sent = False
                car.change_colour(BLUE_CAR)

                signal_index = 0
                signal = signal_states[signal_index]
                boundary_count = 0

        elif event.type == BOUNDARY_EVENT:

            boundary_count += 1

            signal_index = (signal_index + 1) % len(signal_states)

            signal = signal_states[signal_index]

            car.change_colour(car_colours[signal_index])

            car.direction *= -1
            car._boundary_event_sent = False

    if not paused:
        car_group.update()

    draw_scene(SCREEN, car, signal, boundary_count, paused)

    pygame.display.flip()

pygame.quit()
sys.exit()
