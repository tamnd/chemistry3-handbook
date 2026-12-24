"""O2, Chapter 7, fig:ald-ring. Two rings that hexane-2,5-dione could close."""

from _o2_07 import CENTRE, FULL, GIVE, TAKE, chain, cross, figure, general, hook, np, page, panel, say

H = 2.95


@figure("o2-07-ring-of-five-or-six", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, hexane-2,5-dione with its carbon atoms numbered 1 to 6 and the C=O groups at 2 and 5. Below left, the way from C1 to C5: a ring of five atoms, 1, 2, 3, 4 and 5, and the product 3-methylcyclopent-2-en-1-one; a hook. Below right, the way from C3 to C5: a ring of three atoms, 3, 4 and 5, drawn as a triangle; a cross.")
def draw(c):
    page(c, FULL, H)
    _, at = chain(c, "C C(=O) C C C(=O) C", 6.73, 6.0, 0.86)
    for n in range(1, 7):
        say(c, at(n)[0], at(n)[1] + (0.42 if n == 5 else -0.42), str(n), CENTRE)
    say(c, 9.6, 6.1, "hexane-2,5-dione", pos="right")
    panel(c, 0.05, 0.05, 8.4, 4.55)
    panel(c, 8.55, 0.05, 13.41, 4.55)
    five = [(1.95 + 1.0 * np.cos(np.pi * (0.5 - 0.4 * j)), 2.4 + 1.0 * np.sin(np.pi * (0.5 - 0.4 * j))) for j in range(5)]
    ball(c, five, "12345")
    say(c, 1.95, 4.1, "C1 to C5: five atoms")
    c.path([(3.6, 2.4), (4.3, 2.4)], color="ink", width=0.9, arrow="->")
    ring = [np.array([np.cos(np.pi * (0.5 - 0.4 * j)), np.sin(np.pi * (0.5 - 0.4 * j))]) / (2 * np.sin(np.pi / 5)) for j in range(5)]
    xy = {1: ring[0], 2: ring[1], 3: ring[2], 4: ring[3], 5: ring[4], 6: 2.2 * ring[4], 7: 2.17 * ring[1]}
    xy = {n: tuple(v) for n, v in xy.items()}
    _, at = general(c, "[CH:1]1=[C:5]([CH3:6])[CH2:4][CH2:3][C:2]1=[O:7]", 6.2, 2.3, xy=xy, bond=0.86, middle=True)
    for n, far in ((1, 1.38), (2, 0.6), (3, 1.4), (4, 1.4), (5, 0.6)):
        m = np.mean([at(k) for k in range(1, 6)], axis=0)
        p = m + (at(n) - m) * far if n != 5 else at(n) + np.array([-0.22, -0.34])
        say(c, p[0], p[1], str(n), CENTRE)
    say(c, 6.2, 0.4, "3-methylcyclopent-2-en-1-one")
    hook(c, 0.55, 0.5)
    three = [(10.98 + 0.75 * np.cos(np.pi * (0.5 - 2 * j / 3)), 2.3 + 0.75 * np.sin(np.pi * (0.5 - 2 * j / 3))) for j in range(3)]
    ball(c, three, "345")
    say(c, 10.98, 4.1, "C3 to C5: three atoms")
    cross(c, 9.05, 0.5)
    say(c, 10.98, 0.5, "strained: it opens again")


def ball(c, places, names):
    """A ring of atoms as numbered balls: the one that attacks is orange, the one that is attacked is blue."""
    c.path(places, color="ink", width=1.1, closed=True)
    p, q = places[0], places[-1]
    c.segment(p, q, color="ink", width=2.8)
    for k, (p, name) in enumerate(zip(places, names, strict=True)):
        colour = GIVE if k == 0 else TAKE if k == len(places) - 1 else "ink"
        c.circle(p, 0.24, color=colour, width=1.0, fill="white")
        say(c, p[0], p[1], name, colour)
