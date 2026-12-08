import pygame
import settings
import random

class Enemy:
    def __init__(self, start_coord):
        self.enemy_x = start_coord[0] #x of the enemy's top left corner. IT IS RAW
        self.enemy_y = start_coord[1] #y of the enemy's top left corner. IT IS RAW

        self.side_length = settings.enemy_side_size
        self.roam_speed = settings.enemy_roam_speed
        self.chase_speed = settings.enemy_chase_speed
        self.current_direction = None
        self.target_location = None

        self.body_colour = settings.enemy_body_colour


        self.current_behaviour = "roam"
        
    def find_enemy_center(self): #finds the center in case
        return (self.enemy_x + (self.side_length/2) , self.enemy_y + (self.side_length/2))

    def draw_body(self, input_game_window): #draws from the enemy's top left corner
        enemy_body_rect = pygame.FRect(self.enemy_x, self.enemy_y, self.side_length, self.side_length)
        pygame.draw.rect(input_game_window, self.body_colour, enemy_body_rect)


    def draw_eyes(self, input_game_window):

        enemy_left_eye_rect = pygame.FRect(self.enemy_x + settings.left_eye_x , self.enemy_y + settings.left_eye_y, settings.eye_side_size, settings.eye_side_size)
        enemy_right_eye_rect = pygame.FRect(self.enemy_x + settings.right_eye_x, self.enemy_y + settings.right_eye_y , settings.eye_side_size, settings.eye_side_size)

        pygame.draw.rect(input_game_window, settings.enemy_eye_colour, enemy_left_eye_rect)
        pygame.draw.rect(input_game_window, settings.enemy_eye_colour, enemy_right_eye_rect)

    def find_enemy_grid_coordinates(self): #i have to call finding the center here because the tile the enemy is in is whatever tile the center is in
        enemy_center_coords = self.find_enemy_center()
        enemy_x = enemy_center_coords[0]
        enemy_y = enemy_center_coords[1]
        return (int(enemy_x-300) // 60, int(enemy_y-50) // 60) #division comes out as floats e.g 9.0 which was crashing when i tried to index it


    def find_viable_directions(self, tile, input_all_walls): #find what directions are available to move in
        tile_c = tile[0]
        tile_r = tile[1]

        enemy_viable_directions  = []

        if tile[0] != 0 and input_all_walls[0][tile_r][tile_c] is None:
            enemy_viable_directions.append((-1,0)) #-1,0 is a vector and not a coordinate. this just demonstrates an available direction for the enemy to go to in the grid

        if tile[0] != 9 and input_all_walls[0][tile_r][tile_c + 1] is None: #a tile exists to the right and has no wall
            enemy_viable_directions.append((1,0)) 

        if tile[1] != 0 and input_all_walls[1][tile_r][tile_c] is None: #each tile owns its left and top walls
            enemy_viable_directions.append((0,-1)) #y is inverted

        if tile[1] != 9 and input_all_walls[1][tile_r + 1][tile_c] is None:
            enemy_viable_directions.append((0,1)) #DOWN. +1 is down

        return enemy_viable_directions
    

    def choose_direction(self, input_all_walls): #choose which direction i will move in after finding what directions are available to move in
        viable_directions = self.find_viable_directions(self.find_enemy_grid_coordinates(), input_all_walls)

        if len(viable_directions) == 1: #IF IT CAN ONLY GO IN ONE DIRECTION IT GOES IN THAT DIRECTION
            self.current_direction = viable_directions[0]

        else: #if not, it goes in any direction apart from the direction it just came from
            if self.current_direction is not None:
                inverse_direction = (self.current_direction[0]*-1, self.current_direction[1]*-1)
                if inverse_direction in viable_directions:
                    viable_directions.remove(inverse_direction) #prevent the enemy from going back the way it came
            self.current_direction = viable_directions[random.randint(0,len(viable_directions)-1)]

        return self.current_direction

    def set_movement(self, current_direction): #sets the enemy's target location based on the direction it has been given to move in
        #usually this is the next tile in that direction
        #vector addition
        grid_coord = self.find_enemy_grid_coordinates()
        grid_x = grid_coord[0]
        grid_y = grid_coord[1]

        direction_x = current_direction[0]
        direction_y = current_direction[1]

        next_tile = (grid_x + direction_x, grid_y + direction_y)
        offset = (settings.maze_tile_size-settings.enemy_side_size)/2
        self.target_location = (next_tile[0] * 60 + 300 + offset, next_tile[1] * 60 + 50 + offset)


    def move_enemy_roam(self, input_all_walls):
        if self.target_location == None: #at the start, or when it arrives at its target
            current_direction = self.choose_direction(input_all_walls)
            self.set_movement(current_direction)

        self.move_enemy(self.roam_speed)


    def move_enemy(self, speed):
        #moves the enemy at a specified speed - it is a parameter as this is used in both roam and chase
        #it sets the target location to None and snaps the enemy to the location if it gets too near (it has arrived at its location)
        self.enemy_x += speed * self.current_direction[0]
        self.enemy_y += speed * self.current_direction[1]

        if abs(self.target_location[0] - self.enemy_x) <= speed and abs(self.target_location[1] - self.enemy_y) <= speed:  #if within (speed) pixels of the target, just snap to it
            self.enemy_x = self.target_location[0] #snap here to avoid going off course
            self.enemy_y = self.target_location[1]
            self.target_location = None 

    #i had an issue where the enemy was pathfinding off the board after losing the player because the target direction was set to none before it finished moving.
    #  However, I resolved that by remembering it  set to None here, so then it will always finish its move before going back to roam.



    def move_enemy_chase_centre_tile(self):
        #if there is no target or direction (the chase has just begun), then it finds a location and then a direction
        #in this case it finds the location of the centre of the tile the enemy is on and then the direction it is in
        if self.target_location == None:
            tile_centre = self.find_enemy_grid_coordinates()
            offset = (settings.maze_tile_size-settings.enemy_side_size)/2
            self.target_location = (tile_centre[0] * 60 + 300 + offset, tile_centre[1] * 60 + 50 + offset)

        self.find_direction_towards_target()

        self.move_enemy(self.chase_speed)


    def move_enemy_chase_player_tile(self, player_tile):
        #if the enemy is chasing the player it continues to find the location of the player's tile. 
        #THIS METHOD IS DIFFERENT TO THE CENTRE TILE METHOD BECAUSE IT NEEDS THE PLAYER'S TILE FROM THE PLAYER SO IT HAD TO BE A PARAMETER
        #THE CENTRE TILE METHOD CAN WORK IT OUT FROM THE ENEMY'S POSITION, WHICH IS SOMETHING IT KNOWS
        if self.target_location == None:
            offset = (settings.maze_tile_size-settings.enemy_side_size)/2
            self.target_location = (player_tile[0] * 60 + 300 + offset, player_tile[1] * 60 + 50 + offset)

        self.find_direction_towards_target()

        self.move_enemy(self.chase_speed)



    def find_direction_towards_target(self):
        #finding the direction towards a target square relative to itself
        new_direction_x_vect = 0
        new_direction_y_vect = 0

        if self.enemy_x > self.target_location[0]:
            new_direction_x_vect = -1
        if self.enemy_x < self.target_location[0]:
            new_direction_x_vect = 1
        if self.enemy_y > self.target_location[1]:
            new_direction_y_vect = -1
        if self.enemy_y < self.target_location[1]:
            new_direction_y_vect = 1

        self.current_direction = (new_direction_x_vect, new_direction_y_vect)



    def enemy_sight(self, input_all_walls):
        enemy_seen_tiles = [] #which tiles the enemy can see
        enemy_own_tile = self.find_enemy_grid_coordinates() #the enemy's own tile
        looked_at_tile = enemy_own_tile #the tile the enemy is currently checking it can see

        for direction in self.find_viable_directions(self.find_enemy_grid_coordinates(), input_all_walls): #for each direction the enemy can move in
            #if the enemy cannot move in a direction then it wont be in this list, there must be a wall and it wont check that way
            while direction in self.find_viable_directions(looked_at_tile, input_all_walls): #if there is no wall there (you can travel there)
                looked_at_tile = (looked_at_tile[0] + direction[0] , looked_at_tile[1] + direction[1]) #the tile the enemy looked at is changed based on the vector of "direction" in self.find_viable_directions...
                enemy_seen_tiles.append(looked_at_tile)
            looked_at_tile = enemy_own_tile #reset it for each direction to make sure it doesn't look at a previous tile

        enemy_seen_tiles.append(enemy_own_tile)
        return enemy_seen_tiles
    
    #then draw them in game.py
    #and switch state to chasing if the player's tile is in this list 
