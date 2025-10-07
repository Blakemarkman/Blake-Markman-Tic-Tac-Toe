from game import TicTacToeGame
from player import Player

def main():
  game = TicTacToeGame
  players = [
     Player("X"),
     Player("O")
  ]

  print("TIC-TAC-TOE!")
  while True:
    for player in players:
        print("input next move in col, row (Ex: 1,0)")
        row, col = player.get_move(game)

        game.mark_board(player.mark, row, col)
        game.print_board()
        if game.check_win(player.mark):
            print("---------------------")
            print(f"Player {player.mark} Wins")
            print("---------------------")
            break

main()
