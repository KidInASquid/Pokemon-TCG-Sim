class Card:
    def __init__(self, name, card_type, effects):
        self.name = name
        self.card_type = card_type
        self.effects = effects

    def use(self):
        # Implement the logic for using the card
        pass

    def __str__(self):
        return f"{self.name} ({self.card_type}): {self.effects}"