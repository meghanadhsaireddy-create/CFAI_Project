import random

class Property:
    def __init__(self, name, cost, rent):
        self.name = name
        self.cost = cost
        self.rent = rent
        self.owner = None

class Player:
    def __init__(self, name, is_human=False):
        self.name = name
        self.money = 1500
        self.position = 0
        self.properties = []
        self.is_human = is_human

class MonopolyGame:

    def __init__(self):
        self.board = [
            Property("Mediterranean Avenue", 60, 10),
            Property("Baltic Avenue", 80, 15),
            Property("Reading Railroad", 200, 25),
            Property("Oriental Avenue", 100, 20),
            Property("Vermont Avenue", 120, 25),
            Property("Connecticut Avenue", 140, 30),
        ]

        self.players = [
            Player("USER", True),
            Player("AI_AGENT")
        ]

    def roll_dice(self):
        return random.randint(1, 6)

    def move_player(self, player, steps):
        player.position = (player.position + steps) % len(self.board)

    def current_property(self, player):
        return self.board[player.position]

    def buy_property(self, player, prop):
        if prop.owner is None and player.money >= prop.cost:
            player.money -= prop.cost
            prop.owner = player
            player.properties.append(prop)
            print(f"{player.name} bought {prop.name}")

    def pay_rent(self, player, prop):
        if prop.owner and prop.owner != player:
            player.money -= prop.rent
            prop.owner.money += prop.rent
            print(f"{player.name} paid rent {prop.rent} to {prop.owner.name}")

    def handle_turn(self, player):
        input(f"\n{player.name} press Enter to roll dice...")

        roll = self.roll_dice()
        self.move_player(player, roll)

        print(f"{player.name} rolled {roll}")
        print(f"{player.name} landed on {self.current_property(player).name}")

        prop = self.current_property(player)

        if prop.owner is None:

            if player.is_human:
                choice = input(f"Buy {prop.name} for ${prop.cost}? (y/n): ")

                if choice.lower() == 'y':
                    self.buy_property(player, prop)

            else:
                self.buy_property(player, prop)

        else:
            self.pay_rent(player, prop)

        print(f"{player.name} Money: ${player.money}")

    def game_over(self):
        return any(player.money <= 0 for player in self.players)

    def show_status(self):
        print("\n===== GAME STATUS =====")

        for player in self.players:
            print(f"Player: {player.name}")
            print(f"Money: ${player.money}")
            print("Properties:")

            if player.properties:
                for p in player.properties:
                    print("-", p.name)
            else:
                print("None")

            print("---------------------")