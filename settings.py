#this file is for all the settings of the game
#it is a python file
#one setting per line, then =, then its value

#we always write settings before the actual code for anything else is written
#this has several benefits: we don't make numbers up on the fly and have everything preplanned
#everything else also uses import settings so everything is dependent on this file

#window

fps = 60 #fps = 60
window_w = 1200
window_h = 700


#menu

menu_text_colour = (255,255,255)
menu_background_colour = (0,0,0)

#menu-text
text_title_size = 96 # "MAZECRAWLER"
text_title_centre_y = 100

text_game_start_size = 36 # "press ENTER to start"
text_game_start_y = 180

text_name_prompt_size = 48 # "Enter your name: "
text_name_prompt_y = 250

text_name_input_size = 48 # "(name being typed)"
text_name_input_y = 330

text_name_hint_size = 28 # "press ENTER when done entering your name"
text_name_hint_y = 510

text_name_limit_size = 28 # "character limit reached."
text_name_limit_y = 420

max_name_length = 20


#maze

maze_pathfind_start_location = (0,0)

maze_left_edge_x = 300 #x coordinate of the left edge of the board
maze_top_edge_y = 50 #y coordinate of the top edge of the board

wall_thickness = 4
wall_num_of_walls_to_remove = 10
wall_chance_to_remove = 2 #THIS IS A PERCENTAGE
wall_colour = (255,255,255)

maze_floor_colour = (120,120,120) 

maze_grid_columns = 10
maze_grid_rows = 10
maze_tile_size = 60

maze_border_red_thickness = 4
maze_border_colour = (250,0,0)
maze_outside_white_line_thickness = 6

maze_out_of_bounds_zone_colour = (0,0,0)


#player
player_colour = (0,0,255) #player is completely blue (for now)
player_side_size = 20
player_speed = 3

player_start_pos_x = 320
player_start_pos_y = 70

#flashlight
flashl_non_area_colour = (0,0,0)
flashl_cutout_area_colour = (255,0,255)
flashl_range = 240 #pixels
flashl_angle = 60
flashl_ray_num = 61


#enemy
enemy_body_colour = (100,100,100)
enemy_eye_colour = (255,0,0)
enemy_side_size = 20
enemy_roam_speed = 2
enemy_chase_speed = 4
left_eye_x, left_eye_y = 4,4
right_eye_x, right_eye_y = 12,4
eye_side_size = 4

enemy_start_pos_x = 860 #board left edge + 9 columns + half of the 10th - half of the enemy's width
enemy_start_pos_y = 610 #board top edge + 9 columns down + half the 10th - half of the enemy's width

#coins
coin_side_size = 5
coin_colour = (255,255,0)
coin_num_of_coins_to_win = 3