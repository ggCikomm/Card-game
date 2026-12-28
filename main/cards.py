import random


class Deck:
    """A standard deck of 52 playing cards."""

    SUITS = ("hearts", "diamonds", "clubs", "spades")
    RANKS = (
        "A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"
    )

    def __init__(self):
        self.cards = [
            (rank, suit)
            for suit in self.SUITS
            for rank in self.RANKS
        ]

    def shuffle(self):
        """Randomize the order of the cards."""
        random.shuffle(self.cards)

    def deal(self):
        """Remove and return the top card, or None if the deck is empty."""
        if not self.cards:
            return None
        return self.cards.pop()

    def __len__(self):
        return len(self.cards)



class Combos:
    """A class to evaluate poker hands."""

    @staticmethod
    def evaluate_hand(hand):
        """Evaluate the hand and return its rank."""
        RANK_VALUE = {
            "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
            "8": 8, "9": 9, "10": 10, "T": 10,
            "J": 11, 
            "Q": 12, "K": 13, "A": 14}

        HAND_NAME = {
            8: "Straight Flush",
            7: "Vierling",
            6: "Full House",
            5: "Flush",
            4: "Straße",
            3: "Drilling",
            2: "Zwei Paare",
            1: "Ein Paar",
            0: "High Card"
        }

        # Count occurrences of each rank and suit
        rank_counts = {}
        suit_counts = {}
        for rank, suit in hand:
            rank_counts[rank] = rank_counts.get(rank, 0) + 1
            suit_counts[suit] = suit_counts.get(suit, 0) + 1

        # Check for flush
        is_flush = any(count >= 5 for count in suit_counts.values())

        # Check for straight
        unique_ranks = sorted({RANK_VALUE[rank] for rank in rank_counts.keys()})
        is_straight = any(
            unique_ranks[i] + 4 == unique_ranks[i + 4]
            for i in range(len(unique_ranks) - 4)
        )

        # Check for straight flush
        if is_flush and is_straight:
            return HAND_NAME[8]

        # Check for four of a kind
        if 4 in rank_counts.values():
            return HAND_NAME[7]

        # Check for full house
        if 3 in rank_counts.values() and 2 in rank_counts.values():
            return HAND_NAME[6]

        # Check for flush
        if is_flush:
            return HAND_NAME[5]

        # Check for straight
        if is_straight:
            return HAND_NAME[4]

        # Check for three of a kind
        if 3 in rank_counts.values():
            return HAND_NAME[3]

        # Check for two pairs
        if list(rank_counts.values()).count(2) >= 2:
            return HAND_NAME[2]

        # Check for one pair
        if 2 in rank_counts.values():
            return HAND_NAME[1]

        # If none of the above, return high card
        return HAND_NAME[0]
