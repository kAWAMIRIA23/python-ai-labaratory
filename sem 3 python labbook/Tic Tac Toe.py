#Tic Tac Toe
board = [' ']*9

def show():
    for i in range(3):
        print('|'.join(board[i*3:i*3+3]))
        if i < 2: print('-+-+-')

def win(p):
    combos = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(all(board[x]==p for x in c) for c in combos)

p = 'X'
for _ in range(9):
    show()
    m = int(input(f"Player {p}, choose (1-9): ")) - 1
    if board[m] != ' ':
        print("Taken!"); continue
    board[m] = p
    if win(p):
        show(); print(f"🎉 Player {p} wins!"); break
    p = 'O' if p == 'X' else 'X'
else:
    show(); print("It's a draw!")

