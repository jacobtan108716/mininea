#generates the maze. is run in game.py

import pygame
import settings

pygame.init()

#the board starts at 300,50 due to the strip on the left and the gap at the top
#the board's bottom is 900,650 due to the strip on the right and the gap at the bottom

# class Border: #this is for the big square around the entire maze stopping the player moving out
    

class Wall:
    def __init__(self, norient, ncolumn, nrow):

        self.__my_column = ncolumn
        self.__my_row = nrow
        self.__my_orient = norient

        #i dont need to work out thickness or length here because i already have those externally. 
        #all i need to call it with is direction S or E and the coordinates of the top left corner.
        wall_x = (ncolumn * 60)+300
        wall_y = (nrow* 60)+50

        if norient == "L": # X Y 60 4 means wall is LANDSCAPE
            self.__wall_rect = pygame.FRect(wall_x, wall_y, settings.maze_tile_size, settings.wall_thickness)

        if norient == "P": # X Y 4 60
            self.__wall_rect = pygame.FRect(wall_x, wall_y, settings.wall_thickness, settings.maze_tile_size)


    def draw_wall(self, input_game_window):
        pygame.draw.rect(input_game_window, settings.wall_colour ,self.__wall_rect)


class Maze:
    def __init__(self):
        self.__maze = "Maze."


    def create_horizontal_row(self):
        horizontal_walls = []
        for row_i in range (0, settings.maze_grid_rows): #I HAVE NOT MENTIONED THE X OR Y COORDS OF EACH WALL HERE 
            horizontal_row_walls = []
            for column_i in range (0, settings.maze_grid_columns):#THAT IS BECAUSE THEY ARE WORKED OUT BY THE WALLS THEMSELVES FROM EACH C+R INDEX
                horizontal_row_walls.append(Wall("L", column_i, row_i))
            horizontal_walls.append(horizontal_row_walls)
        return horizontal_walls

    def create_vertical_row(self):
        vertical_walls = []
        for row_i in range (0, settings.maze_grid_rows): #I HAVE NOT MENTIONED THE X OR Y COORDS OF EACH WALL HERE 
            vertical_row_walls = []
            for column_i in range (0, settings.maze_grid_columns):#THAT IS BECAUSE THEY ARE WORKED OUT BY THE WALLS THEMSELVES FROM EACH C+R INDEX
                vertical_row_walls.append(Wall("P", column_i, row_i))
            vertical_walls.append(vertical_row_walls)
        return vertical_walls

    def draw_maze(self, input_game_window):
        vertical_walls = self.create_vertical_row()
        horizontal_walls = self.create_horizontal_row()

        for row in horizontal_walls:
            for wall in row:
                wall.draw_wall(input_game_window)

        for row in vertical_walls:
            for wall in row:
                wall.draw_wall(input_game_window)