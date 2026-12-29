from PokerRoom import Card, Deck, HandRank
from collections import Counter
from evaluator import evaluate

def simulate(hands, board, trials):
    pot_share = [0] * len(hands)

    for x in range(trials):
        newdeck = Deck()

        simhand = []
        newdeck.remove_cards(board)
        for hand in hands:
            if hand is not None:
                newdeck.remove_cards(hand)

        for hand in hands:
            if hand is None:
                simhand.append(newdeck.deal_card(2))
            else:
                simhand.append(hand)

        full_board = board + newdeck.deal_card(5 - len(board)) # adjusts for current board state
        scores = []
        for hand in simhand:
            scores.append(evaluate(full_board + hand))
        bestscore = max(scores)
        num_winners = scores.count(bestscore)
        for i, score in enumerate(scores):
            if score == bestscore:
                pot_share[i] += 1 / num_winners

    for y in range(len(hands)):
        pot_share[y] /= trials
    return pot_share

if __name__ == "__main__":
    hands = [[Card(14, "Spades"), Card(13, "Spades")], None]
    board = [Card(13, "Hearts"), Card(7, "Clubs"), Card(2, "Spades")]
    print(simulate(hands, board, 10000)) 
