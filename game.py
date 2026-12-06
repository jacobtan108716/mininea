#generates the window for the game, the screen the window is currently on (in game, menu etc)


import pygame
import settings
import mazegenerator
import player
import enemy
import math
import flashlight
import collisiondetect #collisiondetect.py contains the raycaster

pygame.init()

# fps_clock = pygame.time.Clock()
# game_window = pygame.display.set_mode((settings.window_w, settings.window_h))
# pygame.display.set_caption("Mazecrawler")





class Game:
    def __init__(self):
        self.__fps_clock = pygame.time.Clock() #fps is private. only Game class should touch it
        self.__game_window = pygame.display.set_mode((settings.window_w, settings.window_h)) #display window is private. only Game class should touch it
        pygame.display.set_caption("Mazecrawler")
        self.current_screen = "title_screen"
        self.player_name = ""

        self.font_default = pygame.font.SysFont(None, 96) #this size is not permanent. it is just a starting value. draw_text sets the size to whatever it is called with


    def draw_text(self, text_y, text_size, text_input, text_colour, text_font):
        text_font.point_size = text_size #adjusts the text to the size i want it
        text_render = text_font.render(text_input, True, text_colour) #render the input stuff into actual text
        text_render_rect = text_render.get_frect(center=(settings.window_w/2, text_y)) #create a rect for the text
        self.__game_window.blit(text_render, text_render_rect) #blit the text to a rect

    #this is a method of the game object. it is how the game object draws rectangles
    def draw_rectangle(self, input_x, input_y, input_w, input_h, input_colour): #rect is x y dimension dimension, colour. pygame.draw takes window, colour, rect
        input_rect = pygame.FRect(input_x, input_y, input_w, input_h)
        pygame.draw.rect(self.__game_window, input_colour, input_rect)

    #this is a method for drawing all the stuff in the game screen. e.g the maze border, side strips etc
    def draw_playing_screen(self):
        self.draw_rectangle(0,0, settings.maze_left_edge_x, settings.window_h, settings.maze_out_of_bounds_zone_colour) #left edge
        self.draw_rectangle(900,0, settings.maze_left_edge_x, settings.window_h, settings.maze_out_of_bounds_zone_colour) #right edge
        self.draw_rectangle(300, 0, 600, settings.maze_top_edge_y, settings.maze_out_of_bounds_zone_colour)
        self.draw_rectangle(300, 650, 600, settings.maze_top_edge_y, settings.maze_out_of_bounds_zone_colour)

#SIOFHJOKFUROKEUR0IE REMMEBER TO FIX THOIS RIGHT NOW 200 RECTS ARE CREATED EVERY SECOND -- message from Said: did you have a stroke here (?)!


    def record_key_pressed(self, event):
        if event.key == pygame.K_BACKSPACE:
            self.player_name = self.player_name[:-1]

        elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
            if self.player_name != "":
                self.current_screen = "play_game"
                self.new_game()

        else:
            if len(self.player_name) < 20:
                self.player_name = self.player_name + event.unicode

    #this function is called when a new game is created. it is only called once per game, at the end of the if statement for title screen when a name is present
    #it calls the maze generator to create the maze.
    def new_game(self):
        self.flashlight = flashlight.Flashlight()

        self.game_maze = mazegenerator.Maze()
        self.game_maze_border = mazegenerator.Border() #the border is not part of the maze because it cant be destroyed like the walls can

        self.game_maze.pathfinder_generator(settings.maze_pathfind_start_location)

        self.game_maze.remove_wall_batch()


        self.game_player = player.Player((settings.player_start_pos_x, settings.player_start_pos_y))

        self.game_enemy = enemy.Enemy((settings.enemy_start_pos_x, settings.enemy_start_pos_y))




    def run(self):

        running = True
        while running:

            #general key check
            for event in pygame.event.get():
                if self.current_screen == "play_game" and event.type == pygame.MOUSEMOTION:
                    self.flashlight.mouse_moved()
                if event.type == pygame.QUIT:
                    running = False

                #checks if we are on the name entry screen. if we are, it checks keys pressed for entering the name.
                if self.current_screen == "name_entry":
                    if event.type == pygame.KEYDOWN:
                        self.record_key_pressed(event)
    

            if self.current_screen == "play_game": #this runs constantly when a game is being played. it draws the maze.

                self.game_player.move_player(self.game_maze)

                mouse_x, mouse_y = pygame.mouse.get_pos()
                centre_x, centre_y = self.game_player.find_player_center()
                self.flashlight.aim_mouse(centre_x, centre_y, mouse_x, mouse_y)
                
                self.__game_window.fill((settings.maze_floor_colour))

                self.draw_playing_screen() #draws the borders of the maze e.g strips

                self.game_maze_border.draw_border(self.__game_window) #draws the border. the border is drawn before the maze to prevent the player clipping out

                self.game_maze.draw_maze(self.__game_window) #draws the maze

                wall_list = self.game_maze.standing_walls

                rectangle_list = []

                for wall in wall_list:
                    rectangle_list.append(wall.wall_rect)

                self.flashlight.draw_darkness(self.__game_window, centre_x, centre_y, rectangle_list)

                self.game_player.draw_player(self.__game_window)

                self.game_enemy.draw_body(self.__game_window)
                self.game_enemy.draw_eyes(self.__game_window)

                self.game_enemy.move_enemy_roam(self.game_maze.all_walls)


            if self.current_screen == "name_entry": 
                #when this happens it draws the prompts to enter your name. more importantly, the name entry section of the general key check happens.
                self.__game_window.fill((100,100,100))
                self.draw_text(250, 50, "Hi! My name is, what? My name is, who?", (255,255,255), self.font_default )
                self.draw_text(settings.text_name_input_y, settings.text_name_input_size, self.player_name, (200,200,200), self.font_default)
                self.draw_text(settings.text_name_hint_y, settings.text_name_hint_size, "press ENTER when done", (200,200,200), self.font_default)
                if len(self.player_name) >= 20:
                    self.draw_text(settings.text_name_limit_y, settings.text_name_limit_size, "Character Limit Reached", (255, 50, 0), self.font_default)
                    

            if self.current_screen == "title_screen": 
                self.__game_window.fill(settings.menu_background_colour) 

                #only these two messages are drawn in the title screen. nothing else happens unless the player moves screens to name entry or game if they already have a name
                self.draw_text(settings.text_title_centre_y, settings.text_title_size, "MAZECRAWLER", (255,255,255), self.font_default )
                self.draw_text(settings.text_game_start_y, settings.text_game_start_size, "press ENTER to start", (200,200,200), self.font_default)

                #this is where the player might move screens
                current_key_pressed = pygame.key.get_pressed()
                if current_key_pressed[pygame.K_RETURN]:
                    if self.player_name == "":
                        self.current_screen = "name_entry"
                    else:
                        self.current_screen = "play_game"
                        self.new_game() #only called once when a new game is created.




            pygame.display.flip() #draws absolutely EVERYTHING i have done in this frame. always do it last.
            #all the stuff i just changed e.g players moving, is now actually drawn in

            self.__fps_clock.tick(settings.fps) #60

        pygame.display.quit()

