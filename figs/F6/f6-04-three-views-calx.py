"""F6, Chapter 4, fig:phg-three-views. The calx of tin: what one sees, what the particles do, what the symbols say."""

from _f6_04 import FULL, GREY, INK, METAL, OXYGEN, POWDER, ch, figure, heap, ingot, math, page, say, smooth, tint


def atom(c, x, y, name):
    """A ball for one atom: tin is large and grey, oxygen small and red."""
    r, colour = (0.27, METAL) if name == "Sn" else (0.17, OXYGEN)
    c.circle((x, y), r, n=36, color=INK, fill=tint(colour, 0.25), width=0.7)


@figure("f6-04-three-views-calx", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a bright bar of tin with a white powder on it, and a heap of white powder. (b) What "
            "the particles do: a box with four single tin atoms and four pairs of oxygen atoms, an arrow down, and a box with a "
            "pattern of four tin and eight oxygen atoms. (c) What the symbols say: Sn, metal; O2, gas in the air; SnO2, white "
            "powder; and the equation Sn + O2 gives SnO2.")
def three_views_calx(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        say(c, x0 + 2.16, 6.62, words, size="normalsize")
    # what one sees
    ingot(c, 2.2, 4.3, 2.9, 0.62)
    c.polygon(smooth([(0.95, 4.95), (1.35, 5.2), (1.9, 5.08), (2.4, 5.26), (2.9, 5.1), (3.3, 5.0), (3.05, 4.9), (1.0, 4.9), (0.95, 4.95)]), color=POWDER, fill="white", width=1.0)
    say(c, 2.2, 5.75, "a white skin on bright tin")
    c.arrow((2.2, 4.0), (2.2, 3.0), color=INK, width=1.6)
    heap(c, 2.2, 1.4, 2.5, 1.2, POWDER, k=0.85)
    c.segment((0.6, 1.38), (3.8, 1.38), color=GREY, width=1.4)
    say(c, 2.2, 0.75, "a white powder, the calx")
    # what the particles do
    x0 = 4.57
    for y in (3.75, 0.75):
        c.rounded_rect(x0 + 0.45, y, x0 + 3.87, y + 2.0, 0.08, color=GREY, width=0.9, fill="#FBFCFD")
    c.arrow((x0 + 2.16, 3.62), (x0 + 2.16, 2.9), color=INK, width=1.6)
    for i in range(2):
        for j in range(2):
            atom(c, x0 + 0.95 + 0.54 * i, 4.15 + 0.54 * j, "Sn")
    for u, v, turn in ((2.35, 5.3, 20), (3.35, 5.25, -35), (2.6, 4.3, 70), (3.4, 4.35, 10)):
        a = math.radians(turn)
        for s in (-1, 1):
            atom(c, x0 + u + 0.155 * s * math.cos(a), v + 0.155 * s * math.sin(a), "O")
    for i in range(4):
        atom(c, x0 + 0.99 + 0.78 * i, 1.75, "Sn")
        for v in (1.3, 2.2):
            atom(c, x0 + 0.99 + 0.78 * i, v, "O")
    say(c, x0 + 2.16, 6.02, "before", color=GREY)
    say(c, x0 + 2.16, 0.4, "after", color=GREY)
    # what the symbols say
    x0 = 9.09
    for y, species, words in ((5.3, "Sn", "metal, bright"), (4.3, "O2", "gas, in the air"), (3.3, "SnO2", "solid, white")):
        say(c, x0 + 0.3, y, ch(species), pos="right", size="large")
        say(c, x0 + 1.75, y, words, pos="right")
    c.segment((x0 + 0.4, 2.55), (x0 + 3.92, 2.55), color=GREY, width=0.6)
    say(c, x0 + 0.35, 1.55, f"{ch('Sn')} + {ch('O2')}", pos="right", size="large")
    c.arrow((x0 + 2.0, 1.55), (x0 + 2.65, 1.55), color=INK, width=1.3)
    say(c, x0 + 2.8, 1.55, ch("SnO2"), pos="right", size="large")
