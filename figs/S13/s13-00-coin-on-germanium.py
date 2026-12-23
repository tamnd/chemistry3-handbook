"""S13, the preface, fig:s13-coin-on-germanium. Nine cells from the middle of the table, and a coin on the one of germanium."""

from _s13 import page, tile
from _s13_00 import coin
from _s13_08_table import CLASSES, METAL, NONMETAL
from _s13_cards import card
from chb.figlib import FULL, figure

ROWS = [("Al", "Si", "P"), ("Ga", "Ge", "As"), ("In", "Sn", "Sb")]
ASK = ["What is the mass of one of its atoms?", "How heavy is one cubic centimetre?", "What does it make with oxygen?", "What does it make with chlorine?",
       "And why should it?"]
W, H, X, Y = 1.75, 1.75, 0.9, 0.55


@figure("s13-00-coin-on-germanium", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Nine cells of the periodic table in three rows: Al, Si, P, then Ga, a coin with a question mark, As, then In, Sn, Sb. Each cell has "
            "its proton number, from 13 to 51, and the coin lies on the number 32. Beside it stand five questions: the mass of an atom, the mass of "
            "one cubic centimetre, the oxide, the chloride, and why.")
def nine(c):
    page(c, FULL, 2.6)
    for j, row in enumerate(ROWS):
        for i, s in enumerate(row):
            kind = {METAL: "metal", NONMETAL: "nonmetal"}.get(CLASSES[s], "between")
            x, y = X + 1.85 * i, Y + 1.85 * (2 - j)
            if s == "Ge":
                tile(c, x, y, r"\ ", None, w=W, h=H)
                coin(c, x + W / 2, y + H / 2, 0.78)
            else:
                tile(c, x, y, s, kind, top=str(card(s).Z), w=W, h=H)
    for k, words in enumerate(ASK):
        c.text((7.2, 5.3 - 1.05 * k), words, pos="right", gap=0)
