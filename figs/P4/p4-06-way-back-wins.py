"""P4, Chapter 6, fig:nev-way-back-wins. Twenty A open: nineteen go back, one goes on."""

from _p4_06 import BACK, FORWARD, FULL, HIDDEN, card, page, sign, tint

from chb.figlib import figure

ON = 13                                                # the opening that goes on
assert 20 - 1 == 19


@figure("p4-06-way-back-wins", size=(FULL, 2.2), kind="particles",
        alt="Twenty small columns. In each a blue disc A stands below and a purple diamond B above it, with an arrow up. In nineteen columns a second arrow "
            "leads down again, back to A. In one column an arrow leads up from B to a brown square C.")
def back(c):
    page(c, FULL, 2.2)
    for y, words in ((0.9, "A"), (2.6, "B"), (4.3, "C")):
        c.label((0.35, y), "\\mathrm{" + words + "}", pos="center")
    card(c, 0.8 + 0.62 * ON - 0.3, 0.45, 0.8 + 0.62 * ON + 0.34, 4.75, color=FORWARD, fill=tint(FORWARD, 0.88))
    for i in range(20):
        x = 0.82 + 0.62 * i
        sign(c, (x, 0.9), "A")
        sign(c, (x, 2.6), "B")
        if i == ON:
            c.arrow((x, 1.2), (x, 2.28), color="muted")
            sign(c, (x, 4.3), "C")
            c.arrow((x, 2.92), (x, 4.0), color=FORWARD, width=1.6)
        else:
            c.arrow((x - 0.1, 1.2), (x - 0.1, 2.28), color="muted", width=0.7)
            c.arrow((x + 0.1, 2.28), (x + 0.1, 1.2), color=BACK, width=1.0)
    c.text((4.6, 3.6), "19 go back", pos="center", color=BACK)
    c.text((8.45, 5.2), "1 goes on", pos="center", color=FORWARD)
    c.text((4.6, 4.3), "20 openings of A", pos="center", color=HIDDEN)
