"""B2, Chapter 1: the map in front of the door, and the two pictures of the lab with five packets."""

from _b2_01 import FULL, GREY, HEAT, INK, Plot, figure, model, near, page, words
from _b2_map import HEIGHT, WIDTH, Map

FOODS = (                                  # invented: fat, carbohydrate, protein in g, printed kJ, computed kJ
    ("oats", 7.0, 59, 14, 1580, 1500), ("crisps", 33, 52, 6.3, 2244, 2212), ("milk", 3.5, 4.8, 3.4, 269, 269),
    ("sugar", 0, 100, 0, 1700, 1700), ("gum", 0, 65, 0, 650, 1105),
)


@figure("b2-01-map-the-door", size=(WIDTH, HEIGHT), kind="drawing",
        alt="The map of this volume with all its streets in grey: protein, sugar and fat on the left and on top, the circle and the chain in the mitochondrion, the leaf on the left. Only the boxes of protein, sugar and fat have colour.")
def door(c):
    page(c, WIDTH, HEIGHT)
    Map(c, entrances=True)


@figure("b2-01-lab-label-table", size=(FULL, 2.3), kind="drawing",
        alt="An empty table with five rows. The columns are packet, fat in grams, carbohydrate in grams, protein in grams, printed kilojoules, computed kilojoules, and miss in percent.")
def table(c):
    page(c, FULL, 2.3)
    xs = (0.15, 3.0, 4.35, 6.75, 8.3, 10.0, 11.95, 13.3)
    heads = (("packet", ""), (r"\mbox{fat}", "g"), ("carbohydrate", "g"), ("protein", "g"), ("printed", "kJ"), ("computed", "kJ"), ("miss", "percent"))
    top, low, first = 5.65, 0.2, 4.45
    for k, (a, b) in enumerate(heads):
        x = (xs[k] + xs[k + 1]) / 2
        words(c, x, 5.3, a)
        if b:
            words(c, x, 4.8, b, GREY)
    for x in xs:
        c.segment((x, low), (x, top), color=GREY, width=0.7)
    for j in range(6):
        y = first - j * (first - low) / 5
        c.segment((xs[0], y), (xs[-1], y), color=INK if j == 0 else GREY, width=1.3 if j == 0 else 0.7)
    c.segment((xs[0], top), (xs[-1], top), color=GREY, width=0.7)


@figure("b2-01-lab-misses", size=(FULL, 3.0), kind="graph",
        alt="A graph of the printed energy against the computed one, both from 0 to 2500 kilojoules, with a line where both are equal. Four open rings stand on the line or close to it: milk at 269, sugar at 1700, oats a little above it at 1580 against 1500, crisps at 2244 against 2212. The gum stands far below the line, at 650 against 1105.")
def misses(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.6, 1.3, 12.6, 6.8), (0, 2500), (0, 2500))
    p.axes(range(0, 2501, 500), range(0, 2501, 500), "computed, kJ for 100 g or 100 mL", "printed, kJ", grid=True)
    p.points([0, 2500], [0, 2500], GREY, 1.2)
    for name, f, h, q, printed, computed in FOODS:
        near(37 * f + 17 * h + 17 * q, computed, 0)
        p.dots([computed], [printed], 2.6, HEAT, hollow=True)
        off = {"oats": (-60, 130, "left"), "crisps": (-60, 130, "left"), "milk": (90, -60, "right"), "sugar": (70, -90, "right"), "gum": (90, 0, "right")}[name]
        p.text(computed + off[0], printed + off[1], name, HEAT, pos=off[2])
    p.text(680, 830, "equal", GREY, pos="left")
    model(c, 12.6, 1.6, "all points invented")
