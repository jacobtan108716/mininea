import settings
import math

def func_raycast(player_x, player_y, angle, rect_x, rect_y, rect_width, rect_height):
    left = rect_x
    right = rect_x + rect_width
    top = rect_y
    bottom = rect_y + rect_height

    x_comp = math.cos(angle)
    y_comp = math.sin(angle)

    if x_comp != 0:
        if x_comp>0:
            distance = (left-player_x)/x_comp
        else:
            distance = (right-player_x)/x_comp

        hit_y = y_comp*distance + player_y

        if distance>=0 and top <= hit_y <= bottom:
            return distance

    if y_comp!=0:
        if y_comp>0:
            distance = (top-player_y)/y_comp
        else:
            distance = (bottom-player_y)/y_comp

        hit_x = x_comp * distance + player_x

        if distance>= 0 and left <= hit_x <= right:
            return distance

def func_collision(rect_A_x, rect_A_y, A_width, A_height, rect_B_x, rect_B_y, B_width, B_height):

    left_A = rect_A_x
    right_A =  rect_A_x + A_width
    up_A = rect_A_y
    down_A = rect_A_y + A_height

    left_B = rect_B_x
    right_B = rect_B_x + B_width
    up_B = rect_B_y
    down_B = rect_B_y + B_height

    return right_A > left_B and left_A < right_B and up_A < down_B and up_B < down_A