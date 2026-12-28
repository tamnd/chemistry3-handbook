"""T4, Chapter 3, paper lab. The sheet with two boxes and the cards of the first round."""

from _t4_03 import FULL, GREY, MASS, REFORM, SHIFT, arrow, figure, page, panel, says, tint, words

H = 2.95


def card(c, x, y, what, colour=MASS):
    c.rounded_rect(x - 0.42, y - 0.24, x + 0.42, y + 0.24, 0.08, color=colour, width=0.9, fill="#ffffff")
    words(c, x, y, what)


@figure("t4-03-lab-balance-a-reformer", size=(FULL, H), kind="drawing",
        alt="A sheet with three fields. On the left lie three cards of methane and nine of water. An arrow leads to the field after the reformer, with three cards of carbon monoxide, three cards of three hydrogen and six of water. A second arrow leads to the field after the shift, with three cards of carbon dioxide, three cards of three hydrogen, three cards of one hydrogen and three of water.")
def way(c):
    page(c, FULL, H)
    fields = ((0.1, "you begin", GREY, [["CH₄"] * 3, ["H₂O"] * 3, ["H₂O"] * 3, ["H₂O"] * 3]),
              (4.8, "after box 1", REFORM, [["CO"] * 3, ["3 H₂"] * 3, ["H₂O"] * 3, ["H₂O"] * 3]),
              (9.5, "after box 2", SHIFT, [["CO₂"] * 3, ["3 H₂"] * 3, ["H₂"] * 3, ["H₂O"] * 3]))
    for x, title, colour, rows in fields:
        panel(c, x, 0.8, x + 3.85, 6.7, title, colour=colour)
        for i, row in enumerate(rows):
            for k, what in enumerate(row):
                card(c, x + 0.75 + 1.17 * k, 5.4 - 1.05 * i, what)
    for x, name in ((4.0, "1"), (8.7, "2")):
        arrow(c, [(x, 3.8), (x + 0.75, 3.8)], "mass")
        words(c, x + 0.37, 4.2, name)
    words(c, 2.0, 1.2, "3 C, 30 H, 9 O")
    words(c, 6.7, 1.2, "3 C, 30 H, 9 O")
    words(c, 11.4, 1.2, "3 C, 30 H, 9 O")
    says(c, 13.3, 0.35, "invented: a batch of three methane molecules")
