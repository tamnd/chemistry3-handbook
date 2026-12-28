"""I3, Chapter 12, the opening and Section 1: a chain with one length that repeats. fig:zng-opening, fig:zng-stretched, fig:zng-helix, fig:zng-two-chains,
fig:zng-check-turn."""

import math

from _i3 import CARBON, HYDROGEN, OXYGEN, SHORE, bold, page, say
from _i3_01 import table
from _i3_12 import CHAIN, balls, flat, screw, shorter, span_line

from chb.figlib import FULL, figure, tint


@figure("i3-12-opening-spots-on-a-film", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="A thread hangs upright in a thin beam. Behind it stands a film with spots in rows, one row above the other. The distance between two rows is marked, "
            "and beside it a piece of the chain with the length that repeats, 650 pm.")
def opening(c):
    page(c, FULL, 3.0)
    x0, y0, y1, o = 4.3, 0.75, 6.9, (2.5, 3.85)
    c.rounded_rect(x0, y0, x0 + 3.9, y1, 0.08, color="#334155", width=1.2, fill="#F1F5F9")
    m = (x0 + 1.95, 3.85)
    c.segment((0.35, o[1]), (x0, o[1]), color=OXYGEN, width=2.2)
    c.arrow((0.35, o[1]), (1.6, o[1]), color=OXYGEN, width=2.2)
    c.segment((o[0], 1.3), (o[0], 6.4), color=CHAIN, width=3.0)
    c.segment((o[0] - 0.45, 6.4), (o[0] + 0.45, 6.4), color="#334155", width=1.6)
    say(c, 1.0, 4.25, "beam", color=OXYGEN)
    say(c, o[0], 0.95, "thread")
    say(c, m[0], 0.4, "film, turned toward you")
    c.circle(m, 0.24, fill="#334155", color="#334155")
    gap = 0.92
    for row in range(-3, 4):
        y = m[1] + gap * row
        wide = 1.55
        c.segment((m[0] - wide - 0.25, y), (m[0] + wide + 0.25, y), color=SHORE, width=0.5, dash="dashed")
        for k, d in enumerate(((0.62, 1.05, 1.5), (0.5, 1.0, 1.42), (0.68, 1.25), (0.85,))[abs(row)]):
            for s in (-1, 1):
                r = 0.115 - 0.022 * abs(row) - 0.012 * k
                c.circle((m[0] + s * d, y), max(r, 0.045), fill="#334155", color="#334155")
    span_line(c, x0 + 4.2, m[1], m[1] + gap, "row to row")
    atoms, ties, _ = screw(6)
    turned = [(k, (x, y, z)) for k, (x, y, z) in atoms]
    from_end = (12.2, 3.9)
    upright(c, from_end, turned, ties, 0.42)
    span_line(c, 10.95, 3.9 - 0.42 * 3.25, 3.9 + 0.42 * 3.25, "", hue=HYDROGEN)
    say(c, 10.8, 3.1, "650 pm", pos="left", color=HYDROGEN)
    say(c, 12.0, 0.4, "the chain in the thread")


def upright(c, o, atoms, ties, s):
    """The screw with its axis from below to above."""
    at = [(o[0] + s * x, o[1] + s * z, y) for _, (x, y, z) in atoms]
    far, near = min(p[2] for p in at), max(p[2] for p in at)
    pale = lambda z: 0.5 * (near - z) / (near - far)
    things = [((at[i][2] + at[j][2]) / 2 - 0.05, 1, (i, j)) for i, j in ties] + [(p[2], 0, k) for k, p in enumerate(at)]
    for z, tie, k in sorted(things, key=lambda t: t[0]):
        if tie:
            p, q = at[k[0]][:2], at[k[1]][:2]
            if atoms[k[1]][0] == "g":
                q = shorter(p, q, 0.25)
            c.segment(p, q, color="white", width=3.2)
            c.segment(p, q, color=tint(CHAIN, pale(z)), width=1.8)
        elif atoms[k][0] == "c":
            c.circle(at[k][:2], 0.12, fill=tint(CHAIN, pale(z)), color="white", width=0.5)
        else:
            c.circle(at[k][:2], 0.25, fill=tint(HYDROGEN, 0.25 + pale(z)), color=HYDROGEN, width=0.8)


@figure("i3-12-stretched-and-turned", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Two chains with six units each at the same scale. Above the flat zigzag with all methyl groups in one row, touching each other, 255 pm from one to the next. "
            "Below the screw, shorter, with the methyl groups in three rows round it, and 650 pm for three units.")
def stretched(c):
    page(c, FULL, 2.8)
    s, x = 0.6, 7.7
    atoms, ties = flat(6)
    at = balls(c, (x, 5.35), atoms, ties, s, 55, big=0.8)
    g = [p for p, (k, _) in zip(at, atoms, strict=True) if k == "g"]
    ruler(c, g[2][0], g[3][0], 6.2, "255 pm")
    say(c, 0.25, 5.6, bold("stretched"), pos="right")
    say(c, 0.25, 5.1, "groups too close", pos="right", size="footnotesize")
    atoms, ties, _ = screw(6)
    at = balls(c, (x, 2.2), atoms, ties, s, 20, big=0.8)
    g = [p for p, (k, _) in zip(at, atoms, strict=True) if k == "g"]
    ruler(c, g[1][0], g[4][0], 0.35, "650 pm")
    say(c, 0.25, 2.5, bold("turned"), pos="right")
    say(c, 0.25, 2.0, "a screw", pos="right", size="footnotesize")


def ruler(c, a, b, y, words):
    """A distance along the chain."""
    for x in (a, b):
        c.segment((x, y - 0.13), (x, y + 0.13), color="ink", width=1.0)
    m = (a + b) / 2
    c.arrow((m, y), (b, y), color="ink", width=0.9)
    c.arrow((m, y), (a, y), color="ink", width=0.9)
    say(c, max(a, b) + 0.2, y, words, pos="right")


@figure("i3-12-helix-of-three-units", size=(FULL, 2.3), aspect="auto", kind="molecule-3d",
        alt="Left the screw from the side with nine units. Right the same screw from its end: the methyl groups stand at the corners of a triangle.")
def helix(c):
    page(c, FULL, 2.3)
    atoms, ties, _ = screw(9)
    balls(c, (4.8, 3.2), atoms, ties, 0.43, 20, big=0.8)
    say(c, 4.8, 0.55, "from the side")
    atoms, ties, _ = screw(6)
    at = balls(c, (11.2, 3.2), atoms, ties, 0.52, 20, end=True, big=0.8)
    g = [p[:2] for p, (k, _) in zip(at, atoms, strict=True) if k == "g"][:3]
    c.polygon(g, color=SHORE, width=1.0, dash="dashed")
    say(c, 11.2, 0.55, "from the end")


@figure("i3-12-two-regular-chains", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Two rows. Isotactic, all strokes up: 650 pm, three units, 217 pm for each. Syndiotactic, strokes up and down in turn: 740 pm, four units, 185 pm for each.")
def two(c):
    page(c, FULL, 1.75)
    for k, (name, units, whole, n, climb) in enumerate((("isotactic", "uuuuuu", "650 pm", "3", "217 pm"), ("syndiotactic", "ududud", "740 pm", "4", "185 pm"))):
        y = 2.75 - 1.75 * k
        xs = [2.9 + 0.48 * j for j in range(6)]
        say(c, 0.2, y, bold(name), pos="right")
        c.segment((xs[0] - 0.2, y), (xs[-1] + 0.2, y), color=CHAIN, width=1.7)
        for q, u in zip(xs, units, strict=True):
            e = (q, y + (0.45 if u == "u" else -0.45))
            c.segment((q, y), e, color=CARBON, width=1.7)
            c.circle(e, 0.13, fill=tint(HYDROGEN, 0.25), color=HYDROGEN, width=0.8)
        for x, w in ((7.2, whole), (9.6, n), (12.2, climb)):
            say(c, x, y, w)
    for x, w in ((7.2, "repeats after"), (9.6, "units in it"), (12.2, "one unit climbs")):
        say(c, x, 4.05, bold(w), size="footnotesize")


@figure("i3-12-check-turn-a-distance", size=(4.3, 1.1), aspect="auto", kind="drawing",
        alt="A table with three chains. A repeats after 660 pm, with three units and one turn. B repeats after 510 pm, with two units. C repeats after 1400 pm, with seven units "
            "and two turns.")
def check(c):
    page(c, 4.3, 1.1)
    table(c, 0.3, 2.6, (2.2, 2.9, 2.5, 2.7), (("Chain", "repeats after", "units in it", "turns in it"), ("A", "660 pm", "3", "1"), ("B", "510 pm", "2", "not given"),
                                              ("C", "1400 pm", "7", "2")))


if __name__ == "__main__":
    atoms, _, near = screw(9)
    print("units", len([1 for k, _ in atoms if k == "g"]), round(near, 2), round(math.dist(atoms[1][1], atoms[3][1]), 2))
