# filepath: /pokemon-tcg-sim/pokemon-tcg-sim/src/game.py
class Game:
    def __init__(self):
        self.players = []
        self.current_turn = 0

    def add_player(self, player):
        self.players.append(player)

    def start_game(self):
        print("Starting the Pokémon Trading Card Game!")
        self.game_loop()

    def game_loop(self):
        while True:
            current_player = self.players[self.current_turn]
            print(f"It's {current_player.name}'s turn.")
            # Here you would implement the logic for the player's turn
            # For now, we'll just switch turns
            self.current_turn = (self.current_turn + 1) % len(self.players)

# Example usage
if __name__ == "__main__":
    game = Game()
    game.start_game()