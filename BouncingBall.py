import pygame
import math

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Basketball")

# Ball properties
x = WIDTH // 2
y = 50
radius = 30

velocity = 0
gravity = 0.6
bounce_factor = 0.8

clock = pygame.time.Clock()

# Draw basketball
def draw_basketball(surface, x, y, radius):
    # Ball
    pygame.draw.circle(surface, (255, 140, 0), (x, y), radius)

    # Outline
    pygame.draw.circle(surface, (0, 0, 0), (x, y), radius, 2)

    # Lines
    pygame.draw.line(surface, (0, 0, 0),
                     (x, y - radius),
                     (x, y + radius), 2)

    pygame.draw.line(surface, (0, 0, 0),
                     (x - radius, y),
                     (x + radius, y), 2)

    # Curved seams
    pygame.draw.arc(surface, (0, 0, 0),
                    (x - radius, y - radius,
                     2 * radius, 2 * radius),
                    math.pi / 4,
                    3 * math.pi / 4, 2)

    pygame.draw.arc(surface, (0, 0, 0),
                    (x - radius, y - radius,
                     2 * radius, 2 * radius),
                    -3 * math.pi / 4,
                    -math.pi / 4, 2)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Physics
    velocity += gravity
    y += velocity

    # Bounce
    if y + radius >= HEIGHT - 50:
        y = HEIGHT - 50 - radius
        velocity = -velocity * bounce_factor

    # Background (Sky)
    screen.fill((135, 206, 235))

    # Ground
    pygame.draw.rect(screen, (34, 139, 34),
                     (0, HEIGHT - 50, WIDTH, 50))

    # Shadow
    shadow_width = radius * 2
    pygame.draw.ellipse(screen, (80, 80, 80),
                        (x - shadow_width // 2,
                         HEIGHT - 35,
                         shadow_width,
                         12))

    # Basketball
    draw_basketball(screen, x, int(y), radius)

    pygame.display.update()

pygame.quit()
