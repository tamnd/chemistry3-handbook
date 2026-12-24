"""F6, Chapter 3, fig:scp-three-views. The willow: what one sees, what the particles do at one leaf, what the symbols say."""

from _f6_03 import FULL, GREY, INK, LEAF, SOURCE, arrow, canvas, card, ch, figure, leaf, math, pot, say, tree

BALLS = {"C": (0.2, "#4B5563"), "O": (0.18, "#DC2626")}
PARTS = {"CO2": (("O", -0.32), ("C", 0.0), ("O", 0.32)), "O2": (("O", -0.155), ("O", 0.155))}
# 6 CO2 + 6 H2O -> C6H12O6 + 6 O2
assert (6, 12, 6 * 2 + 6) == (6, 12, 6 + 6 * 2)


def molecule(c, x, y, name, turn):
    a = math.radians(turn)
    order = PARTS[name] if name == "O2" else (PARTS[name][0], PARTS[name][2], PARTS[name][1])
    for atom, d in order:
        r, colour = BALLS[atom]
        c.circle((x + d * math.cos(a), y + d * math.sin(a)), r, n=36, color=INK, fill=colour + "BF", width=0.7)


@figure("f6-03-three-views-willow", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a willow in a pot. (b) What the particles do: one leaf; a molecule of carbon dioxide, one black atom between two red ones, goes in, and a molecule of oxygen, two red atoms, comes out. "
            "(c) What the symbols say: six CO2 and six H2O give C6H12O6, a sugar, and six O2.")
def views(c):
    canvas(c, FULL, 2.6)
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.05 + 4.52 * k
        card(c, x0, 0.05, x0 + 4.32, 5.9, GREY, 1.0)
        say(c, x0 + 2.16, 6.25, words, size="")
    top = pot(c, 2.2, 0.4, 1.5, 1.1)
    tree(c, 2.2, top, 1.35)
    x0 = 4.57
    leaf(c, x0 + 0.95, 2.35, 0.35, 2.7, k=0.55, width=1.2)
    c.segment((x0 + 0.95, 2.35), (x0 + 0.45, 2.17), color=LEAF, width=2.0)
    molecule(c, x0 + 1.0, 4.75, "CO2", 25)
    arrow(c, (x0 + 1.25, 4.35), (x0 + 1.75, 3.25))
    say(c, x0 + 1.75, 5.2, ch("CO2") + " goes in", pos="right")
    arrow(c, (x0 + 2.75, 2.6), (x0 + 3.2, 1.55))
    molecule(c, x0 + 3.35, 1.2, "O2", -20)
    say(c, x0 + 2.9, 0.65, ch("O2") + " comes out", pos="left")
    x0 = 9.09
    for y, name, words in ((5.2, "CO2", "a gas, from the air"), (4.45, "H2O", "water"), (3.7, "C6H12O6", "sugar"), (2.95, "O2", "a gas, to the air")):
        say(c, x0 + 0.25, y, ch(name), pos="right")
        say(c, x0 + 1.6, y, words, pos="right")
    c.segment((x0 + 0.25, 2.4), (x0 + 4.07, 2.4), color=GREY, width=0.6)
    say(c, x0 + 0.6, 1.7, "6 " + ch("CO2") + " + 6 " + ch("H2O"), pos="right", color=SOURCE)
    arrow(c, (x0 + 0.6, 1.0), (x0 + 1.15, 1.0), SOURCE)
    say(c, x0 + 1.3, 1.0, ch("C6H12O6") + " + 6 " + ch("O2"), pos="right", color=SOURCE)
