import pygame
import settings
import collisiondetect

class Player:
    def __init__(self, start_coord):    #important: X AND Y ARE THE TOP LEFT CORNER OF THE PLAYER'S SQUARE
        self.player_x = start_coord[0]
        self.player_y = start_coord[1]
        self.size_length = settings.player_side_size
        self.speed = settings.player_speed

    def draw_player(self, input_game_window):
        player_rect = pygame.FRect(self.player_x, self.player_y, self.size_length, self.size_length)
        pygame.draw.rect(input_game_window, settings.player_colour, player_rect)

    def find_player_center(self):
        return (self.player_x + (self.size_length/2) , self.player_y + (self.size_length/2))

    def move_player(self, input_maze): 
        #THERE IS A MAZE INPUT HERE. IT IS NOT USED AT THE MOMENT. IT WILL BE USED FOR COLLISION DETECTION

        keys_held = pygame.key.get_pressed() #this gets the state of all keys. then specific keys are checked to see if they were pressed

        dx = 0
        dy = 0

        if keys_held[pygame.K_a]:
            dx -= self.speed

        if keys_held[pygame.K_d]:
            dx += self.speed

        if keys_held[pygame.K_w]:
            dy -= self.speed

        if keys_held[pygame.K_s]:
            dy += self.speed

        wall_list = input_maze.standing_walls
        rectangle_list = []

        for wall in wall_list:
            rectangle_list.append(wall.wall_rect)

        # manually appending the 4 red walls because we are lazy and didn't take them into account 😂

        rectangle_list.append((296, 46, 4, 608))
        rectangle_list.append((900, 46, 4, 608))
        rectangle_list.append((296, 46, 608, 4))
        rectangle_list.append((296, 650, 608, 4))

        # genuinely the exact thing mr barrow warned us about 💀
        # Jokes aside: These four rectangles are just adding the four border walls that serve as bounds for the game into the collision check for the player to not be able to get out of bounds

        self.player_x += dx 

        for wall_x, wall_y, wall_width, wall_height in rectangle_list:
             if collisiondetect.func_collision(self.player_x, self.player_y, settings.player_side_size, settings.player_side_size, wall_x, wall_y, wall_width, wall_height):
                 if dx>0:
                     self.player_x = wall_x - settings.player_side_size
                 elif dx<0:
                    self.player_x = wall_x + wall_width 

        self.player_y += dy

        for wall_x, wall_y, wall_width, wall_height in rectangle_list:
             if collisiondetect.func_collision(self.player_x, self.player_y, settings.player_side_size, settings.player_side_size, wall_x, wall_y, wall_width, wall_height):
                 if dy>0:
                     self.player_y = wall_y - settings.player_side_size
                 elif dy<0:
                    self.player_y = wall_y + wall_height

    def find_player_grid_coordinates(self): #i have to call finding the center here because the tile the enemy is in is whatever tile the center is in
            player_center_coords = self.find_player_center()
            player_x = player_center_coords[0]
            player_y = player_center_coords[1]
            return (int(player_x-300) // 60, int(player_y-50) // 60) #division comes out as floats e.g 9.0 which was crashing when i tried to index it
