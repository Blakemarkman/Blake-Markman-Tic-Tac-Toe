from game import TicTacToeGame
from player import Player, AIRandomPlayer

def main():
  game = TicTacToeGame()
  players = [
     Player("X"),
     AIRandomPlayer("O")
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
            print("Lets Play Again!")
            game.reset_board()
            break

main()
