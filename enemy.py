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
        
    def find_enemy_center(self): #finds the center in case
        return (self.enemy_x + (self.side_length/2) , self.enemy_y + (self.side_length/2))

    def draw_body(self, input_game_window): #draws from the enemy's top left corner
        enemy_body_rect = pygame.FRect(self.enemy_x, self.enemy_y, self.side_length, self.side_length)
        pygame.draw.rect(input_game_window, settings.enemy_body_colour, enemy_body_rect)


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


    def find_viable_directions(self, input_all_walls): #find what directions are available to move in
        enemy_grid_coords = self.find_enemy_grid_coordinates()
        enemy_grid_c = enemy_grid_coords[0]
        enemy_grid_r = enemy_grid_coords[1]

        enemy_viable_directions  = []

        if enemy_grid_coords[0] != 0 and input_all_walls[0][enemy_grid_r][enemy_grid_c] is None:
            enemy_viable_directions.append((-1,0)) #-1,0 is a vector and not a coordinate. this just demonstrates an available direction for the enemy to go to in the grid

        if enemy_grid_coords[0] != 9 and input_all_walls[0][enemy_grid_r][enemy_grid_c + 1] is None: #a tile exists to the right and has no wall
            enemy_viable_directions.append((1,0)) 

        if enemy_grid_coords[1] != 0 and input_all_walls[1][enemy_grid_r][enemy_grid_c] is None: #each tile owns its left and top walls
            enemy_viable_directions.append((0,-1)) #y is inverted

        if enemy_grid_coords[1] != 9 and input_all_walls[1][enemy_grid_r + 1][enemy_grid_c] is None:
            enemy_viable_directions.append((0,1)) #DOWN. +1 is down

        return enemy_viable_directions

    def choose_direction(self, input_all_walls): #choose which direction i will move in after finding what directions are available to move in
        viable_directions = self.find_viable_directions(input_all_walls)
        if self.current_direction not in viable_directions:
            self.current_direction = viable_directions[random.randint(0,len(viable_directions)-1)]

        return self.current_direction

    def set_movement(self, current_direction):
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

        else:
            self.enemy_x += self.roam_speed * self.current_direction[0]
            self.enemy_y += self.roam_speed * self.current_direction[1]

            if self.enemy_x == self.target_location[0] and self.enemy_y == self.target_location[1]:
                self.enemy_x = self.target_location[0] #snap here to avoid going off course
                self.enemy_y = self.target_location[1]
                self.target_location = None
