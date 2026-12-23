"""P4, Chapter 13, fig:jum-moving-packet. Sodium iodide after a flash: a packet that runs out and comes back."""

from _p4_13 import BACK, FORMED, FULL, HIDDEN, USED, frame, math, np, page, tint, way

from chb.figlib import figure

REST, HOLE, TURN = 2.8, 6.9, (10, 15)                  # Å, nobelchemistry1999


def dish(r):
    """A drawing of the upper curve: steep at short distance, slowly rising after 6.9 Å."""
    return 0.44 + 0.55 * math.exp(-(r - 2.8) / 0.7) + 0.42 * (1 - math.exp(-max(r - 3.6, 0) / 5.2)) ** 2


@figure("p4-13-moving-packet", size=(FULL, 2.9), kind="graph",
        alt="A curve of energy against the distance between sodium and iodine from 2 to 16 angstrom. It falls steeply, has a flat bottom and rises slowly. A purple hill on it stands for the packet, with arrows out and back. "
            "At 6.9 angstrom an arrow leaves the curve to the word free atoms. Between 10 and 15 angstrom the packet turns.")
def packet(c):
    page(c, FULL, 2.9)
    f = frame(c, (2, 16), (0, 1.15), (0.9, 1.05, 12.2, 6.3))
    f.axes("\\mathrm{distance\\ Na\\ to\\ I}", "\\mathrm{energy}", "Å", "", xticks=(2.8, 6.9, 10, 15), yticks=(), over=0.3)
    f.curve(dish, 2.75, 15.5, color=USED, width=2.2, n=400)
    xs = np.linspace(3.9, 5.7, 60)
    hill = [tuple(f(x, dish(x) + 0.02 + 0.2 * math.exp(-0.5 * ((x - 4.8) / 0.33) ** 2))) for x in xs]
    c.polygon([*hill, tuple(f(5.7, dish(5.7) + 0.02)), tuple(f(3.9, dish(3.9) + 0.02))], fill=tint(HIDDEN, 0.55), color=HIDDEN, width=1.2)
    c.text(f(4.8, 0.86), "packet", pos="center", color=HIDDEN)
    c.path([tuple(f(5.9, 0.68)), tuple(f(10.8, 0.79))], color=HIDDEN, width=1.6, arrow="->")
    c.path([tuple(f(10.8, 0.87)), tuple(f(5.9, 0.76))], color=HIDDEN, width=1.6, arrow="->")
    c.text(f(8.4, 0.95), "out and back", pos="center", color=HIDDEN)
    c.path([tuple(f(HOLE, dish(HOLE) - 0.02)), tuple(f(8.2, 0.25))], color=FORMED, width=2.0, arrow="->")
    c.text(f(8.35, 0.22), "some leave as free atoms", pos="right", gap=0, color=FORMED)
    c.path([tuple(f(TURN[0], 1.07)), tuple(f(TURN[1], 1.07))], color="ink", width=1.2, arrow="<->")
    c.text(f(12.5, 1.13), "it turns here", pos="center")
    way(c, tuple(f(REST, 0.08)), tuple(f(REST, 0.85)), color=BACK, width=1.8)
    c.text(f(2.95, 0.12), "the flash lifts it", pos="right", gap=0, color=BACK)
