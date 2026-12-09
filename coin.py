import pygame
import settings
import random

class Coin:
    def __init__(self, restrictions_grid_coord=None):
        self.coin_grid_x = random.randint(3,9)
        self.coin_grid_y = random.randint(3,9)

        self.colour = settings.coin_colour
        self.coin_side_size = settings.coin_side_size

        offset = (settings.maze_tile_size - self.coin_side_size) /2
        self.coin_raw_x = self.coin_grid_x * 60 + 300 + offset
        self.coin_raw_y = self.coin_grid_y * 60 + 50 + offset

        self.coin_rect = pygame.FRect(self.coin_raw_x, self.coin_raw_y, self.coin_side_size, self.coin_side_size)

    def draw_coin(self, input_game_window):
        pygame.draw.rect(input_game_window, self.colour, self.coin_rect)
