import pygame
import random

# Initialisation
pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Jeu de Course")

clock = pygame.time.Clock()

# Couleurs
GRAY = (50, 50, 50)
WHITE = (255, 255, 255)
RED = (200, 0, 0)

# Voiture
car_width = 40
car_height = 60
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 20
car_speed = 5

# Route
road_width = 200
road_x = WIDTH // 2 - road_width // 2
line_y = 0
line_speed = 5

running = True

while running:
    clock.tick(60)
    screen.fill(GRAY)

    # Événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Touches
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > road_x:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < road_x + road_width - car_width:
        car_x += car_speed

    # Route
    pygame.draw.rect(screen, (30, 30, 30), (road_x, 0, road_width, HEIGHT))

    # Ligne centrale
    line_y += line_speed
    if line_y > HEIGHT:
        line_y = 0
    pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 5, line_y, 10, 40))

    # Voiture
    pygame.draw.rect(screen, RED, (car_x, car_y, car_width, car_height))

    pygame.display.flip()

pygame.quit()
