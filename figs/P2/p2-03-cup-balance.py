"""P2, Chapter 3, fig:hea-cup-balance. Where the heat of the peroxide is after six minutes, as streams with true widths."""

from _p2_03 import HEAT_OUT, SYSTEM, WATER
from _p2_03_cup import COFFEE

from chb.figlib import WIDE, figure, tint

END = {k: v / 1000 for k, v in COFFEE["balance_at_the_end_J"].items()}            # kJ
ALL = END["reaction"]
assert abs(END["water"] + END["cup"] + END["room"] - ALL) < 1e-3
assert [round(END[k], 2) for k in ("reaction", "water", "cup", "room")] == [8.35, 7.20, 0.26, 0.89]


def stream(c, x0, x1, a, b, w, colour):
    """A stream of the width w from the height a at x0 to the height b at x1 (the lower edges), with an arrow head."""
    up, down = [], []
    for i in range(41):
        s = i / 40
        y = a + (b - a) * (3 * s * s - 2 * s ** 3)
        up.append((x0 + (x1 - x0) * s, y + w))
        down.append((x0 + (x1 - x0) * s, y))
    head = [(x1, b - 0.12), (x1 + 0.5, b + w / 2), (x1, b + w + 0.12)]
    c.path([*up, *reversed(head), *reversed(down)], closed=True, color=colour, width=0.6, fill=tint(colour, 0.6))


@figure("p2-03-cup-balance", size=(WIDE, 2.0), kind="drawing",
        alt="A broad stream of 8.35 kilojoules from the reaction divides into three: 7.20 kilojoules in the liquid, 0.26 "
            "in the cup and the thermometer, and 0.89 in the air of the room. The widths are to scale.")
def cup_balance(c):
    k = 0.42                                           # units of the drawing for each kJ
    c.view(-3.4, 11.4, -0.3, 5.0)
    c.path([(0, 0.6), (2.0, 0.6), (2.0, 0.6 + k * ALL), (0, 0.6 + k * ALL)], closed=True, color=SYSTEM, width=0.6,
           fill=tint(SYSTEM, 0.6))
    y = 0.6
    for name, b, colour, words in (("water", 0.1, WATER, "in the liquid"), ("cup", 3.55, "muted", "in the cup"),
                                   ("room", 4.3, HEAT_OUT, "in the room")):
        w = k * END[name]
        stream(c, 2.0, 5.6, y, b, w, colour)
        c.text((6.3, b + w / 2), f"{END[name]:.2f} kJ {words}", pos="right", gap=0)
        y += w
    c.text((-0.2, 0.6 + k * ALL / 2 + 0.3), "the reaction", pos="left", gap=0)
    c.text((-0.2, 0.6 + k * ALL / 2 - 0.3), f"{ALL:.2f} kJ", pos="left", gap=0)
