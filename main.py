# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *

def main():
    pygame.init()
    i = 1
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while i > 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(000000)
    display.flip()
    #print("Starting Asteroids!")
    #print("Screen width: "+str(SCREEN_WIDTH))
    #print("Screen height: "+str(SCREEN_HEIGHT))

if __name__ == "__main__":
    main()