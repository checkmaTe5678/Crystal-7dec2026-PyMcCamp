# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################


################## On Chat Commands Section #####################
def Teleport(): 
    agent.teleport_to_player()

player.on_chat("come", Teleport)

#move commands 
def forward (steps): 
    agent.move (FORWARD, steps )

player.on_chat ("fw",forward) 

def back(steps):
    agent.move (BACK, steps)

player.on_chat ("bk", back)

def up (steps) : 
    agent.move (UP, steps  )

player.on_chat ("up",up )

def down (steps) : 
    agent.move (DOWN, steps)

player.on_chat ("dn", down )

#TURN COMMANDS 
def turnRight (): 
    agent.turn(RIGHT)

player.on_chat ("rt", turnRight )

def turnLEFT ():
    agent.turn(LEFT)

player.on_chat ("lt", turnLEFT)


def MoveSteps(): 
    agent.move(FORWARD, 5)
    agent.turn(LEFT)
    agent.move(FORWARD,5)
    agent.turn(RIGHT )
    agent.move (FORWARD,5)
    agent.move(UP,)

player.on_chat ("MS", MoveSteps)





    