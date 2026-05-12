def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_win(board):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # columns
        (0, 4, 8), (2, 4, 6)             # diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] != " ":
            return board[condition[0]]
    if " " not in board:
        return "Draw"
    return None

def main():
    board = [" "] * 9
    current_player = "X"

    print("Benvenuti a Gioco-Giocoso (Tris)!")
    print("Le posizioni sono numerate da 1 a 9, da sinistra a destra, dall'alto in basso.")

    while True:
        print_board(board)
        try:
            move = input(f"Giocatore {current_player}, inserisci la tua mossa (1-9): ")
            move = int(move) - 1
            if move < 0 or move > 8 or board[move] != " ":
                print("Mossa non valida, riprova.")
                continue
        except ValueError:
            print("Inserisci un numero valido.")
            continue
        except EOFError:
            print("\nGioco terminato.")
            break

        board[move] = current_player

        winner = check_win(board)
        if winner:
            print_board(board)
            if winner == "Draw":
                print("Pareggio!")
            else:
                print(f"Complimenti! Il giocatore {winner} ha vinto!")
            break

        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    main()
