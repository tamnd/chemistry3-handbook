"""O1, Chapter 11, fig:cjg-lengths. Length and strength of one, two and three bonds between two carbon atoms."""

from _o1_11 import CARBONS, page, tint, words

from chb.figlib import FULL, figure

H = 2.35
INKS = ("#6B7280", "#0F6868", "#BE123C")
BONDS = [("ethane", 154, 377), ("ethene", 134, 728), ("ethyne", 120, 965)]


@figure("o1-11-lengths-and-strengths", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three rows. Ethane: a bond of 154 picometres, 377 kilojoules per mole. Ethene: 134 picometres, 728. Ethyne: 120 picometres, "
            "965. The bar of the strength is cut into the first bond of 377, a second step of 351 and a third step of 237.")
def lengths(c):
    page(c, FULL, H)
    unit, x0, per = 1.75 / 100, 6.0, 6.4 / 1000
    words(c, 3.55, 5.45, "length in pm", "mutedtext")
    words(c, 9.1, 5.45, "energy to break the bond in kJ/mol", "mutedtext")
    steps = [377, 728 - 377, 965 - 728]
    assert steps == [377, 351, 237] and [b[1:] for b in BONDS] == list(CARBONS.values())
    for k, (name, long, energy) in enumerate(BONDS):
        y = 4.45 - 1.45 * k
        words(c, 0.2, y, name, pos="right")
        a, b = 3.55 - long * unit / 2, 3.55 + long * unit / 2
        for j in range(k + 1):
            dy = 0.13 * (j - k / 2)
            c.segment((a, y + dy), (b, y + dy), color="ink", width=1.4)
        for x in (a, b):
            c.circle((x, y), 0.2, fill="#44474F", color="ink", width=0.6)
        words(c, 3.55, y - 0.48, str(long))
        x = x0
        for j in range(k + 1):
            c.rounded_rect(x, y - 0.27, x + steps[j] * per, y + 0.27, 0.02, fill=tint(INKS[j], 0.55), color=INKS[j], width=0.8)
            words(c, x + steps[j] * per / 2, y, f"{'+' if j else ''}{steps[j]}")
            x += steps[j] * per
        words(c, x + 0.15, y, str(energy), pos="right")
