"""P4, Chapter 8, fig:pas-three-views. One moment in three pictures: walkers on a pass, three atoms, a point on the curve."""

from _p4_08 import FORMED, FULL, INK, PASS, SMALL, USED, WAY, WAY_E, WAY_S, ball, bond, frame, land, math, np, page, text, walker

from chb.figlib import figure

H = 2.5


def ground(x):
    return 1.0 + 2.6 * math.exp(-((x - 2.15) / 1.05) ** 2)


@figure("p4-08-three-views-pass", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side. What you see: a walker at the highest point of a pass, others below on both sides. What the particles do: three hydrogen atoms in a row with two dashed "
            "bonds of the same length, 93 picometres. What the symbols say: a curve of energy with a point at the top, 41.6 kilojoules per mole.")
def views(c):
    page(c, FULL, H)
    for x, words in ((2.15, "what you see"), (6.65, "what the particles do"), (11.2, "what the symbols say")):
        text(c, x, 5.95, words)
    land(c, [(x, ground(x)) for x in np.linspace(0.1, 4.2, 100)], 0.5)
    walker(c, 2.15, ground(2.15), 0.95, PASS)
    walker(c, 1.05, ground(1.05), 0.6, INK)
    walker(c, 0.5, ground(0.5), 0.6, INK)
    walker(c, 3.55, ground(3.55), 0.6, INK)
    y, d = 3.1, 1.5
    for x, k in ((6.65 - d, FORMED), (6.65, USED)):
        bond(c, x, x + d, y, k, "dashed", 2.4)
        c.arrow((x, y - 0.75), (x + d, y - 0.75), color=k, width=0.8, both=True)
        text(c, x + d / 2, y - 1.1, "93 pm", k, size=SMALL)
    for x in (6.65 - d, 6.65, 6.65 + d):
        ball(c, x, y, 0.36, PASS)
    c.label((6.65 + d + 0.42, y + 0.42), r"\ddagger", pos="center", color=PASS)
    f = frame(c, (-110, 110), (0, 50), (10.0, 1.0, 12.4, 5.0))
    f.axes("", "E", "", "", xticks=(), yticks=(), over=0.2)
    f.curve(([s for s in WAY_S if abs(s) <= 110], [e for s, e in zip(WAY_S, WAY_E, strict=True) if abs(s) <= 110]), color=WAY, width=1.8)
    c.circle(f(0, 41.6), 0.13, n=30, color=PASS, fill=PASS)
    text(c, *f(0, 41.6), "41.6 kJ/mol", PASS, "above", gap=5, size=SMALL)
    text(c, 11.2, 0.6, "way", INK, size=SMALL)
