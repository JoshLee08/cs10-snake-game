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
    '''picks a random empty square for the apple'''
    global apple
    free = []
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if [x, y] not in snake:
                free.append([x, y])
    apple = random.choice(free)


def update_score():
    '''adds one point'''
    global score
    score = score + 1


def has_won():
    '''the snake has won when it fills the whole board'''
    if len(snake) == WIDTH * HEIGHT:
        return True
    else:
        return False


def redraw():
    '''draws the snake, apple and score'''
    pen.clearstamps()
    pen.color('green')
    for part in snake:
        pen.goto(to_screen(part))
        pen.stamp()
    pen.color('red')
    pen.goto(to_screen(apple))
    pen.stamp()
    screen.title('Score: ' + str(score))
    screen.update()


def tick():
    '''one step of the game'''
    global snake, direction

    turn = request_direction(direction, pending_direction)
    if turn is not None:
        direction = turn

    new_head = next_head(snake[0], direction)

    if not is_insideboard(new_head, WIDTH, HEIGHT) or hits_body(snake, new_head):
        screen.title('Game over! Score: ' + str(score))
        return

    growing = (new_head == apple)
    snake = move_snake(snake, new_head, growing)

    if growing:
        update_score()
        if has_won():
            redraw()
            screen.title('You win! Score: ' + str(score))
            return
        spawn_apple()

    redraw()
    screen.ontimer(tick, DELAY)
