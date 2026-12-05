#generates the maze. is run in game.py

import pygame
import settings
import random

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
            self.wall_rect = pygame.FRect(wall_x, wall_y, settings.maze_tile_size, settings.wall_thickness)

        if norient == "V": # X Y 4 60
            self.wall_rect = pygame.FRect(wall_x, wall_y, settings.wall_thickness, settings.maze_tile_size)


    def draw_wall(self, input_game_window):
        pygame.draw.rect(input_game_window, settings.wall_colour ,self.wall_rect)



class Maze:
    def __init__(self):
        self.vertical_walls = self.create_rows("V")
        self.horizontal_walls = self.create_rows("H")
        self.all_walls = (self.vertical_walls, self.horizontal_walls)
        #instantly build a 10x10 grid

        self.standing_walls = []

        self.list_path_stack = None 
        self.list_tiles_visited = None
        #these are required global variables for the maze generator later.
        #they start as None but for ease of convenience i want them created when the maze is instantiated

    def create_rows(self, orient):
        walls = []
        for row_i in range (0, settings.maze_grid_rows): #I HAVE NOT MENTIONED THE X OR Y COORDS OF EACH WALL HERE 
            row_walls = []
            for column_i in range (0, settings.maze_grid_columns):#THAT IS BECAUSE THEY ARE WORKED OUT BY THE WALLS THEMSELVES FROM EACH C+R INDEX
                if row_i == 0 and orient == "H" or (column_i == 0 and orient == "V"):
                    #all horizontal walls in row 0 are removed
                    #all vertical walls with index 0 in any row whatsoever are removed
                    row_walls.append(None)
                else:
                    row_walls.append(Wall(orient, column_i, row_i))
            walls.append(row_walls)
        return walls

    def draw_maze(self, input_game_window): #this draw function loops through the list. this means it will NOT draw walls that have been removed from the list
        for wall in self.standing_walls:
            wall.draw_wall(input_game_window)
            



    def remove_wall_batch(self):
        num_removed = 0
        while num_removed < settings.wall_num_of_walls_to_remove:
            for grid in self.all_walls:
                for column_i in range (0,10):
                    for row_i in range (0,10):
                        if grid[row_i][column_i] != None:
                            if random.randint(1,100) <= settings.wall_chance_to_remove:
                                grid[row_i][column_i] = None
                                num_removed += 1
                                if num_removed == settings.wall_num_of_walls_to_remove:
                                    self.standing_walls = [wall for grid in self.all_walls for row in grid for wall in row if wall is not None]
                                    return

    def remove_wall_2coords(self, current_coord, orient):
        #y is row, x is column
        column_i = current_coord[0]
        row_i = current_coord[1]
        
        if orient == "H":
            self.all_walls[1][row_i][column_i] = None #index 1 in self.all_walls is an array of all horizontal walls
        if orient == "V":
            self.all_walls[0][row_i][column_i] = None



    def debug_fill_tile(self, location_coord):
        column_i = location_coord[0]  #x
        row_i = location_coord[1] #y

        #this creates a random coloured square so i can test things
        return pygame.FRect((column_i*60) + 304, (row_i*60) + 54, 56, 56)
    #304 because walls are 4px thick
    #54 because walls at the top (invisible) are 4px thick
    #56,56 because each tile is 60,60 but it needs to fit inside the walls

    #at the current moment this method doesn't do much but potentially can use it to make the coins


    def pathfinder_find_adjacencies(self,input_current_location):
        current_column = input_current_location[0]
        current_row = input_current_location[1]
        adjacent_locations = []


        #check the locations. if there is an adjacent location that is not off the board, add it to the list of adjacencies
        #yes, those adjacencies might already have been visited by the pathfinder
        #however this method returns only adjacencies - whether or not they have been visited is not the goal here

        if current_column != 0: #if there is a tile to the left
            adjacent_locations.append((current_column-1, current_row))

        if current_column != settings.maze_grid_columns - 1: #if there is a tile to the right
            adjacent_locations.append((current_column+1, current_row))

        if current_row != 0: #if there is a tile above
            adjacent_locations.append((current_column, current_row-1))

        if current_row != settings.maze_grid_rows - 1: #if there is a tile below
            adjacent_locations.append((current_column, current_row+1))


        return adjacent_locations
    #THIS COULD BE MORE OPTIMISED



    def pathfinder_visit_check(self, adjacent_locations):
        return [location for location in adjacent_locations if location not in self.list_tiles_visited] #if it has NOT been visited




    #checks the direction the pathfinder moved in in order to find out whether to delete a vertical or a horizontal wall
    def pathfinder_direction_check(self, current_coord, next_coord):
        current_column = current_coord[0]
        current_row = current_coord[1]

        next_column = next_coord[0]
        next_row = next_coord[1]

        if current_row == next_row:
        #if the next coord is on the same row, destroy a vertical wall between them
            return "V"
        if current_column == next_column:
        #if the next coord is on a different row, destroy a horizontal wall between the two rows
            return "H"



    def pathfinder_generator(self, start_location):
        self.list_path_stack = [(start_location)]
        #this represents the path that the generator has taken. it can pop stuff out and it starts at the starting location
        self.list_tiles_visited = [(start_location)]
        #this represents all of the tiles the generator has visited. 
    
        while len(self.list_path_stack) != 0:
            current_location = self.list_path_stack[-1]
            current_adjacencies = self.pathfinder_find_adjacencies(current_location) #check to see which tiles are adjacent
            current_adjacencies = self.pathfinder_visit_check(current_adjacencies) #check to see if any of the possible adjacencies have already been visited

            if current_adjacencies == []:
                self.list_path_stack.pop() #pops the last location (it moves back one space)
                #when it next runs there will be a different value on the top of the stack


            else:
                next_location = current_adjacencies[random.randint(0, len(current_adjacencies)-1)] #next location is determined randomly by selecting a random adjacency
                current_direction = self.pathfinder_direction_check(current_location, next_location) #either H or V

                #as walls always belong to the tile on the right, we can find the biggest value from either tile
                #if it's the tile to the left or above, we remove the wall of our current tile
                #if it's the tile to the right or below, we remove the wall of the next tile

                bigger_x = max((current_location[0], next_location[0]))
                bigger_y = max((current_location[1], next_location[1]))

                self.remove_wall_2coords((bigger_x, bigger_y), current_direction)


                self.list_path_stack.append(next_location)
                self.list_tiles_visited.append(next_location)#i dont need to check to see if this has been visited because it is guaranteed not to be because it made it past the pathfinder visit check    


        self.standing_walls = [wall for grid in self.all_walls for row in grid for wall in row if wall is not None]
        print ("Finished successfully")






        



        
