import turtle

'''Board game set-up'''


def next_head(current_head, direction):
    '''takes the current head coordinate and a direction, returning a fresh coordinate for the proposed head'''
    if direction == 'up':
        return [current_head[0], current_head[1] + 1]
    elif direction == 'down':
        return [current_head[0], current_head[1] - 1]
    elif direction == 'left':
        return [current_head[0] - 1, current_head[1]]
    elif direction == 'right':
        return [current_head[0] + 1, current_head[1]]

def is_insideboard(current_head, board_width, board_height):
    '''checks if the snake is inside the board'''
    if current_head[0] < 0 or current_head[0] > board_width:
        return False
    elif current_head[1] < 0 or current_head[0] > board_height:
        return False
    else:
        return True

def move_snake(snake, new_head, growing): 
    '''moves the coordinates of the snake by one'''

    new_snake = snake

    # checks if the snake has eaten an apple; if yes, keep end; if no, remove end
    if growing:
        new_snake.insert(0, new_head)
        return new_snake
    else:
        new_snake.insert(0, new_head)
        new_snake.pop()
        return new_snake

def hits_body(snake, new_head):
    '''check if the head of the snake hits any other part of the body'''
    if new_head in snake[1:]:
        return True
    else:
        return False

def request_direction(current_direction, pending_direction):
    '''check if a turn is valid for the snake to do'''
    x_sum = current_direction[0] + pending_direction[0]
    y_sum = current_direction[1] + pending_direction[1]

    if current_direction == pending_direction:
        return None
    elif x_sum == 0 and y_sum == 0:
        return None
    else:
        return pending_direction

def spawn_apple():
    pass

def update_score():
    pass

def has_won():
    pass

def redraw():
    pass

def tick():
    pass
