"""
My idea is essentially for each of the rays to detecect when it hits a wall (via collission detect).
What we then do is take the coordinate of the intersection point and store it in an array
Then, we do this for all the rays, and then (assuming coordinate of player is at first place):
We use pygame's draw polygon to draw a polygon, and then when filling the screen if it's the magenta colour (aka our polygon)
then it skips the filling in, and hence there's a "flashlight" illusion
"""

import pygame
import math
import settings
from collisiondetect import func_raycast

class Flashlight():
    def __init__(self):
        self.mouse_has_moved = False
        self.angle = math.radians(90)
        self.half_width = math.radians(settings.flashl_angle/2)
        self.gap = (self.half_width * 2)/(settings.flashl_ray_num-1)
        self.cutout_colour = settings.flashl_cutout_area_colour

        self.darkness_surface = pygame.surface.Surface((settings.maze_grid_rows * settings.maze_tile_size,settings.maze_grid_columns*settings.maze_tile_size))
        self.darkness_surface.set_colorkey(self.cutout_colour)

    def mouse_moved(self):
        self.mouse_has_moved = True


    def aim_mouse(self, player_x, player_y, mouse_x, mouse_y):
        player_coords = (player_x,player_y)
        mouse_coords = (mouse_x, mouse_y)
        if player_coords != mouse_coords and self.mouse_has_moved:
            self.angle = math.atan2((mouse_y-player_y), (mouse_x-player_x))

    def cast_rays(self, player_x, player_y, list_of_walls):
        points_list = [(player_x, player_y)]
        first_angle = self.angle - self.half_width

        for i in range(settings.flashl_ray_num):
            current_angle = first_angle + i * self.gap
            distances = [settings.flashl_range]
            for wall_x, wall_y, width, height in list_of_walls:
                current_distance = func_raycast(player_x, player_y, current_angle, wall_x, wall_y, width, height)
                if current_distance != None:
                    distances.append(current_distance)

            distance_to_wall = min(distances)

            if distance_to_wall < settings.flashl_range:
                distance_to_wall += settings.wall_thickness
            
            point_x = player_x + math.cos(current_angle) * distance_to_wall
            point_y = player_y + math.sin(current_angle) * distance_to_wall

            points_list.append((point_x, point_y))

        return points_list

    def draw_darkness(self, screen, player_x, player_y, list_of_walls):
        points_list = self.cast_rays(player_x, player_y, list_of_walls)

        self.darkness_surface.fill(settings.flashl_non_area_colour)
        # In our game, the surface is shifted by (300,50) hence we have to shift all points to account for that so:
        shifted_points = []

        for x, y in points_list:
            x_new = x-settings.maze_left_edge_x
            y_new = y-settings.maze_top_edge_y

            shifted_coordinate = (x_new, y_new)
            shifted_points.append(shifted_coordinate)

        pygame.draw.polygon(self.darkness_surface, settings.flashl_cutout_area_colour, shifted_points)
        screen.blit(self.darkness_surface, (settings.maze_left_edge_x, settings.maze_top_edge_y))