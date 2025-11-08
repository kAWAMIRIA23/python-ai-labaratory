# Tic Tac Toe Game

board = [' ' for _ in range(9)]

def print_board():
    for i in range(3):
        print(board[i*3] + "|" + board[i*3+1] + "|" + board[i*3+2])
        if i < 2:
            print("-+-+-")

def check_winner(player):
    win_combos = [(0,1,2), (3,4,5), (6,7,8),
                  (0,3,6), (1,4,7), (2,5,8),
                  (0,4,8), (2,4,6)]
    return any(board[a] == board[b] == board[c] == player for a,b,c in win_combos)

def tic_tac_toe():
    player = "X"
    for turn in range(9):
        print_board()
        move = int(input(f"Player {player}, enter your move (0-8): "))
        if board[move] == " ":
            board[move] = player
            if check_winner(player):
                print_board()
                print(f"Player {player} wins!")
                return
            player = "O" if player == "X" else "X"
        else:
            print("Invalid move, try again.")
    print_board()
    print("It's a draw!")

tic_tac_toe()
