"""F6, Chapter 5, fig:tpo-three-views. The red powder and its parts: what one sees, what the particles do, what the symbols say."""

from _f6_05 import FULL, GREY, INK, METAL, RED, SOURCE, box, ch, figure, heap, math, page, say, tint


def atom(c, x, y, name):
    """A ball for one atom: mercury is large and grey, oxygen small and red."""
    r, colour = (0.27, METAL) if name == "Hg" else (0.17, "#DC2626")
    c.circle((x, y), r, n=36, color=INK, fill=tint(colour, 0.25), width=0.7)


@figure("f6-05-three-views-red-powder", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a red heap, an arrow down, a silver drop and a dashed outline with the word gas. (b) "
            "What the particles do: a box with four pairs of one mercury and one oxygen atom, an arrow down, and a box with four "
            "single mercury atoms and two pairs of oxygen atoms. (c) What the symbols say: HgO, red solid; Hg, liquid metal; O2, "
            "gas without colour; and an equation with question marks for the numbers.")
def three_views_red_powder(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        say(c, x0 + 2.16, 6.62, words, size="normalsize")
    # what one sees
    heap(c, 2.2, 4.4, 1.9, 0.95, RED)
    c.segment((0.9, 4.38), (3.5, 4.38), color=GREY, width=1.4)
    say(c, 2.2, 5.75, "red powder")
    c.arrow((2.2, 4.1), (2.2, 3.1), color=INK, width=1.6)
    c.polygon([(1.2 + 0.5 * math.cos(math.pi * k / 20), 1.75 + (0.33 if k < 21 else 0.2) * math.sin(math.pi * k / 20)) for k in range(41)], color=METAL, fill=tint(METAL, 0.35), width=1.2)
    c.segment((0.4, 1.53), (2.1, 1.53), color=GREY, width=1.4)
    c.circle((3.2, 1.95), 0.68, n=48, color=GREY, fill=None, width=1.0, dash="dashed")
    say(c, 3.2, 1.95, "gas", color=GREY)
    say(c, 1.2, 0.85, "liquid metal")
    # what the particles do
    x0 = 4.57
    for y in (3.75, 0.75):
        c.rounded_rect(x0 + 0.45, y, x0 + 3.87, y + 2.0, 0.08, color=GREY, width=0.9, fill="#FBFCFD")
    c.arrow((x0 + 2.16, 3.62), (x0 + 2.16, 2.9), color=INK, width=1.6)
    for u, v, turn in ((0.95, 5.2, 20), (2.55, 5.15, -25), (1.3, 4.3, -15), (3.0, 4.25, 30)):
        a = math.radians(turn)
        atom(c, x0 + u, v, "Hg")
        atom(c, x0 + u + 0.44 * math.cos(a), v + 0.44 * math.sin(a), "O")
    for u, v in ((0.9, 2.3), (1.55, 1.2), (2.75, 1.25), (3.45, 2.3)):
        atom(c, x0 + u, v, "Hg")
    for u, v, turn in ((2.05, 2.2, 15), (3.4, 1.3, 100)):
        a = math.radians(turn)
        for s in (-1, 1):
            atom(c, x0 + u + 0.155 * s * math.cos(a), v + 0.155 * s * math.sin(a), "O")
    say(c, x0 + 2.16, 6.02, "before", color=GREY)
    say(c, x0 + 2.16, 0.4, "after", color=GREY)
    # what the symbols say
    x0 = 9.09
    for y, species, words in ((5.3, "HgO", "red, solid"), (4.3, "Hg", "metal, liquid"), (3.3, "O2", "gas, no colour")):
        say(c, x0 + 0.4, y, ch(species), pos="right", size="large")
        say(c, x0 + 1.75, y, words, pos="right")
    c.segment((x0 + 0.4, 2.55), (x0 + 3.92, 2.55), color=GREY, width=0.6)
    for u, y, species in ((0.75, 1.9, "HgO"), (0.75, 1.0, "Hg"), (2.45, 1.0, "O2")):
        box(c, x0 + u - 0.3, y - 0.24, x0 + u + 0.18, y + 0.24, "white", SOURCE, 0.9)
        say(c, x0 + u - 0.06, y, "?", color=SOURCE)
        say(c, x0 + u + 0.28, y, ch(species), pos="right", size="normalsize")
    c.arrow((x0 + 2.0, 1.9), (x0 + 2.75, 1.9), color=INK, width=1.3)
    say(c, x0 + 1.85, 1.0, "+", size="normalsize")
