import pygame
import settings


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

        if keys_held[pygame.K_a]:
            self.player_x -= self.speed

        if keys_held[pygame.K_d]:
            self.player_x += self.speed

        if keys_held[pygame.K_w]:
            self.player_y -= self.speed

        if keys_held[pygame.K_s]:
            self.player_y += self.speed
