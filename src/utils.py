def shuffle_deck(deck):
    import random
    random.shuffle(deck)
    return deck


def display_game_status(players):
    for player in players:
        print(f"Player: {player.name}, Cards in hand: {len(player.hand)}")