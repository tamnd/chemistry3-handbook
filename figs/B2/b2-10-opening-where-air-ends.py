"""B2, Chapter 10, fig:rsp-opening. From a person to a wall that is some nanometres thick."""

from _b2_10 import GREY, LABEL, OXYGEN, SMALL, WATER, folds, machine, mitochondrion, oval, oxygen, page, person, say, tint, two, wall, water
from chb.figlib import BACK, FULL, figure

H = 2.7


@figure("b2-10-opening-where-air-ends", size=(FULL, H), kind="drawing",
        alt="Four round pictures in a row, each one a piece of the one before. A person with an arrow of oxygen to the mouth. A cell with a nucleus "
            "and many small brown bodies. One of these bodies, cut open, with a folded inner wall. A piece of this wall with a machine in it, where "
            "oxygen becomes water.")
def draw(c):
    page(c, FULL, H)
    xs, r, y = (1.75, 5.12, 8.49, 11.86), 1.5, 4.2
    spots = ((1.75, 3.35, 0.16), (5.75, 3.55, 0.26), (8.95, 4.35, 0.2))
    for (u, v, k), x in zip(spots, xs[1:], strict=True):
        for s in (-1, 1):
            c.segment((u, v + s * k), (x - 0.45 * r, y + s * 0.88 * r), color="light", width=0.8, dash="dashed", layer=BACK)
    for x in xs:
        c.circle((x, y), r, n=60, fill="white", color=GREY, width=1.0)
    person(c, 1.75, 4.6, 0.78)
    c.arrow((0.72, 5.0), (1.46, 4.55), color=OXYGEN, width=1.6)
    say(c, 1.05, 5.25, r"$\mathrm{O_2}$", color=OXYGEN)
    c.polygon(oval(5.12, 4.2, 1.3, 1.12), fill="#F1F5F9", color=GREY, width=1.2)
    c.circle((4.75, 4.45), 0.42, fill=tint("#6D28D9", 0.75), color="#6D28D9", width=1.0)
    small = ((4.3, 3.65, 30), (4.85, 3.5, -20), (5.4, 3.95, 60), (5.75, 3.55, 20), (5.95, 4.2, 80), (5.5, 4.65, -30), (5.15, 5.05, 10), (4.3, 4.95, 50), (6.0, 4.75, 120))
    for u, v, t in small:
        c.polygon(oval(u, v, 0.19, 0.1, 20, t), fill="#FBD9A8", color="#B45309", width=0.9)
    mitochondrion(c, 8.49, 4.2, 1.3, 0.72, 4, 0.075, 1.0)
    wall(c, 10.46, 13.26, 4.1, 4.75, 0.09, back=False)
    machine(c, 11.41, 3.8, 12.31, 5.1, "IV")
    c.arrow((11.4, 3.36), (11.65, 3.75), color=OXYGEN, width=1.4)
    c.arrow((12.05, 3.75), (12.3, 3.36), color=WATER, width=1.4)
    c.circle((1.75, 3.35), 0.16, color=LABEL, width=1.2)
    c.circle((5.75, 3.55), 0.27, color=LABEL, width=1.2)
    c.circle((8.95, 4.35), 0.2, color=LABEL, width=1.2)
    say(c, 11.3, 3.12, r"$\mathrm{O_2}$", color=OXYGEN)
    say(c, 12.25, 3.12, "water", color=WATER)
    names = ("a person", "one of the cells", "a mitochondrion", "its inner wall")
    for x, a, b in zip(xs, names, ("the lung lets it in", "many small bodies", "two walls, many folds", "the oxygen ends here"), strict=True):
        say(c, x, 2.1, a)
        say(c, x, 1.62, b, color="mutedtext", size=SMALL)
    say(c, 6.79, 0.7, "each picture is a small piece of the one before it; nothing is to scale", color="mutedtext")
