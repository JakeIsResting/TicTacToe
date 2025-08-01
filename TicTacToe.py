import re

def printBoard(board):
    for y in range(len(board)):
        row = ''
        for x in range(len(board[y])):
            row += board[y][x]
        print(row)

def updateBoard(board, x, y, symbol):
    if re.search(r'\[\ \]', board[y][x]):
        board[y][x] = board[y][x].replace(' ', symbol)
        return True
    return False

def checkWin(board):
    def _checkLine(line):
        return line[0] != '[ ]' and all(cell == line[0] for cell in line)
    
    grid = [row[1:] for row in board[1:]]

    for row in grid:
        if _checkLine(row):
            return True 

    for col in range(3):
        line = [grid[row][col] for row in range(3)]
        if _checkLine(line):
            return True
        
    rightDiagonal = [grid[i][i] for i in range(3)]
    if _checkLine(rightDiagonal):
        return True
    
    leftDiagonal = [grid[i][2 - i] for i in range(3)]
    if _checkLine(leftDiagonal):
        return True
    
    return False

def checkInput(pattern, text, error):
    while True:
        value = str(input(text))
        if re.match(pattern, value):
            return value
        elif error != None:
            print(error)

def startGame():
    print('Welcome to Tic Tac Toe!\n')
    isRunning = True

    while isRunning:
        isPlayer1 = True
        result = 'Game Over! Tie!'
        moves = 9
        board = [
            ['[ ]','[1]','[2]','[3]'],
            ['[a]','[ ]','[ ]','[ ]'],
            ['[b]','[ ]','[ ]','[ ]'],
            ['[c]','[ ]','[ ]','[ ]']
        ]
        p1 = 'X'
        p2 = 'O'

        printBoard(board)

        while moves != 0:
            inputs = checkInput(r'^(?:[123]\|[abc]|[abc]\|[123])$', '\nSelect Slot: ', 'Invalid input.').split('|')

            if not inputs[0].isdigit():
                inputs = inputs[::-1]

            x = int(inputs[0])
            y = ord(inputs[1]) - 96

            if not updateBoard(board, x, y, p1 if isPlayer1 else p2):
                print('Square is taken.\n')
                continue
            
            printBoard(board)

            if checkWin(board):
                result = f'Player {1 if isPlayer1 else 2} ({p1 if isPlayer1 else p2}) Wins!'
                break

            moves -= 1
            isPlayer1 = not isPlayer1

        print(result)
        quit = checkInput(r'^[cq]$', '\n(c) to continue\n(q) to quit\n: ', 'Invalid input.')
        if quit == 'q':
            isRunning = not isRunning
    
    print('- X -')

startGame()