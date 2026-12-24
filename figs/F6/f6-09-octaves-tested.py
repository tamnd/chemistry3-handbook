"""F6, Chapter 9, fig:crd-octaves. The table of the octaves of 1866 with the place numbers as printed (newlands1866)."""

from _f6_09 import FULL, GREY, SLIP, SOFT, SOURCE, W, box, figure, page, say, tint

ROWS = (("H 1", "F 8", "Cl 15", "Co, Ni 22", "Br 29", "Pd 36", "I 42", "Pt, Ir 50"), ("Li 2", "Na 9", "K 16", "Cu 23", "Rb 30", "Ag 37", "Cs 44", "Os 51"),
        ("G 3", "Mg 10", "Ca 17", "Zn 24", "Sr 31", "Cd 38", "Ba, V 45", "Hg 52"), ("Bo 4", "Al 11", "Cr 19", "Y 25", "Ce, La 33", "U 40", "Ta 46", "Tl 53"),
        ("C 5", "Si 12", "Ti 18", "In 26", "Zr 32", "Sn 39", "W 47", "Pb 54"), ("N 6", "P 13", "Mn 20", "As 27", "Di, Mo 34", "Sb 41", "Nb 48", "Bi 55"),
        ("O 7", "S 14", "Fe 21", "Se 28", "Ro, Ru 35", "Te 43", "Au 49", "Th 56"))
FRIENDS = (("F", "Cl", "Br", "I"), ("Li", "Na", "K", "Rb", "Cs"), ("G", "Mg", "Ca", "Sr", "Ba, V"), ("Bo", "Al"), ("C", "Si", "Sn"), ("N", "P", "As", "Sb", "Bi"), ("O", "S", "Se", "Te"))
ODD = ("Fe", "Au")


@figure("f6-09-octaves-tested", size=(FULL, 1.95), aspect="auto", kind="periodic-table",
        alt="Seven lines and eight columns with symbols and place numbers from hydrogen, 1, to thorium, 56. Blue boxes: F, Cl, Br, I; Li, Na, K, Rb, Cs; G, Mg, Ca, Sr, Ba; Bo, Al; C, Si, Sn; "
            "N, P, As, Sb, Bi; O, S, Se, Te. Orange boxes in the last line: Fe 21 and Au 49. Cobalt and nickel share place 22 in the first line.")
def octaves(c):
    page(c, FULL, 1.95)
    w = (W - 0.1) / 8
    for i, row in enumerate(ROWS):
        for j, words in enumerate(row):
            name = words.rsplit(" ", 1)[0]
            x, y = 0.05 + w * j, 4.9 - 0.7 * i
            friend, odd = name in FRIENDS[i], name in ODD
            colour = SOURCE if friend else SLIP if odd else SOFT
            box(c, x + 0.04, y - 0.62, x + w - 0.04, y, colour, tint(colour, 0.85) if friend or odd else "white", 1.2 if friend or odd else 0.7)
            say(c, x + w / 2, y - 0.31, words, color=colour if friend or odd else GREY)
