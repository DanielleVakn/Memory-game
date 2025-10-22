#Semester Project - Memory game

# "I hereby certify that this program is soley the result of my own work
# and is in compliance with the acaemic intergity
# policy of the course syllabus and the academic intergrity policy of the CS department."

import Draw 
import time
import random


#this function initializes and returns the board as a 2d list of 30 positions 
def initializeBoard():
    board = [] 
    cardList = []
    
    #cardList contains 30 elements of numbers 1-15 for each of the 15 images
    #each time the board is initialized, the card list is shuffled
    for i in range(1,16):
        cardList.append(str(i)+".gif")
        cardList.append(str(i)+".gif")
    random.shuffle(cardList)
    
    #creating a 2d list with 30 positions in 5 rows and 6 columns 
    board = [["" for col in range(6)] for row in range(5)]
    
    #inserting the shuffled list of cards into each of the positions of board
    i = 0 
    for row in range(len(board)):
        for col in range(len(board[0])):
            board[row][col] += cardList[i]
            i+= 1


    return board
        
#This function returns a list of two positions clicked by the user, each poition
#contains x and y coordinates
def getTwoPositions(board, score, movesLeft): 

    positions = [None, None]
    xTileSize = 100 
    yTileSize = 125
    col = "" 
    row = "" 
    
    #while None is in positions, if the user clicked, get the x and y coordinates of the click 
    while None in positions: 
        if Draw.mousePressed():
                x = Draw.mouseX()
                y = Draw.mouseY()
                #if the click is within visable board space, turn the coordinates into row col
                if x > 0 and x < 600 and y > 0 and y < 625 : 
                    col =  x // xTileSize 
                    row = y // yTileSize
                    #if the click is in a position where there's a card and this is the first click
                    #add to first position in positions
                    if board[row][col]!= "match.gif" and positions[0] == None:
                        positions[0] = [col,row]
                    #if the click is in a position where there's a card and this is the second click
                    #add to second position of positions
                    elif board[row][col] != "match.gif" and positions[0] != None and [col,row] != positions[0]:
                        positions[1] = [col,row]


        drawBoard(board, positions, score, movesLeft)
        
    return positions

#this function accepts board and positions and draws the board accordingly
def drawBoard(board, positions, score, movesLeft):
   
    xTileSize = 100 
    yTileSize = 125    
    Draw.clear()
                          
    #if positions is equal to None, draw the board with all cards face up
    if positions == None:
        for row in range(len(board)):
            for col in range(len(board[0])):
                Draw.picture(board[row][col] , 100*col, 125*row)
        
        #display score and moves on the screen        
        scoreAndMoves(score, movesLeft)
                
    #If positions contains None, no card was clicked by the user,
    #draw all cards face down
    #if the card was already matched, draw the match image
    elif positions[0] == None: 
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] != "match.gif":
                    Draw.picture("cover.gif" , 100*col, 125*row)
                else:
                    Draw.picture("match.gif" ,100*col, 125*row)  
        
                  
        scoreAndMoves(score, movesLeft)  
                     
    #if the user clicked, draw the cards that were clicked face up
    #and the rest of the cards face down
    #if the card was already matched, draw the match image
    else:
        for row in range(len(board)):
            for col in range(len(board[row])):
                if positions[0] == [col,row] or positions[1] == [col,row]:
                    Draw.picture(board[row][col] , 100*col, 125*row)    
                else:
                    if board[row][col] != "match.gif":
                        Draw.picture("cover.gif" ,100*col, 125*row)
                    else:
                        Draw.picture("match.gif" ,100*col, 125*row)
                        
        scoreAndMoves(score, movesLeft)    
            
    Draw.show()
    
    

#This function displays the score and number of moves left on the screen    
def scoreAndMoves(score, movesLeft):
    Draw.setFontSize(15)
    Draw.setColor(Draw.WHITE)
    Draw.string("Score:" + str(score), 605,250)
    
    Draw.setFontSize(15)
    Draw.string("Moves:" + str(movesLeft), 605,375)
    
    Draw.show()    
    
    
#This function calls the other functions to create a game round                  
def playRound():
    #initializing score to zero and moves left to 35
    score = 0 
    movesLeft = 35
    firstCard = [] 
    secondCard = []  
    board = initializeBoard()
    #the round starts when all cards face up for 10 seconds
    drawBoard(board, None, score, movesLeft)
    time.sleep(10)
    
    
    #game round continues while the number of moves left is greater than zero
    #and the score is less than the maximus score possible
    while movesLeft > 0 and score < 15: 
        
        
        positions = getTwoPositions(board, score, movesLeft)
        firstCard = positions[0]
        secondCard = positions[1]
        
        drawBoard(board, positions, score, movesLeft)
        time.sleep(2)  
        
        #if cards are matching, replace them with the match image
        #draw the board
        #increment score by one and decrement moves by one
        
        if board[firstCard[1]][firstCard[0]] == board[secondCard[1]][secondCard[0]]:
            
            board[firstCard[1]][firstCard[0]] = "match.gif" 
            board[secondCard[1]][secondCard[0]] = "match.gif"
            drawBoard(board, positions, score, movesLeft)
            score += 1
            movesLeft -= 1     
        
        #If cards are not matching, decrement moves left by one and draw the board    
        else: 
            movesLeft -= 1
            drawBoard(board, positions, score, movesLeft)
        
        drawBoard(board, positions, score, movesLeft)
    
    #If there are no moves left and the score is less than maximum, 
    #"GAME OVER" will appear on the screen 
    if movesLeft == 0 and score < 15:
        Draw.setFontSize(60)
        Draw.setColor(Draw.BLACK)
        Draw.string("GAME OVER!" ,40,250)
        
        Draw.show()     
    
    #If the score is the maximum score possible-"YOU WON!" will appear on the screen     
    elif score == 15: 
        Draw.setFontSize(60)
        Draw.setColor(Draw.BLACK)
        Draw.string("YOU WON!" ,90,250)
        
        Draw.show() 
        
             
#main sets the canvas size, background and calls playRound
def main():
    Draw.setCanvasSize(700,625)
    Draw.setBackground(Draw.BLACK)
    playRound()
    
main()





    
    
    
