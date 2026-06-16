class BayesianInference:

    def probability_win(self, properties_owned):

        if properties_owned >= 4:
            return 0.85

        elif properties_owned >= 2:
            return 0.60

        return 0.30