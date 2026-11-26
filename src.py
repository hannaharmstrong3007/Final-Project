import pygame
import math
import random

#CLASSES
class player():
    """The logic for the player character. Should be able to move using the keys WASD."""
    #Use if/then statements for the player movement. e.g "if (key pressed) -> move player pos."

class barrier():
    """Logic for the maze setup itself. Bars player from moving in a certain direction."""

class goal():
    """Goal for the character. Ends the game."""
    



def main():
    #INITIALIZE GAME
    pygame.init()
    pygame.display.set_caption ("MAZE GAME")
    screen = pygame.display.set_mode(Point = (500,500))
    clock = pygame.time.Clock()
    running = True

    #SHUTDOWN/GAME LOGIC
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        #GAME LOGIC
