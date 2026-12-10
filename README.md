# cs10-snake-game

Snake Game
Joshua Lee, Jaden Gomez
3042343359, 304..
Project TA: Jaclyn Huynh

**Video Link:**
Please provide a link to your video submission. This can be a Google Drive link, YouTube link, etc., as long as it is accessible to staff.

**Intro**
The snake game is a classic game that you can find and play on the google browser just by searching it up. You play as a snake that eats apples, growing in size until you fill the entire board, winning the game. You lose when you run into a wall or when you run into your own body. We added an additional rule, where the snake shrinks if it does not eat an apple in the next 5 seconds that it spawned in.

Formal instructions: https://www.snakegame.org.uk/how-to-play.html 

**Project Approval**
Our project was approved by Jaclyn Huynh. She suggested creating another function that would provide further complexity to the game, so we also implemented a snake shrinking function that occurs everytime the player does not eat the apple in time.

**Instructions**
All users need to do is run the python program locally on their own computer and start playing the game. 

Explain how users should start your program or game. Include specific terminal commands if necessary. If you utilize an external library or anything that the reader will need to download in order to play your game, please specify this. 

**Features**
The "snake" object will move through and interact with "apple” objects, gaining length as it does and increasing the score by one. If the snake is able to fill the entire area, the player wins.
If the “snake” object is unable to eat the “apple” object in the next 5 seconds it spawns, the snake will shrink and the score will decrease by one.
If the "snake" object interacts with the edges of the program, the program will end, resulting in game over.


**Justification for Complexity**
My features contribute to complexity by covering three complexity features: an extensive use of 2D nested lists, determining whether a game is over, and having a large usage for the turtle library in Python. I used 2D nested lists that continuously checked for a range of conditions, moving by one point every time. These conditions checked whether the game ended or not, and whether the player could continue playing. To manage this idea, I created a long function named “tick()” that would run through all the smaller functions to represent a singular move in the game. I used libraries such as turtle to visualize the data structures onto a game board by drawing and creating objects and board states.

**Lists & Script Variables**

**Lists:**
snake: An ordered 2D nested list of [x,y] coordinates that always spawns in the middle of the board. This was used to represent the snake character the users play.
free: An temporary list of all the empty squares on the board. This was used while the function spawn_apple() runs, checking the valid places where an apple can spawn.
apple: A single [x, y] coordinate that represents the apples the snake eats, and uses interaction between the snake and the apple lists to progress the game.
new_head: An [x, y] coordinate returned from next_head(), representing the new head of the snake after every movement.

**Global Variables:**
WIDTH: Sets the width of the board game
HEIGHT: Sets the height of the board game
CELL_SIZE: Sets the size of an individual square in the board
DELAY: The amount of time in milliseconds before the next move and board state is initialized.
board_width: the WIDTH times the CELL_SIZE, displaying the board width in pixels.
board_height: the HEIGHT times the CELL_SIZE, displaying the board width in pixels.
center_x: stores where the x-position of the snake should be
center_y: stores where the y-position of the snake should be
direction: stores a string representing the direction the snake is currently moving in
pending_direction: stores a string that represents the direction the user requests the snake move in
screen: manages window, keyboard links to directions, and timer for apple objects 
pen: draws the border of the game and the apple and snake


**Local Variables:**



**Function Table**
Each row will describe the functionality of one custom block/function, with the relevant information placed in the relevant columns (as defined above). You must include a separate row for EVERY custom block/function you create
Block / Function Name
Domain (inputs)
Range (outputs)
Behavior (role in the context of the project)
next_head()





