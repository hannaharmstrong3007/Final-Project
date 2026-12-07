import pygame
import math
import random

#CLASSES
class player():
    """The logic for the player character. Should be able to move using the keys WASD."""
    #Use if/then statements for the player movement. e.g "if (key pressed) -> move player pos."
    starting_position = (0 , 0)
    player_height = 10
    player_width = 10
    def movement(keys, speed):
        speed = 10
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            y -= speed
        elif keys[pygame.K_s]:
            y += speed
        #CHECK COORDINATES FOR A AND D
        elif keys[pygame.K_a]:
            x -= speed
        elif keys[pygame.K_d]:
            x += speed

class maze():
    """Logic for the maze setup itself. Bars player from moving in a certain direction."""
    tile_size = 40
    tile = 1
    goal = 2
    maze_layout = [
        "1111111111111111111"
        "1001000011001111111"
        "1101010000000000011"
        "1000010111111011011"
        "1111110100000001011"
        "1000000111111011021"
        "1111111111111111111"]

    def goal():
        green = (0,255,0)
        goal = pygame.draw.rect(Surface, green, 40, 40)
        if player.collidirect(goal):
            won = True

        



    



def main():

    #INITIALIZE GAME
    pygame.init()
    pygame.display.set_caption ("MAZE GAME")
    screen = pygame.display.set_mode(Point = (500,500))
    clock = pygame.time.Clock()
    running = True
    won = False
    if won:
        pygame.QUIT
    #COLORS
    black= (0, 0, 0)
    white= (255, 255, 255)
    blue= (0, 0, 255)
    green= (0, 255, 0)
    player1 = pygame.draw.rect(screen, blue, player)
    #SHUTDOWN/GAME LOGIC
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        #GAME LOGIC
