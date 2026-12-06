import itertools
from tictactoe import best_move, winner

def test_takes_win_and_blocks():
    b = list("OO XX    ")
    assert best_move(b, "O") == 2
    b = list("XX  O    ")
    assert best_move(b, "O") == 2

def test_ai_never_loses_vs_any_opponent():
    def explore(b, turn):
        if winner(b): assert winner(b) != "X"; return
        if " " not in b: return
        if turn == "O":
            b[best_move(b, "O")] = "O"; explore(b, "X"); return
        for i in range(9):
            if b[i] == " ":
                c = b[:]; c[i] = "X"; explore(c, "O")
    explore([" "] * 9, "X")
