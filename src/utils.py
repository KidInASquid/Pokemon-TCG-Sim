def shuffle_deck(deck):
    import random
    random.shuffle(deck)
    return deck

def draw_card(deck):
    if deck:
        return deck.pop()
    return None

def display_game_status(players):
    for player in players:
        print(f"Player: {player.name}, Cards in hand: {len(player.hand)}")