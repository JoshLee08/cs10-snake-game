# All code for the game will be residing in here, made entirely through Python.


# list of things we need

  '''
  1. Map to constrain the game. Can be done with a board
  2. Snake Player Object: Need players to be able to use up down left right arrows to move around the snake, which will be a list.
  3. Apple objects: single coordinate ([5,10]). When snake head and apple overlap, append another coordinate at the end of the snake object
  4. score function: update every time snake interact with apple object, meaning everytime head of snake == apple coordinate.
  5. win condition: when the snake == board, win
  6. lose condition: whenever snake is outside the board
  7. game loop: every tick (e.g. 0.1 seconds), move the snake one step its current direction,
   then check apple, score, win,  lose, then redraw.
  8.display: show the board ,snake apple,score on screen.
  9.apple spawning rule: pick a random block that isn't apart of the snake.
