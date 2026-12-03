# All code for the game will be residing in here, made entirely through Python.


# list of things we need

  '''
  1. Map to constrain the game. Can be done with a board
    a. Create a 15 x 15 board. 
  
  2. Snake Player Object: Need players to be able to use up down left right arrows to move around the snake, which will be a list.
    a. Link left button to moving direction of list by 90 degrees
    b. do the same for right, up, and down

  2.1 game loop: every tick (e.g. 0.1 seconds), move the snake one step its current direction,
   then check apple, score, win,  lose, then redraw.
  
  3. Apple objects: single coordinate ([5,10]). 
    a. Have single coordinates inside the board randomly appear every 5 seconds. These are apples.
    b. Always have the random coordinate NOT == the snake coordinates
    c. if the snake does not overlap with the snake function, despawn it. 
  
  4. score function: update every time snake interact with apple object, meaning everytime head of snake == apple coordinate.
    a. create a variable called score, which increments by 1 for every apple object the snake gets.
    b. have the score deincrement by 1 for every apple object the snake misses.
  
  5. win condition: when the snake == board, win
    a. When the snake coordinates and the board coordinates equal exactly, have the program end and return a win.
  
  6. lose condition: whenever snake is outside the board or snake head is the same as another coordinat of snake
    a. when the snake coordinates == any coordinate not in board, have the program end and return a lose.
    b. when snake head == any other snake coordinate, also lose.

  7. Grow feature: When snake head and apple overlap, append another coordinate at the end of the snake object
  8. Shrink feature: If the snake and the apple do not overlap within 5 seconds of the apple spawning, remove last coordinate of snake object and call apple function again.
  '''
  6. lose condition: whenever snake is outside the board
  7. game loop: every tick (e.g. 0.1 seconds), move the snake one step its current direction,
   then check apple, score, win,  lose, then redraw.
  8.display: show the board ,snake apple,score on screen.
  9.apple spawning rule: pick a random block that isn't apart of the snake.
