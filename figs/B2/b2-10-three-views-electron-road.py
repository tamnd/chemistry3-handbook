"""B2, Chapter 10, fig:rsp-three-views. What you see, what the particles do, what we write."""

from _b2_10 import AIR, CYT, ELECTRON, GREY, NAD, OXYGEN, Q, SMALL, Scale, bend, card, cyt, electron, machine, page, person, say, volts, wall
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-10-three-views-electron-road", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a person who breathes, with arrows in and out. What the particles do: electrons hop through three machines "
            "in a wall and over two carriers between them to oxygen. What we write: a stairway in volts, from minus 0.32 over plus 0.07 and plus "
            "0.25 to plus 0.82.")
def draw(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.3, "what you see"), (4.5, 8.95, "what the particles do"), (9.15, 13.3, "what we write")):
        card(c, x0, 0.3, x1, 5.95)
        say(c, (x0 + x1) / 2, 6.35, t, color="mutedtext")
    person(c, 2.22, 3.6, 1.35)
    c.arrow((0.5, 4.6), (1.6, 3.55), width=1.6, color=OXYGEN)
    c.arrow((2.85, 3.55), (3.95, 4.6), width=1.6, color=GREY)
    say(c, 0.9, 5.1, "air in")
    say(c, 3.45, 5.1, "air out")
    say(c, 2.22, 0.75, "somebody breathes")
    wall(c, 4.65, 8.8, 2.9, 3.9, 0.09, back=False)
    xs = (5.25, 6.65, 8.05)
    for x, w in zip(xs, ("I", "III", "IV"), strict=True):
        machine(c, x - 0.36, 2.55, x + 0.36, 4.25)
        say(c, x, 2.25, w, size=SMALL)
    hops = [(4.75, 1.75), (5.25, 3.0), (5.25, 3.7), (5.95, 3.4), (6.65, 3.7), (7.35, 4.35), (8.05, 3.75), (8.05, 3.05), (8.45, 1.75)]
    for a, b in zip(hops, hops[1:], strict=False):
        bend(c, a, b, 0.12, ELECTRON, 1.1)
    for x, y in hops[1:-1]:
        electron(c, x, y)
    say(c, 5.1, 1.5, "NADH", color=ELECTRON)
    say(c, 8.3, 1.5, r"$\mathrm{O_2}$", color=OXYGEN)
    say(c, 6.72, 5.1, "electrons hop", color=ELECTRON)
    say(c, 6.72, 0.75, "one after the other")
    s = Scale(1.45, 5.2, NAD, AIR)
    pts = [(9.3, NAD), (10.32, Q), (11.2, CYT), (12.08, AIR)]
    path = []
    for x, e in pts:
        path += [(x, s(e)), (x + (1.02 if e == NAD else 0.88), s(e))]
    c.path(path, color=ELECTRON, width=2.0)
    for (x, e), n in zip(pts, ("NADH", "Q", r"cyt.\ \textit{c}", r"$\mathrm{O_2}$"), strict=True):
        say(c, x + 0.62, s(e) + 0.27, volts(e), size=SMALL)
        say(c, x + (0.48 if e == NAD else 0.42), s(e) - 0.28, n, size=SMALL)
