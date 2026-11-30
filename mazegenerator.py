#generates the maze. is run in game.py

import pygame
import settings

pygame.init()

#the board starts at 300,50 due to the strip on the left and the gap at the top
# the board's bottom is 900,650 due to the strip on the right and the gap at the bottom

class Border: #this is for the big square around the entire maze stopping the player moving out
    def __init__ (self):
        self.thickness = settings.maze_border_red_thickness
        self.colour = settings.maze_border_colour
        self.border_left_x = 296  #these numbers have been changed because the border is drawn INWARDS so the border being 4px thick means i have to allow 4 px on the outside
        self.border_left_y = 46
        self.border_w = 608
        self.border_h = 608

    def draw_border(self, input_game_window):
        pygame.draw.rect(input_game_window, self.colour, (self.border_left_x, self.border_left_y, self.border_w, self.border_h ), self.thickness)
        #there is an extra self_thickness on the end there. thats to tell it not to fill the rectangle but to only draw the shape


class Wall:
    def __init__(self, norient, ncolumn, nrow):

        self.__my_column = ncolumn
        self.__my_row = nrow
        self.__my_orient = norient #the walls are given attributes because they need them for deletion

        #i dont need to work out thickness or length here because i already have those externally. 
        #all i need to call it with is direction S or E and the coordinates of the top left corner.
        wall_x = (ncolumn * 60)+300
        wall_y = (nrow* 60)+50

        if norient == "H": # X Y 60 4 means wall is LANDSCAPE
            self.__wall_rect = pygame.FRect(wall_x, wall_y, settings.maze_tile_size, settings.wall_thickness)

        if norient == "V": # X Y 4 60
            self.__wall_rect = pygame.FRect(wall_x, wall_y, settings.wall_thickness, settings.maze_tile_size)


    def draw_wall(self, input_game_window):
        pygame.draw.rect(input_game_window, settings.wall_colour ,self.__wall_rect)



class Maze:
    def __init__(self):
        self.vertical_walls = self.create_rows("V")
        self.horizontal_walls = self.create_rows("H")
        self.allwalls = (self.vertical_walls, self.horizontal_walls)

    def create_rows(self, orient):
        walls = []
        for row_i in range (0, settings.maze_grid_rows): #I HAVE NOT MENTIONED THE X OR Y COORDS OF EACH WALL HERE 
            row_walls = []
            for column_i in range (0, settings.maze_grid_columns):#THAT IS BECAUSE THEY ARE WORKED OUT BY THE WALLS THEMSELVES FROM EACH C+R INDEX
                row_walls.append(Wall(orient, column_i, row_i))
            walls.append(row_walls)
        return walls

    def draw_maze(self, input_game_window): #this draw function loops through the list. this means it will NOT draw walls that have been removed from the list
        for list_wall in self.allwalls:
            for row in list_wall:
                for wall in row:
                    if wall is not None: #dont draw walls that dont exist
                        wall.draw_wall(input_game_window)

    