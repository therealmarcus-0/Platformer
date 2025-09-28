# this is a platformer   shooter game, my second game in python using pygame

# libraries
import pygame
from settings import *
from level import Level

# pygame setup
pygame.init()
SCREENWIDTH = 1200
SCREENHEIGHT = 700
screen = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))

#level
level = Level(levelMap, screen)

#clock
clock = pygame.time.Clock()
# set display name
pygame.display.set_caption('Platform Shooter')

# game loop (while loop)
running = True
while running:
    # check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    # run level
    level.run()

    # additional pygame things
    pygame.display.update()
    clock.tick(60)
# exit
pygame.quit()

