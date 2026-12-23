"""O1, Chapter 10, fig:alk-who-comes. Six partners with their poor places."""

from _o1_10 import GREY, POOR, letters, page, ring, words

from chb.figlib import FULL, figure

H = 2.75
S = 0.77
PARTNERS = [
    ("hydrogen bromide", {1: (0, 0, "H"), 2: (1, 0, "Br")}, [(1, 2)], 1, ["the end with less"]),
    ("oxonium ion", {1: (-0.87, -0.4, "H"), 2: (0.1, 0, "O"), 3: (0.1, 1.05, "H"), 4: (1.07, -0.4, "H")}, [(1, 2), (2, 3), (2, 4)], 1, ["a proton to give"]),
    ("bromine", {1: (0, 0, "Br"), 2: (1.15, 0, "Br")}, [(1, 2)], 1, ["poor when a cloud is near"]),
    ("hydrogen chloride", {1: (0, 0, "H"), 2: (1, 0, "Cl")}, [(1, 2)], 1, ["the end with less"]),
    ("borane", {1: (0, 0, "B"), 2: (0, 1.05, "H"), 3: (-0.9, -0.52, "H"), 4: (0.9, -0.52, "H")}, [(1, 2), (1, 3), (1, 4)], 1, ["an empty place"]),
    ("copper ion", {1: (0, 0, "Cu$^+$")}, [], 1, ["it holds the cloud, no addition"]),
]


@figure("o1-10-who-comes-to-a-cloud", size=(FULL, H), kind="drawing",
        alt="Six fields with formulas. Hydrogen bromide and hydrogen chloride with a blue ring at the hydrogen atom, the oxonium ion with a ring at a "
            "hydrogen atom, bromine with a ring at one bromine atom, borane with a ring at boron, and a copper ion with a ring.")
def partners(c):
    page(c, FULL, H)
    w, h = 13.46 / 3, 3.45
    for k, (name, atoms, bonds, poor, why) in enumerate(PARTNERS):
        x, y = (k % 3 + 0.5) * w, 6.95 - (k // 3 + 0.5) * h
        c.rounded_rect(x - w / 2 + 0.08, y - h / 2 + 0.08, x + w / 2 - 0.08, y + h / 2 - 0.08, 0.1, color="light", width=0.6)
        words(c, x, y + h / 2 - 0.4, name)
        xs, ys = [a[0] for a in atoms.values()], [a[1] for a in atoms.values()]
        spot = letters(c, atoms, bonds, (x - S * (min(xs) + max(xs)) / 2, y + 0.1 - S * (min(ys) + max(ys)) / 2), S)
        ring(c, spot[poor], 0.36 if name == "copper ion" else 0.29, POOR, 1.3)
        if name == "oxonium ion":
            c.text((spot[2][0] + 0.25, spot[2][1] + 0.22), "$+$")
        words(c, x, y - h / 2 + 0.42, why[0], GREY)
