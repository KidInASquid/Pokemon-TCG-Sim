class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.deck = []
        self.discard_pile = []
        self.active_pokemon = None
        self.bench = []


    def draw_card(self):
        if self.deck:
            self.hand.append(self.deck.pop())
        else:
            print(f"{self.name} cannot draw a card, deck is empty!")
            return None

    def play_card(self, card):
        if card in self.hand:
            self.hand.remove(card)
            return card
        return None

    def show_hand(self):
        return [card.name for card in self.hand]