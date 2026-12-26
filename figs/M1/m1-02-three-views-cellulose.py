"""M1, Chapter 2, fig:gnt-three-views. Cellulose as cotton, as a chain of rings and as the unit between brackets."""

from _m1_02 import CHAIN, END, FULL, GREY, INK, SOFT, bold, figure, frame, hexa, math, page, places, say


def ring(c, x, y, r, words=True):
    """The ring of one unit: five carbon atoms and one oxygen atom at the upper right corner."""
    hexa(c, x, y, r, CHAIN, 0.85, 1.2, 0)
    if words:
        a, b = x + r * math.cos(math.radians(60)), y + r * math.sin(math.radians(60))
        c.circle((a, b), 0.16, n=18, color="white", fill="white", width=0.2)
        say(c, a, b, "O", color=END)


@figure("m1-02-three-views-cellulose", size=(FULL, 2.2), aspect="auto", kind="three-views",
        alt="Three panels. Left: a white tuft of cotton on a stalk. Middle: five rings in a row, tied by oxygen atoms, and the row goes on at both sides. Right: one ring with an oxygen atom between two brackets with the letter x.")
def views(c):
    page(c, FULL, 2.2)
    for x, words in ((0.1, "what you see"), (3.4, "what is in it"), (9.7, "what we write")):
        say(c, x, 5.3, bold(words), pos="right")
    frame(c, 0.1, 0.15, 3.15, 4.95, SOFT)
    c.path([(1.6, 0.35), (1.62, 1.0), (1.6, 1.65)], color="#8B6B43", width=3.0)
    for s in (-1, 1):
        c.path([(1.6, 1.6), (1.6 + 0.45 * s, 1.75), (1.6 + 0.75 * s, 2.2)], color="#8B6B43", width=2.2)
    for x, y in [(1.6, 2.6), (1.05, 2.75), (2.15, 2.75), (1.3, 3.3), (1.95, 3.35), (1.62, 3.75), (0.9, 3.25), (2.35, 3.25)]:
        c.circle((x, y), 0.46, n=36, color=SOFT, fill="white", width=1.0)
    for k, (x, y) in enumerate(places(4, (0.95, 2.45, 2.3, 3.8), 16, 0.22)):
        c.path([(x - 0.16, y), (x - 0.04, y + 0.07 * (-1) ** k), (x + 0.08, y), (x + 0.18, y + 0.05)], color=SOFT, width=0.8)
    frame(c, 3.4, 0.15, 9.45, 4.95, SOFT)
    y, r, step = 2.95, 0.36, 1.13
    c.segment((3.55, y), (9.3, y), color=INK, width=1.1)
    for k in range(5):
        ring(c, 4.17 + step * k, y, r)
    for k in range(4):
        x = 4.17 + step * (k + 0.5)
        c.circle((x, y), 0.15, n=18, color="white", fill="white", width=0.2)
        say(c, x, y, "O", color=END)
    say(c, 6.42, 1.45, ["one long molecule,", "ring after ring"], color=GREY)
    frame(c, 9.7, 0.15, 13.35, 4.95, SOFT)
    c.segment((10.1, y), (12.9, y), color=INK, width=1.1)
    ring(c, 11.2, y, 0.55)
    c.circle((12.08, y), 0.15, n=18, color="white", fill="white", width=0.2)
    say(c, 12.08, y, "O", color=END)
    for x, s in ((10.35, 1), (12.5, -1)):
        c.path([(x + 0.13 * s, y - 0.85), (x, y - 0.85), (x, y + 0.85), (x + 0.13 * s, y + 0.85)], color=INK, width=1.2)
    say(c, 12.72, y - 0.8, "$x$", size="small")
    say(c, 11.52, 1.25, ["the groups on the ring", "are left out"], color=GREY)
