from numpy.random import uniform
import pygame, os
import sys
import colorsys

from particle import ParticleSystem

# Constants
FPS = 60

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Proposal")
clock = pygame.time.Clock()
EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(EVENT, 750)

words = pygame.image.load("yes.png")

ps = ParticleSystem(5)


running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        elif event.type == EVENT:
            color = colorsys.hsv_to_rgb(ps.rng.uniform(0, 1), 1.0, 1.0)
            color = (int(255 * color[0]), int(255 * color[1]), int(255 * color[2]))
            print(color)
            ps.explode((ps.rng.uniform(0, WIDTH), ps.rng.uniform(0, HEIGHT)), 100, color) 

    # Game logic
    
    dt = clock.tick(FPS) / 1000
    ps.step(dt)
    surf = ps.render(WIDTH, HEIGHT)

    # Rendering
    screen.fill("#000000")
    screen.blit(words, (0, 0))
    screen.blit(surf, (0, 0))
    # ... draw objects
    pygame.display.flip()

pygame.quit()
sys.exit()
