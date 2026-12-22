"""P2, Chapter 12, fig:cor-can-again. One kilogram of aluminium from the ground, and one from old cans."""

from chb.figlib import BACK, WIDE, figure, tint

NEW, AGAIN = (23.8, 62.2), (2.5, 2.8)                                        # kWh/kg, United States 2003 (doe2007)
assert round(AGAIN[0] / NEW[0] * 100) == 11 and round(AGAIN[1] / NEW[1] * 100, 1) == 4.5
BLUE, GREY = "#2F6DB5", "#8A9097"


@figure("p2-12-can-again", size=(WIDE, 2.1), kind="graph",
        alt="Two pairs of bars for the energy of one kilogram of aluminium in kilowatt hours. From the ground: 23.8 inside "
            "the plants and 62.2 with the fuel for the electricity. From old metal: 2.5 and 2.8.")
def bars(c):
    s = 0.115
    for y, name, pair in ((2.3, "from the ground", NEW), (0, "from old metal", AGAIN)):
        c.text((-0.25, y + 0.85), name, pos="left", gap=0)
        for dy, v, col in ((0.9, pair[0], BLUE), (0.1, pair[1], GREY)):
            c.path([(0, y + dy), (v * s, y + dy), (v * s, y + dy + 0.7), (0, y + dy + 0.7)], closed=True, width=0.6,
                   fill=tint(col, 0.5), layer=BACK)
            c.text((v * s + 0.12, y + dy + 0.35), f"{v}", pos="right", gap=0, size="footnotesize")
    c.segment((0, -0.1), (0, 4.1), width=0.9)
    c.text((3.75, 3.55), "inside the plants", pos="right", gap=0, size="footnotesize", color=BLUE)
    c.text((1.35, 0.45), "with the fuel for the electricity", pos="right", gap=0, size="footnotesize", color="muted")
    c.text((0, 4.5), "energy for 1 kg, in kWh", pos="right", gap=0)
