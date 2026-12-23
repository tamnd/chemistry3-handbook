"""P4, Chapter 4, fig:ste-counters. The box of the game after some turns, with the two rules."""

from _p4_04 import FORMED, FULL, HIDDEN, USED, page, tint

from chb.figlib import figure

GONE_A, GONE_B = {3, 8, 11, 14, 19}, {1, 6, 9, 12, 20}  # five meetings: two pairs wait, three are products
PAIRS, PRODUCTS = 2, 3
assert len(GONE_A) == len(GONE_B) == PAIRS + PRODUCTS


@figure("p4-04-lab-counters", size=(FULL, 2.35), kind="drawing",
        alt="Two rows of 20 squares with numbers, one for A and one for B. In each row five squares are empty. Beside them stand two pairs and three products. Under them the rules. Rule 1: draw two numbers, and if both squares have a counter, they become a pair. Rule 2: throw a "
            "coin for each pair, heads makes a product.")
def the_box(c):
    page(c, FULL, 2.35)
    w = 0.445
    for name, y, gone, color in (("A", 4.65, GONE_A, USED), ("B", 3.55, GONE_B, FORMED)):
        c.label((0.3, y + w / 2), rf"\mathrm{{{name}}}", pos="center", color=color)
        for k in range(1, 21):
            x = 0.6 + w * (k - 1)
            c.path([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], closed=True, width=0.5, color="muted")
            c.text((x + w / 2, y - 0.2), str(k), pos="center", tick=True, color="muted")
            if k not in gone:
                c.circle((x + w / 2, y + w / 2), 0.16, n=30, width=0.7, color=color, fill=tint(color, 0.55))
    c.text((10.7, 5.35), "pairs", pos="center", color=HIDDEN)
    c.text((12.5, 5.35), "products", pos="center")
    for x0, n, edge in ((10.7, PAIRS, HIDDEN), (12.5, PRODUCTS, "ink")):
        for k in range(n):
            y = 4.75 - 0.55 * k
            c.rounded_rect(x0 - 0.42, y - 0.22, x0 + 0.42, y + 0.22, 0.2, color=edge, width=0.8, fill="white")
            c.circle((x0 - 0.16, y), 0.15, n=30, width=0.7, color=USED, fill=tint(USED, 0.55))
            c.circle((x0 + 0.16, y), 0.15, n=30, width=0.7, color=FORMED, fill=tint(FORMED, 0.55))
    for y, head, words in ((2.2, "Rule 1", "Draw a number for A and one for B. Two counters there: they become a pair."),
                           (1.45, "Rule 2", "Throw a coin for each pair. Heads: the pair becomes a product.")):
        c.text((0.15, y), head, pos="right", gap=0, color=HIDDEN)
        c.text((1.5, y), words, pos="right", gap=0)
    c.text((0.15, 0.6), "Five meetings so far: two pairs wait, three are products.", pos="right", gap=0, color="muted")
