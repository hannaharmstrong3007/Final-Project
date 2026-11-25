import pygame
import math
import random

#CLASSES



#INITIALIZE GAME
def main():
    pygame.init()
    pygame.display.set_caption ("MAZE GAME")
    running = True
    #SHUTDOWN/GAME LOGIC
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        #GAME LOGIC
