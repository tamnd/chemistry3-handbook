"""F2, Chapter 2, fig:lbl-problem-lost-label. A bottle whose label has lost a corner."""

from _f2_label import BROWN, bottle, left, pictures

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("f2-02-problem-lost-label", size=(WIDE, 2.55), kind="drawing",
        alt="A closed brown bottle, and its label drawn large. The upper left corner is torn off. What is left of the name is: ium hydroxide. Below it is the corrosion "
            "sign, the word Danger and the sentence Causes severe skin burns and eye damage. No strength, no name of a person and no date can be read.")
def lost(c):
    c.view(0, 10.7, 0, 6.4)
    bottle(c, 1.75, 0.3, 2.9, 4.9, colour=BROWN, k=0.35)
    small = [(0.6, 1.0), (2.9, 1.0), (2.9, 3.2), (1.75, 3.2), (1.6, 2.95), (1.35, 2.85), (1.2, 2.5), (0.95, 2.4), (0.8, 2.1), (0.6, 2.0)]
    c.path(small, closed=True, fill="#FBF8EE", color="ink", width=0.7)
    c.path([(2.9, 1.0), (3.9, 0.3), (3.9, 6.1), (2.9, 3.2)], closed=True, fill="#F1F5F9", color=None)
    c.path([(3.9, 0.3), (10.5, 0.3), (10.5, 6.1), (6.9, 6.1), (6.65, 5.55), (6.2, 5.4), (6.0, 4.85), (5.3, 4.7), (5.05, 4.15), (4.4, 4.1), (4.2, 3.7), (3.9, 3.6)],
           closed=True, fill="#FBF8EE", color="ink", width=0.9)
    left(c, 6.95, 5.3, "ium hydroxide", size="large")
    pictures(c, 5.15, 2.75, 0.95, ["GHS05"])
    left(c, 7.4, 2.75, "Danger", size="large")
    left(c, 4.2, 1.2, "Causes severe skin burns", size="normalsize")
    left(c, 4.2, 0.72, "and eye damage.", size="normalsize")
