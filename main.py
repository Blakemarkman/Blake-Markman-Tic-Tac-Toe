from game import TicTacToeGame
from player import Player, AIRandomPlayer, PeekAheadAIPlayer

BANNER = r"""
        ,----,                                  ,----,                                   ,----,                   
      ,/   .`|                                ,/   .`|                                 ,/   .`|                   
    ,`   .'  :                              ,`   .'  :                               ,`   .'  :                   
  ;    ;     / ,--,                       ;    ;     /                             ;    ;     /                   
.'___,/    ,',--.'|                     .'___,/    ,'                            .'___,/    ,'  ,---.             
|    :     | |  |,                      |    :     |                             |    :     |  '   ,'\            
;    |.';  ; `--'_       ,---.          ;    |.';  ;  ,--.--.     ,---.          ;    |.';  ; /   /   |   ,---.   
`----'  |  | ,' ,'|     /     \         `----'  |  | /       \   /     \         `----'  |  |.   ; ,. :  /     \  
    '   :  ; '  | |    /    / '             '   :  ;.--.  .-. | /    / '             '   :  ;'   | |: : /    /  | 
    |   |  ' |  | :   .    ' /              |   |  ' \__\/: . ..    ' /              |   |  ''   | .; :.    ' / | 
    '   :  | '  : |__ '   ; :__             '   :  | ," .--.; |'   ; :__             '   :  ||   :    |'   ;   /| 
    ;   |.'  |  | '.'|'   | '.'|            ;   |.' /  /  ,.  |'   | '.'|            ;   |.'  \   \  / '   |  / | 
    '---'    ;  :    ;|   :    :            '---'  ;  :   .'   \   :    :            '---'     `----'  |   :    | 
             |  ,   /  \   \  /                    |  ,     .-./\   \  /                                \   \  /  
              ---`-'    `----'                      `--`---'     `----'                                  `----'   
                                                                                                                  
"""


def main():
  print(BANNER)
  print("-------------------------------------------------------------------------------------------------------------------")
  print("TIC * TAC * TOE!")
  print("Let's Play!")
  print("-------------------------------------------------------------------------------------------------------------------")
  
  game = TicTacToeGame()
  players = [
     Player("X"),
     PeekAheadAIPlayer("O")
  ]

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
        if game.check_tie():
            print("---------------------")
            print("Cats game! No one Wins!!")
            print("Lets Play Again!")
            game.reset_board()
            break

main()

