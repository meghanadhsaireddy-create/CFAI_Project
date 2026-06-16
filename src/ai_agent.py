import copy
import math

class AIPlayer:

    def heuristic(self, player):
        property_value = sum(p.cost for p in player.properties)
        return player.money + property_value

    def evaluate(self, game):
        user = game.players[0]
        ai = game.players[1]

        return self.heuristic(ai) - self.heuristic(user)

    def minimax(self, game, depth, maximizing):

        if depth == 0 or game.game_over():
            return self.evaluate(game)

        if maximizing:
            best = -math.inf

            for move in range(1, 7):
                new_game = copy.deepcopy(game)
                ai = new_game.players[1]

                new_game.move_player(ai, move)

                score = self.minimax(new_game, depth - 1, False)

                best = max(best, score)

            return best

        else:
            best = math.inf

            for move in range(1, 7):
                new_game = copy.deepcopy(game)
                user = new_game.players[0]

                new_game.move_player(user, move)

                score = self.minimax(new_game, depth - 1, True)

                best = min(best, score)

            return best

    def alpha_beta(self, game, depth, alpha, beta, maximizing):

        if depth == 0 or game.game_over():
            return self.evaluate(game)

        if maximizing:
            value = -math.inf

            for move in range(1, 7):
                new_game = copy.deepcopy(game)
                ai = new_game.players[1]

                new_game.move_player(ai, move)

                value = max(
                    value,
                    self.alpha_beta(new_game, depth - 1, alpha, beta, False)
                )

                alpha = max(alpha, value)

                if alpha >= beta:
                    break

            return value

        else:
            value = math.inf

            for move in range(1, 7):
                new_game = copy.deepcopy(game)
                user = new_game.players[0]

                new_game.move_player(user, move)

                value = min(
                    value,
                    self.alpha_beta(new_game, depth - 1, alpha, beta, True)
                )

                beta = min(beta, value)

                if beta <= alpha:
                    break

            return value