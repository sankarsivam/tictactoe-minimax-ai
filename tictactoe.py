"""Unbeatable Tic-Tac-Toe AI using minimax with alpha-beta pruning."""
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]


def winner(b):
    for a, c, d in LINES:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return None


def minimax(b, player, ai, alpha=-2, beta=2):
    w = winner(b)
    if w:
        return 1 if w == ai else -1
    if " " not in b:
        return 0
    other = "O" if player == "X" else "X"
    maximizing = player == ai
    best = -2 if maximizing else 2
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            s = minimax(b, other, ai, alpha, beta)
            b[i] = " "
            if maximizing:
                best = max(best, s); alpha = max(alpha, best)
            else:
                best = min(best, s); beta = min(beta, best)
            if beta <= alpha:
                break
    return best


def best_move(b, ai):
    other = "O" if ai == "X" else "X"
    scores = {}
    for i in range(9):
        if b[i] == " ":
            b[i] = ai
            scores[i] = minimax(b, other, ai)
            b[i] = " "
    return max(scores, key=scores.get)


def show(b):
    for r in range(3):
        print(" | ".join(b[r*3:r*3+3]))
        if r < 2: print("--+---+--")


def play():
    b = [" "] * 9
    print("You are X. Enter 0-8 (left-to-right, top-to-bottom).")
    while True:
        show(b)
        b[int(input("Your move: "))] = "X"
        if winner(b) or " " not in b: break
        b[best_move(b, "O")] = "O"
        if winner(b) or " " not in b: break
    show(b)
    print(f"{winner(b)} wins!" if winner(b) else "Draw.")


if __name__ == "__main__":
    play()
