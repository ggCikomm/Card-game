import sys
import os
from cards import Deck
import time
from cards import Combos

def clear_screen():
    """Clear the console screen."""
    if sys.platform.startswith('win'):
        _ = os.system('cls')
    else:
        _ = os.system('clear')

def main():
    print("This is a little card game")
    players = int(input("Enter the amount of real players:"))
    ais = int(input("Enter the amount of AI players:"))
    if players + ais < 2:
        print("You need at least 2 players to play the game")
        sys.exit()
    print(f"You have {players} real players and {ais} AI players")

    gameloop(players, ais)

def gameloop(players, ais):
    playercards = {f"Player {i + 1}": [] for i in range(players)}
    playercards.update({f"AI {i + 1}": [] for i in range(ais)})
    playerranks = {f"Player {i + 1}": None for i in range(players)}
    playerranks.update({f"AI {i + 1}": None for i in range(ais)})
    rank_scores = {
        "High Card": 1,
        "Ein Paar": 2,
        "Zwei Paare": 3,
        "Drilling": 4,
        "Straße": 5,
        "Flush": 6,
        "Full House": 7,
        "Vierling": 8,
        "Straight Flush": 9,
        "Royal Flush": 10,
    }
    print("Starting the game...")
    cards = Deck()
    cards.shuffle()
    for player in range(players):
        for cardAmount in range(2):
            card = cards.deal()
            playercards[f"Player {player + 1}"].append(card)
            print(f"Player {player + 1} drew: {card[0]} of {card[1]}")
            time.sleep(1)
        input("Press Enter to continue...")
        clear_screen()
    playercards.update({f"AI {i + 1}": [cards.deal(), cards.deal()] for i in range(ais)})
    # deal 3 cards to the table
    table_cards = [cards.deal() for _ in range(3)]
    print("Table cards:")
    for card in table_cards:
        print(f"  {card[0]} of {card[1]}")
    for player, cards in playercards.items():
        hand = cards + table_cards
        rank = Combos.evaluate_hand(hand)
        print(f"{player}'s hand: {rank}")
        playerscore = rank_scores.get(rank, 0)
        playerranks[player] = playerscore
    print("Final rankings:")
    for player, score in playerranks.items():
        print(f"{player}: {score}")
main()