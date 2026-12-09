# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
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
    

player.on_chat ("MS", MoveSteps)

def choptree(height) :   
    for i in range (height) : 
        agent.destroy(FORWARD)
        agent.move(UP,1)
    agent.move(DOWN,height)
    agent.collect_all()

player.on_chat("chop", choptree)

def mineore (mine) : 
    for i in range (mine) :
        agent.destroy(FORWARD)
        agent.destroy(LEFT)
        agent.destroy(RIGHT)
        agent.destroy(DOWN)
        agent.collect_all()
        agent.move(FORWARD,1)

player.on_chat("mine", mineore)

def buildwall(height): 
    for i in range (height) : 
        agent.place(FORWARD)
        agent.move(UP,1)

    agent.move(DOWN,height) #come backdown 
    agent.move(RIGHT,1)  #ready for next column

player.on_chat("build", buildwall)

    