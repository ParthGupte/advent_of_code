from dotenv import load_dotenv
import aocd
import numpy as np

load_dotenv()

data = aocd.get_data(day=3,year=2026)

def str_to_arr(data: str):
    rows_str = data.split('\n')
    data_lst_2d = [list(row) for row in rows_str]
    data_arr = (np.array(data_lst_2d) == "#").astype(int)
    return data_arr

def is_square(top_left_coords, size, data_arr):
    '''
    Assumes that top left has a tree and checks if the other 3 corners have trees
    '''
    top_right_coords = top_left_coords[0], top_left_coords[1]+size
    if data_arr[top_right_coords[0],top_right_coords[1]] == 1:
        bottom_left_coords =  top_left_coords[0]+size, top_left_coords[1]     
        if data_arr[bottom_left_coords[0],bottom_left_coords[1]] == 1:
            bottom_right_coords = bottom_left_coords[0], top_right_coords[1]  
            if data_arr[bottom_right_coords[0],bottom_right_coords[1]] == 1:
                return True
    return False

def is_square_vector(top_left_coords, side_vector, data_arr):
    '''
    Assumes that top left has a tree and checks if the other 3 corners have trees
    '''
    max_x, max_y = data_arr.shape
    top_right_coords = top_left_coords[0] + side_vector[0], top_left_coords[1] + side_vector[1]
    if data_arr[top_right_coords[0],top_right_coords[1]] == 1:
        bottom_left_coords =  top_left_coords[0] + side_vector[1], top_left_coords[1] - side_vector[0]  
        if bottom_left_coords[0] >= max_x or bottom_left_coords[1] < 0:
            return False  
        if data_arr[bottom_left_coords[0],bottom_left_coords[1]] == 1:
            bottom_right_coords = top_left_coords[0] + side_vector[0] + side_vector[1], top_left_coords[1] + side_vector[1] - side_vector[0]  
            if bottom_right_coords[0] >= max_x or bottom_right_coords[1] < 0 or bottom_right_coords[1] >= max_y:
                return False 
            if data_arr[bottom_right_coords[0],bottom_right_coords[1]] == 1:
                return True
    return False


def count_squares_at(top_left_coords, data_arr):
    n_squares = 0
    max_x, max_y = data_arr.shape
    if data_arr[top_left_coords[0],top_left_coords[1]] == 1:
        max_size = min(max_x-top_left_coords[0]-1,max_y-top_left_coords[1]-1)
        for size in range(1,max_size+1):
            if is_square(top_left_coords,size,data_arr):
                n_squares += 1
    return n_squares

def count_vec_squares_at(top_left_coords, data_arr):
    n_squares = 0
    max_x, max_y = data_arr.shape
    x_side_max, y_side_max = max_x-top_left_coords[0], max_y-top_left_coords[1]
    if data_arr[top_left_coords[0],top_left_coords[1]] == 1:
        for y_side in range(1,y_side_max):
            for x_side in range(x_side_max):
                side_vector = (x_side,y_side)
                if is_square_vector(top_left_coords,side_vector,data_arr):
                    n_squares += 1
    return n_squares

def count_all_squares(data_arr):
    total_squares = 0
    max_x, max_y = data_arr.shape
    for x in range(max_x):
        for y in range(max_y):
            total_squares += count_squares_at((x,y),data_arr)
    return total_squares

def count_all_vec_squares(data_arr):
    total_squares = 0
    max_x, max_y = data_arr.shape
    for x in range(max_x):
        for y in range(max_y):
            total_squares += count_vec_squares_at((x,y),data_arr)
    return total_squares

# data = '###\n###\n###'
# data = '#####\n#####\n#####\n#####\n#####'
# data = '#.#.#\n.....\n#.#.#\n.....\n#.#.#'
# data = "#######\n#######\n#######\n#######\n#######\n#######\n#######"
# data = "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#"
data_arr = str_to_arr(data)
# print(is_square_vector((0,0),(0,3),data_arr))
print(count_all_vec_squares(data_arr))