from game import MonopolyGame
from ai_agent import AIPlayer
from search_algorithms import bfs, dfs, ucs
from csp_module import backtracking
from bayesian_module import BayesianInference
import math

def main():

    print("===================================")
    print(" MONOPOLY AI BOARD GAME PROJECT ")
    print("===================================")

    game = MonopolyGame()
    ai = AIPlayer()

    turns = int(input("Enter number of turns to play: "))

    for turn in range(turns):

        print(f"\n========= TURN {turn + 1} =========")

        for player in game.players:

            game.handle_turn(player)

            if game.game_over():
                break

        game.show_status()

        if game.game_over():
            break

    print("\n===== AI ANALYSIS =====")

    minimax_score = ai.minimax(game, 2, True)
    alphabeta_score = ai.alpha_beta(game, 3, -math.inf, math.inf, True)

    print("Minimax Score:", minimax_score)
    print("Alpha-Beta Score:", alphabeta_score)

    print("\n===== SEARCH ALGORITHMS =====")

    print("BFS Traversal:")
    bfs('A')

    print("\nDFS Traversal:")
    dfs('A')

    print("\nUniform Cost Search Cost A->F:", ucs('A', 'F'))

    print("\n===== CSP SOLUTION =====")
    print(backtracking())

    print("\n===== BAYESIAN INFERENCE =====")

    bayes = BayesianInference()

    probability = bayes.probability_win(
        len(game.players[1].properties)
    )

    print("AI Winning Probability:", probability)

    print("\n===== GAME OVER =====")

if __name__ == "__main__":
    main()