#generates the window for the game, the screen the window is currently on (in game, menu etc)


import pygame
import settings
import mazegenerator
import player
import enemy
import math
import flashlight
import collisiondetect #collisiondetect.py contains the raycaster
import coin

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
        self.scoretxt_contents = None

        self.darkness_on_or_off = True
        self.darkness_text = "Darkness Enabled"

        self.title_text = "Mazecrawler"
        self.name_prompt_text = "press ENTER to start"

        self.coins_picked = 0
        self.comma_count = 0

        self.time_since_start_ticks = 0
        self.font_default = pygame.font.SysFont(None, 96) #this size is not permanent. it is just a starting value. draw_text sets the size to whatever it is called with

        try:    
            with open("scores.txt", "rt") as filehandletest:
                self.scoretxt_contents = filehandletest.read().strip()
                self.scoretxt_contents = self.scoretxt_contents.split("\n")
        except:
            self.scoretxt_contents  = [""]

        self.high_score_text = self.find_display_score()

    def find_display_score(self):
        if self.scoretxt_contents == [""]:
            return "No high scores (yet)."             

        if self.scoretxt_contents != [""]:
            highest_score = math.inf
            highest_name = ""
            for scorelog in self.scoretxt_contents:
                score = int((scorelog.split("+")[1]))
                
                if score < highest_score:
                    highest_score = score
                    highest_name = scorelog.split("+")[0]
                              
            return (highest_name + " has the best score at " + str(highest_score) + " seconds.")
        


    def draw_text(self, text_y, text_size, text_input, text_colour, text_font, text_x=settings.window_w/2):
        text_font.point_size = text_size #adjusts the text to the size i want it
        text_render = text_font.render(text_input, True, text_colour) #render the input stuff into actual text
        text_render_rect = text_render.get_frect(center=(text_x, text_y)) #create a rect for the text
        self.__game_window.blit(text_render, text_render_rect) #blit the text to a rect

    def draw_timer(self, timer_size, timer_input, timer_colour, timer_font):
        timer_font.point_size = timer_size
        timer_render = timer_font.render(timer_input, True, timer_colour)
        timer_render_rect = timer_render.get_frect(topleft=(100,200))
        self.__game_window.blit(timer_render, timer_render_rect)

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
            if len(self.player_name) < 20 and event.unicode.isalnum():
                self.player_name = self.player_name + event.unicode #actually adds the inputted character to the player name

    def create_new_coin(self):
        return coin.Coin()

    #this function is called when a new game is created. it is only called once per game, at the end of the if statement for title screen when a name is present
    #it calls the maze generator to create the maze.
    def new_game(self):

        self.time_since_start_ticks = pygame.time.get_ticks()
        self.flashlight = flashlight.Flashlight()

        self.game_maze = mazegenerator.Maze()
        self.game_maze_border = mazegenerator.Border() #the border is not part of the maze because it cant be destroyed like the walls can

        self.game_maze.pathfinder_generator(settings.maze_pathfind_start_location)

        self.game_maze.remove_wall_batch()


        self.game_player = player.Player((settings.player_start_pos_x, settings.player_start_pos_y))

        self.game_enemy = enemy.Enemy((settings.enemy_start_pos_x, settings.enemy_start_pos_y))
        if self.name_prompt_text != "press ENTER to start":
            self.game_enemy.body_colour = (30,30,30)

        self.coins_picked = 0
        self.list_coins = [coin.Coin()]




    def run(self):

        running = True
        while running:

            #general key check
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif self.current_screen == "play_game" and event.type == pygame.MOUSEMOTION:
                    self.flashlight.mouse_moved()

                #checks if we are on the name entry screen. if we are, it checks keys pressed for entering the name.
                elif self.current_screen == "name_entry":
                    if event.type == pygame.KEYDOWN:
                        self.record_key_pressed(event)

                elif self.current_screen == "loss":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            self.current_screen = "title_screen"

                elif self.current_screen == "win":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            self.current_screen = "title_screen"

                elif self.current_screen == "title_screen":
                    if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_RETURN:
                            #this is where the player might move screens
                                if self.player_name == "":
                                    self.current_screen = "name_entry"
                                else:
                                    self.current_screen = "play_game"
                                    self.new_game() #only called once when a new game is created.

                            elif event.key == pygame.K_COMMA:
                                self.comma_count += 1
                                if self.comma_count % 2 == 0:
                                    self.darkness_on_or_off = False
                                    self.darkness_text = "Darkness Disabled."
                                elif self.comma_count % 2 == 1:
                                    self.darkness_on_or_off = True
                                    self.darkness_text = "Darkness Enabled"

                            elif event.key == pygame.K_SEMICOLON:
                                self.title_text = "EASTER EGG"
                                self.name_prompt_text = "The Enemy will no longer have eyes or vision squares! \nGood luck!"

                            elif event.key == pygame.K_BACKQUOTE:
                                with open("scores.txt", "w") as file_wipe:
                                    pass
                                
                                self.high_score_text = "No high scores (yet.) [HIGH SCORE FILE WIPED]" #update what score is displayed
                                    
                

            if self.current_screen == "play_game": #this runs constantly when a game is being played. it draws the maze.
                coin = self.list_coins[0]
                
                if collisiondetect.func_collision(self.game_enemy.enemy_x, self.game_enemy.enemy_y, self.game_enemy.side_length + 10, self.game_enemy.side_length + 10, self.game_player.player_x, self.game_player.player_y, self.game_player.size_length, self.game_player.size_length) == True:
                    self.current_screen = "loss"

                if collisiondetect.func_collision(coin.coin_raw_x, coin.coin_raw_y, coin.coin_side_size + 5, coin.coin_side_size +5, self.game_player.player_x, self.game_player.player_y, self.game_player.size_length, self.game_player.size_length) == True:
                    self.list_coins = []
                    self.list_coins.append(self.create_new_coin())
                    self.coins_picked += 1
                #only reopen all the files to find the new high score if the player won    
                if self.coins_picked == settings.coin_num_of_coins_to_win:
                    self.current_screen = "win"

                    if self.darkness_text == None: #if the player didnt turn off the darkness for debugging purposes, their score is recorded.
                        with open("scores.txt", "at") as file:
                            file.write(self.player_name + "+" + str(self.timer_time//1000) + "\n")
                        with open("scores.txt", "rt") as filehandletest:
                            self.scoretxt_contents = filehandletest.read().strip()
                            self.scoretxt_contents = self.scoretxt_contents.split("\n")
                        self.high_score_text = self.find_display_score()


                coin = None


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

                enemy_sight_list = self.game_enemy.enemy_sight(self.game_maze.all_walls)

                if self.name_prompt_text == "press ENTER to start": #draw the enemy's sight if the easter egg was not triggered
                    for tile in enemy_sight_list:
                        pygame.draw.rect(self.__game_window, (255, 180, 180), self.game_maze.debug_fill_tile(tile))

                
                for coin in self.list_coins:
                    coin.draw_coin(self.__game_window)

                #if the enemy sees the player this is either the first spot (special circumstances) or it can just see them and is already moving in pursuit
                if self.game_player.find_player_grid_coordinates() in enemy_sight_list:

                #if the enemy has reached the centre of its tile (the direction will be none as the movement function will have reached its destination)
                    if self.game_enemy.target_location == None and self.game_enemy.current_behaviour == "chase_centre_to_tile":
                        self.game_enemy.current_behaviour = "chase_player"


                    if self.game_enemy.current_behaviour == "roam":
                        self.game_enemy.current_behaviour = "chase_centre_to_tile"
                        self.game_enemy.target_location = None
                        self.game_enemy.current_direction = None

                #the enemy will roam if it does not see the player and is not already roaming
                elif self.game_enemy.current_behaviour != "roam" and self.game_enemy.target_location == None : #only go back to roaming if it has finished its move. move_enemy() method will make sure the enemy finished the move 
                    self.game_enemy.current_direction = None #purge the last direction i was going in
                    self.game_enemy.current_behaviour = "roam"


                self.game_enemy.draw_body(self.__game_window)

                if self.darkness_on_or_off == True:
                    self.flashlight.draw_darkness(self.__game_window, centre_x, centre_y, rectangle_list)

                self.game_player.draw_player(self.__game_window)

                if self.name_prompt_text == "press ENTER to start": #if the easter egg was not triggered, behave as normal
                    self.game_enemy.draw_eyes(self.__game_window)

                if self.game_enemy.current_behaviour == "roam": #if roaming, call the roam function
                    self.game_enemy.move_enemy_roam(self.game_maze.all_walls)
                if self.game_enemy.current_behaviour == "chase_centre_to_tile": #if beginning a chase, move to the centre of a tile with this method
                    self.game_enemy.move_enemy_chase_centre_tile()
                if self.game_enemy.current_behaviour == "chase_player": #if pursuing the player, move to the player's tile with this method
                    self.game_enemy.move_enemy_chase_player_tile(self.game_player.find_player_grid_coordinates())

                self.timer_time = pygame.time.get_ticks() - self.time_since_start_ticks
                self.draw_timer(30, "Time: "+str(self.timer_time//1000), (255,255,255), self.font_default)

                self.draw_text(100, 30, "Coins: " + str(self.coins_picked), (255,255,255), self.font_default, 150)

                #theres so much which can run 60 times a second and so much which needs guards on it in order to run potentially only once per second

            if self.current_screen == "win":
                self.__game_window.fill((100,100,100))
                self.draw_text(200, 100, "You Won!", (255,250,250), self.font_default)
                self.draw_text(600,30,"You should see your name and score in scores,txt", (255,200,200), self.font_default)

            if self.current_screen == "loss":
                self.__game_window.fill((0,0,0))
                self.draw_text(200, 90, "You got caught.", (255,250,250), self.font_default)
                self.draw_text(400,50,"press ENTER to return to the title screen.", (255,255,255), self.font_default)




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
                self.draw_text(settings.text_title_centre_y, settings.text_title_size, self.title_text, (255,255,255), self.font_default )
                self.draw_text(settings.text_game_start_y, settings.text_game_start_size, self.name_prompt_text, (200,200,200), self.font_default)
                self.draw_text(500, 40, self.high_score_text, (255,255,255), self.font_default)
                self.draw_text(600, 30, self.darkness_text, (255,0,0), self.font_default)


            pygame.display.flip() #draws absolutely EVERYTHING i have done in this frame. always do it last.
            #all the stuff i just changed e.g players moving, is now actually drawn in

            self.__fps_clock.tick(settings.fps) #60

        pygame.display.quit()

