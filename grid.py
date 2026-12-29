from PokerRoom import Card, ranks
from equity import simulate
from pathlib import Path
import json
import plotly.graph_objects as go

hightolow = ranks[::-1]
letters = {14: "A", 13: "K", 12: "Q", 11: "J", 10: "T"}
def get_letters(index):
    rank = hightolow[index]
    return letters.get(rank, str(rank))
    
def hand_type(row, col):
    if col > row:
        return "s"
    elif row > col:
        return "o"
    else:
        return ""

def hand_label(row, col):
    x = get_letters(row)
    y = get_letters(col)
    htype = hand_type(row, col)
    if htype == "s":
        return f"{x}{y}{htype}"
    elif htype == "o":
        return f"{y}{x}{htype}"
    else:
        return f"{x}{y}{htype}"

def hand_cards(row, col):
    if hand_type(row, col) == "s":
        card2suit = "D"
    else:
        card2suit = "C"
    return [Card(rank=hightolow[row], suit="D"), Card(rank=hightolow[col], suit=card2suit)]
            
def hand_equity(row, col, trials):
    hands = [hand_cards(row, col), None]
    boardstate = []
    result = simulate(hands, boardstate, trials)
    return result[0]


gridy = [[hand_label(row, col) for col in range(13)] for row in range(13)]
for line in gridy:
    print(line)

if Path("equities.json").exists():
    save = input("Use existing hand matrix?(y/n): ").strip().lower()
    while save not in ("y", "n"):
        print("Please pick y or n")
        save = input("Use existing hand matrix?(y/n): ").strip().lower()
else:
    save = "n"

if save == "y":
    with open("equities.json") as f:
        equities = json.load(f)
elif save == "n":
    acc = input("Choose acc level: (1 = low, 2 = med, 3 = high): ")
    acclvls = {"1": 2000, "2": 10000, "3": 50000}
    while acc not in ("1", "2", "3"):
        print("Please pick 1, 2 or 3")
        acc = input("Choose acc level: (1 = low, 2 = med, 3 = high): ")
    if acc in acclvls:
        equities = [[hand_equity(row, col, acclvls[acc]) for col in range(13)] for row in range(13)]
        with open("equities.json", "w") as f:
            json.dump(equities, f)

    
for linez in equities:
    print([round(l, 2) for l in linez])


vgrid = go.Figure(go.Heatmap(
    z=equities,
    text=gridy,
    texttemplate="%{text}",
    hovertemplate="%{text}: %{z:.1%}<extra></extra>",
))
vgrid.update_yaxes(autorange="reversed")
vgrid.update_layout(width=800, height=800, title="Preflop equity vs a random hand")
vgrid.show()