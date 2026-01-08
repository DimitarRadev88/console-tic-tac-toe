from art import logo, line_separator, x, e, o

squares = {
    "x": x,
    "o": o,
    "": e
}


def check_is_game_over():
    for line in board:
        if line[0] == line[1] == line[2] != "":
            return True

    if board[0][0] == board[1][1] == board[2][2] != "":
        return True

    if board[2][0] == board[1][1] == board[0][2] != "":
        return True

    for c in range(0, 3):
        if board[0][c] == board[1][c] == board[2][c] != "":
            return True

    return False


def print_board():
    print(line_separator)
    for board_row in board:
        for i in range(0, 4):
            print("| " + "".join(squares[board_row[0]][i]) + " " + "".join(squares[board_row[1]][i]) + " " + "".join(squares[board_row[2]][i]) + " |")
        print(line_separator)


def in_range(r, c):
    return 0 <= r <= 2 and 0 <= c <= 2


print(logo)
is_playing = input("Play Tic Tac Toe? Type 'y' for yes, any other input for no: ").lower() == "y"
while is_playing:
    turns = 0
    board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]
    is_game_over = False
    while not is_game_over:
        for player in ["x", "o"]:
            print(f"Player {player}'s turn.")
            player_selected = False
            row = -1
            col = -1
            while not player_selected:
                print_board()
                row = int(input("Select square row from 1 to 3: ")) - 1
                col = int(input("Select square column from 1 to 3: ")) - 1
                if in_range(row, col) and board[row][col] == "":
                    player_selected = True
                else:
                    print("Square is already marked, or out of range. Please select an unmarked square!")
                    continue

            board[row][col] = player
            turns += 1

            if check_is_game_over():
                print_board()
                print(f"Player {player} wins!")
                is_game_over = True
                break
            elif turns >= 9:
                print_board()
                print(f"Draw!")
                is_game_over = True
                break

    print(logo)
    is_playing = input("Continue playing? Type 'y' for yes, any other input for no: ").lower() == "y"
