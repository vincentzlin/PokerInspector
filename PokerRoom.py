from dataclasses import dataclass
import random

ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

suitsdict = {"H": "Hearts", "D": "Diamonds", "C": "Clubs", "S": "Spades"}

@dataclass
class Card:
    rank: int
    suit: str

    def __post_init__(self):
        if self.suit in suitsdict:
            self.suit = suitsdict[self.suit]
        if self.suit not in suits:
            raise ValueError(f"Invalid suit: {self.suit}")


class Deck:
    def __init__(self):
        self.cards = []
        for s in suits:
            for r in ranks:
                self.cards.append(Card(r, s))
        random.shuffle(self.cards)
        

    def deal(self):
        return self.cards.pop()

    def deal_card(self, n):
        player_cards = []
        for i in range(n):
            player_cards.append(self.deal())
        return player_cards

    #def __eq__(self, other):
    #   return self.rank == other.rank and self.suit == other.suit

    def remove_cards(self, cards):
        for card in cards:
            self.cards.remove(card)

    

from collections import Counter
from enum import IntEnum

class HandRank(IntEnum):
    HIGH_CARD = 1
    PAIR = 2
    TWO_PAIR = 3
    THREE_OF_A_KIND = 4
    STRAIGHT = 5
    FLUSH = 6
    FULL_HOUSE = 7
    FOUR_OF_A_KIND = 8
    STRAIGHT_FLUSH = 9


if __name__ == "__main__":
    print("hello world")
    