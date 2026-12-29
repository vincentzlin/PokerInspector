from PokerRoom import Card, Deck, HandRank


from collections import Counter

def get_rank_groups(cards):
    rank_counts = Counter(card.rank for card in cards)
    groups = sorted(rank_counts.items(), key=lambda item: (item[1], item[0]), reverse=True)
    return groups

def evaluate(cards):
    rank_counts = Counter(card.rank for card in cards)
    suit_counts = Counter(card.suit for card in cards)
    rank_groups = get_rank_groups(cards)
    
    result = find_straightflush(cards, suit_counts)
    if result:
        return (HandRank.STRAIGHT_FLUSH, result)
    
    result = find_four_kind(rank_counts)
    if result:
        return (HandRank.FOUR_OF_A_KIND, *result)
    
    result = find_fullhouse(rank_groups)
    if result:
        return (HandRank.FULL_HOUSE, *result)
    
    result = find_flush(cards, suit_counts)
    if result:
        return (HandRank.FLUSH, *result)

    result = find_straight(rank_counts)
    if result:
        return (HandRank.STRAIGHT, result)

    result = find_three_kind(rank_groups)
    if result:
        return (HandRank.THREE_OF_A_KIND, *result)

    result = find_two_pair(rank_groups)
    if result:
        return (HandRank.TWO_PAIR, *result)

    result = find_pair(rank_groups)
    if result:
        return (HandRank.PAIR, *result)

    result = find_high_card(rank_groups)
    return (HandRank.HIGH_CARD, *result)
    
def find_straightflush(cards, suit_counts):
    suit, count = suit_counts.most_common(1)[0]
    
    if count >= 5:
        flush_list = []
        for card in cards:
            if card.suit == suit:
                flush_list.append(card.rank)
        sf_counts = Counter(flush_list)
        return find_straight(sf_counts)
        
def find_four_kind(rank_counts):
    quadrank, count = rank_counts.most_common(1)[0]
    if count == 4:
        kicker_list = []
        for r in rank_counts.keys():
            if r != quadrank:
                kicker_list.append(r)
        kicker = max(kicker_list)
        return quadrank, kicker

def find_fullhouse(rank_groups):
    (triplerank, triplecount), (pairrank, paircount) = rank_groups[0], rank_groups[1]
    if triplecount == 3 and paircount >= 2:
        return triplerank, pairrank

def find_flush(cards, suit_counts):
    suit, count = suit_counts.most_common(1)[0]
    if count >= 5:
        flush_list = []
        for card in cards:
            if card.suit == suit:
                flush_list.append(card.rank)
        return sorted(flush_list, reverse=True)[:5]

def find_straight(rank_counts):
    straight_list = sorted(rank_counts.keys(), reverse=True)
    if 14 in straight_list:
        straight_list.append(1)
    for i in range(len(straight_list) - 4):
        if straight_list[i] - straight_list[i+4] == 4:
            return straight_list[i]

def find_three_kind(rank_groups):
    (triplerank, triplecount) = rank_groups[0]
    if triplecount == 3:
        return triplerank, rank_groups[1][0], rank_groups[2][0]

def find_two_pair(rank_groups):
    (pair1_rank, pair1_count), (pair2_rank, pair2_count) = rank_groups[0], rank_groups[1]
    if pair1_count == 2 and pair2_count == 2:
        kicker_list = []
        for r in rank_groups[2:]:
            kicker_list.append(r[0])
        kicker = max(kicker_list)
        return pair1_rank, pair2_rank, kicker 

def find_pair(rank_groups):
    pair_rank, pair_count = rank_groups[0]
    if pair_count == 2:
        return pair_rank, rank_groups[1][0], rank_groups[2][0], rank_groups[3][0]

def find_high_card(rank_groups):
    high_list = []
    for r in rank_groups [0:5]:
        high_list.append(r[0])
    return high_list

