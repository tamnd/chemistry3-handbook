"""I2, Chapter 9: the ten small pictures of the data lab, once without the names of the metals and once with them."""

from _i2_09 import CLASS_HUE, CLASS_OF, FIRST, FOUR, STEP, STRUT, halides, ion, page, row, signed

SHEET = (("A", "Zn2+"), ("B", "Pb2+"), ("C", "Fe3+"), ("D", "Hg2+"), ("E", "Ni2+"), ("F", "Ag+"), ("G", "Mn2+"), ("H", "Cd2+"), ("J", "Cu2+"), ("K", "Co2+"))
WORD = {"H": "hard", "M": "middle", "S": "soft"}
TABLE_LAB = {"A": (1.30, 0.40, -0.07, -2.04), "B": (1.85, 1.55, 1.70, 2.00), "C": (6.04, 1.48), "D": (1.57, 7.30, 9.61, 13.41), "E": (1.40, 0.41, 0.50), "F": (0.40, 3.31, 4.60, 6.60),
             "G": (1.60, 0.10), "H": (1.20, 1.98, 2.15, 2.28), "J": (1.80, 0.20), "K": (1.50, 0.54)}


def sheet(c, width, height, names):
    page(c, width, height)
    order = [m for _, m in SHEET]
    if names:
        order.sort(key=lambda m: STEP[m])
    letter = {m: a for a, m in SHEET}
    for k, m in enumerate(order):
        given = TABLE_LAB[letter[m]]
        assert tuple(FIRST[m][x] for x in FOUR if x in FIRST[m]) == given, (m, FIRST[m])
        x, y = 0.65 + 2.62 * (k % 5), (4.75 if names else 4.35) - (4.15 if names else 3.85) * (k // 5)
        at = halides(c, x, y, 2.0, 2.6, -3, 14, title=False, small=True, numbers=k % 5 == 0)
        hue = CLASS_HUE[CLASS_OF[m]] if names else "ink"
        row(c, at, m, colour=hue, width=1.2, r=0.075, dash="solid", values=FIRST[m])
        c.text((x + 0.12, y + 2.35), STRUT + r"\textbf{" + letter[m] + "}", pos="right", gap=0)
        if names:
            c.label((x + 0.62, y + 2.35), ion(m), pos="right", gap=0, color=hue)
            spot = (x + 1.15, y + 0.35) if m == "Hg2+" else (x + 0.12, y + 1.9)
            c.text(spot, STRUT + WORD[CLASS_OF[m]], pos="right", gap=0, color=hue)
            c.text((x + 0.95, y - 0.78), STRUT + f"$s = {signed(STEP[m])}$", gap=0, color=hue)
    return order
