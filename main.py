import turtle
import random
import time

'''constants'''

WIDTH = 15
HEIGHT = 15
CELL_SIZE = 20
DELAY = 150

board_width = WIDTH * CELL_SIZE
board_height = HEIGHT * CELL_SIZE

# snake is always in the middle of the board
center_x = WIDTH // 2
center_y = HEIGHT // 2

# changes initial snake length if board is too small
if WIDTH <= 10 and HEIGHT <= 10:
    snake = [[center_x, center_y]]
else:
    snake = [[center_x, center_y],[center_x - 1, center_y],[center_x - 2, center_y]]

direction = 'right'
pending_direction = None

score = 0

'''Game set-up: These calls create the window and drawing turtle.'''
screen = turtle.Screen()
screen.setup(width = board_width + 40, height = board_height + 40)
screen.tracer(0)  # Show the finished board when redraw() calls screen.update().

pen = turtle.Turtle()
pen.shape('square')
pen.penup()       # Move between squares without drawing connecting lines.
pen.hideturtle()  # Show the stamps and hide the drawing cursor.

# draw the edge of the playable board
screen.getcanvas().config(confine=False)
screen.screensize(board_width, board_height)

pen.goto(-board_width / 2, -board_height / 2)
pen.color('brown')
pen.pendown()

for side in range(2):
    pen.forward(board_width)
    pen.left(90)
    pen.forward(board_height)
    pen.left(90)

pen.penup()

'''Main functions'''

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

    if current_head[0] < 0 or current_head[0] >= board_width:
        return False
    elif current_head[1] < 0 or current_head[1] >= board_height:
        return False
    else:
        return True

def move_snake(snake, new_head, growing): 
    '''moves the coordinates of the snake by one'''

    # checks if the snake has eaten an apple; if yes, keep end; if no, remove end
    if growing:
        snake.insert(0, new_head)
        return snake
    else:
        # Adding one square at the front and removing one from the back
        # makes the snake move forward while keeping its length.
        snake.insert(0, new_head)
        snake.pop()
        return snake
    
def hits_body(snake, new_head):
    '''check if the head of the snake hits any other part of the body'''
    # skips the head itself and checks whether a body segment shares its square.
    if new_head in snake[1:]:
        return True
    else:
        return False

def request_direction(current_direction, pending_direction):
    '''check if a turn is valid for the snake to do'''

    # Each direction maps to a change in [x, y]. None means no arrow has been chosen.
    vectors = {"right": [1,0], "left": [-1,0], "up": [0,1], "down": [0,-1], None: [0,0]}

    x_sum = vectors[current_direction][0] + vectors[pending_direction][0]
    y_sum = vectors[current_direction][1] + vectors[pending_direction][1]

    # Returning None tells tick() to keep the current direction.
    if current_direction == pending_direction:
        return None
    elif x_sum == 0 and y_sum == 0:
        # Opposite directions cancel out. For example, right + left gives [0, 0].
        return None
    else:
        return pending_direction

def spawn_apple():
    '''picks a random empty square to spawn apple'''
    # Save the position and expiration time where tick() can read them on later moves.
    global apple, apple_deadline
    free = []

    # checks empty space on board where apple will spawn
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if [x, y] not in snake:
                free.append([x, y])
    apple = random.choice(free)

    # calculates deadline of apple spawn to be five seconds
    apple_deadline = time.monotonic() + 5

def shrink_snake(snake):
    '''shrinks snake up until length of 1 if fail to eat apple'''
    if len(snake) > 1:
        snake.pop()

def update_score(change):
    '''adds one point to score if snake eats apple; substact one if snake misses apple'''
    global score
    score = score + change

def has_won():
    '''the snake has won when it fills the whole board'''
    # WIDTH * HEIGHT is the total number of squares the snake can occupy.
    if len(snake) == WIDTH * HEIGHT:
        return True
    else:
        return False

def to_screen(cell):
    '''turn code into visual state for gameplay'''
    x = cell[0]
    y = cell[1]
    # finds middle coordinates for board; ex: on a 15 x 15 board, [7, 7] is the middle grid square.
    middle_x = (WIDTH - 1) / 2
    middle_y = (HEIGHT - 1) / 2

    # Subtracting the middle puts [7, 7] at Turtle's (0, 0).
    # Multiplying by CELL_SIZE turns a distance in squares into a distance in pixels.
    screen_x = (x - middle_x) * CELL_SIZE
    screen_y = (y - middle_y) * CELL_SIZE

    # pen.goto() can take the two coordinates together as a tuple.
    return (screen_x, screen_y)

def redraw():
    '''draws the snake, apple, board, and score changes'''

    # Erase the previous stamps so the snake's old tail disappears when it moves.
    pen.clearstamps()
    pen.color('green')
    for part in snake:
        pen.goto(to_screen(part))
        pen.stamp()
    # A win sets apple to None because the snake fills every square.
    if apple is not None:
        pen.color('red')
        pen.goto(to_screen(apple))
        pen.stamp()
    screen.title('Score: ' + str(score))
    screen.update()


def tick():
    '''represents a step in the game'''
    # These names get assigned inside tick() and need to keep their values between moves.
    global snake, direction, apple

    # player turns snake
    turn = request_direction(direction, pending_direction)
    if turn is not None:
        direction = turn

    # updating snake head
    new_head = next_head(snake[0], direction)

    # checks if the snake is outside the board, ending the game
    if not is_insideboard(new_head, WIDTH, HEIGHT):
        screen.title('Game over! Score: ' + str(score))
        return

    # when the new head eats apple, the snake is growing
    growing = (new_head == apple)
    snake = move_snake(snake, new_head, growing)

    # after moving the snake, if the snake hits its body, end the game
    if hits_body(snake, new_head):
        screen.title('Game over! Score: ' + str(score))
        return 

    # if the snake grew by eating an apple, add a point to score and spawn new apple
    if growing:
        update_score(1)

        # check if the snake wins after growing, ending game
        if has_won():
            apple = None
            redraw()
            screen.title('You win! Score: ' + str(score))
            return
        spawn_apple()
    elif time.monotonic() >= apple_deadline:
        # Runs when the snake misses the apple and its time is up.
        update_score(-1)
        shrink_snake(snake)
        spawn_apple()

    # if the game is still going, draw the board for next move
    redraw()
    screen.ontimer(tick, DELAY)



# linking keyboard arrows to direction turns
def press_up():
    # Each arrow function saves a request. tick() decides if the turn is allowed.
    global pending_direction
    pending_direction = 'up'

def press_down():
    global pending_direction
    pending_direction = 'down'

def press_right():
    global pending_direction
    pending_direction = 'right'

def press_left():
    global pending_direction
    pending_direction = 'left'

screen.onkey(press_up, 'Up')
screen.onkey(press_down, 'Down')
screen.onkey(press_left, 'Left')
screen.onkey(press_right, 'Right')
screen.listen()

# initalize apple and draw board before snake moves
spawn_apple()
redraw()
screen.ontimer(tick, DELAY)
screen.mainloop()
