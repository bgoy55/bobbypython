inboard = []
#initialize board to all 0s
for i in range(8):
    inboard.append([0]*8)
print(inboard)
#initialize board to 4th, 5th rows 0s and 1st, 2nd, 3rd, 6th, 7th, 8th rows as 1s
for i in range(0,3):
    inboard[i]= [1]*8
for i in range(5,len(inboard)):
    inboard[i] = [1]*8
print(inboard)  
#initialize board to alternate 0s 1s
for x in range(len(inboard)):
    for y in range(len(inboard[x])):
        if (x+y)%2 == 0:
            inboard[x][y] = 0
        else:
            inboard[x][y] = 1
print(inboard)    
for i in range(3,5):
    inboard[i]= [0]*8
print(inboard)
# Pass this function a list of lists, and it will
# print it such that it looks like the grids in
# the exercise instructions.
def print_board(board):
    for i in range(len(board)):
        
        
        # This line uses some Python you haven't
        # learned yet. You'll learn about this
        # part in a future lesson:
        #
        # [str(x) for x in board[i]]
        print(" ".join([str(x) for x in board[i]]))

# Your code here...
print_board(inboard)