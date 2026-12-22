"""F2, Chapter 5, fig:mak-summary-map. Four questions before a solution is made, with the 250 mL of the chapter as the example."""

from _f2_05 import DEEP, GOOD, PUSH, STEEL, WATER, crumbs, outline_of, scale, tint

from chb.figlib import FULL, figure

ASK = [("How much solid?", PUSH, "$m = c\\,V M$", "read the formula", "on the bottle"),
       ("How much volume?", WATER, "up to the ring", "with every rinse,", "then ten turns"),
       ("How good is it?", GOOD, "the largest bar", "0.5 percent here,", "from the balance"),
       ("What label?", STEEL, "before you weigh", "a stranger reads it", "in a month")]
assert abs(0.150 * 0.250 * 58.44 - 2.19) < 0.002 and abs(100 * 0.01 / 2.19 - 0.46) < 0.005
W, GAP = 5.6, 0.65


@figure("f2-05-summary-four-questions", size=(FULL, 3.4), kind="map",
        alt="Four cards in a row, joined by arrows. How much solid: m is c times V times M, read the formula on the bottle; a balance shows 2.19 grams. How much volume: up to the ring, "
            "with every rinse, then ten turns; a flask that is filled to the ring. How good is it: the largest bar decides, 0.5 percent here, from the balance; four bars, one much longer. "
            "What label: before you weigh, a stranger reads it in a month; a label with the name, the strength, the date and the person.")
def four(c):
    c.view(0, 4 * W + 3 * GAP, 0, 12.4)
    for i, (question, colour, first, second, third) in enumerate(ASK):
        x0 = i * (W + GAP)
        x = x0 + W / 2
        c.rounded_rect(x0 + 0.04, 0.1, x0 + W - 0.04, 12.3, 0.25, fill="white", color=colour, width=1.2)
        c.rounded_rect(x0 + 0.04, 10.7, x0 + W - 0.04, 12.3, 0.25, fill=tint(colour, 0.82), color=colour, width=1.2)
        c.text((x, 11.5), r"\strut " + question, gap=0)
        c.text((x, 2.75), r"\strut " + first, gap=0, color=colour)
        c.text((x, 1.65), r"\strut " + second, gap=0, size="small")
        c.text((x, 0.8), r"\strut " + third, gap=0, size="small")
        if i < 3:
            c.segment((x0 + W + 0.02, 11.5), (x0 + W + GAP - 0.02, 11.5), color="ink", width=1.4, arrow="->")
    x = W / 2
    top = scale(c, x, 4.4, "2.19 g", w=4.2, h=1.7)
    c.path([(x - 1.2, top + 0.6), (x - 0.85, top), (x + 0.85, top), (x + 1.2, top + 0.6)], width=1.0)
    crumbs(c, x, top + 0.05, 1.4, 0.55)
    x += W + GAP
    small(c, x, 3.6)
    x += W + GAP
    for k, share in enumerate((0.456, 0.1, 0.048, 0.035)):
        y = 8.6 - 1.25 * k
        c.path([(x - 2.2, y), (x - 2.2 + 9.4 * share, y), (x - 2.2 + 9.4 * share, y + 0.75), (x - 2.2, y + 0.75)], closed=True,
               fill=tint(PUSH, 0.45) if k == 0 else DEEP, color=PUSH if k == 0 else WATER, width=0.8)
        c.text((x - 2.2 + 9.4 * share + 0.12, y + 0.37), ("", "salt", "flask", "ring")[k], pos="right", size="footnotesize", gap=0)
    c.text((x - 0.1, 8.97), "mass", size="footnotesize", gap=0)
    c.segment((x - 2.2, 4.5), (x - 2.2, 9.7), color="ink", width=0.8)
    x += W + GAP
    c.rounded_rect(x - 2.3, 4.2, x + 2.3, 9.7, 0.15, fill=tint(STEEL, 0.93), color=STEEL, width=0.9)
    for k, words in enumerate((r"$\mathrm{NaCl}$ in water", "0.150 mol/L", "14 March 2026", "A. Lim", "no hazard")):
        c.text((x, 9.0 - 1.0 * k), words, size="footnotesize", gap=0)


def small(c, x, y):
    """The flask of the chapter in a smaller size: the same outline, drawn 6.3 high."""
    shape, mark = outline_of(250)
    k = 6.3 / shape[-1][1]
    pts = [(k * r, k * z) for r, z in shape]
    ring = k * mark
    wet = [p for p in pts if p[1] <= ring]
    r = pts[-1][0]
    wet.append((r, ring))
    c.path([(x + a, y + b) for a, b in wet] + [(x - a, y + b) for a, b in reversed(wet)], closed=True, color=None, fill=DEEP)
    c.path([(x + a, y + b) for a, b in pts] + [(x - a, y + b) for a, b in reversed(pts)], width=1.0)
    c.segment((x - 2.2 * r, y + ring), (x + 2.2 * r, y + ring), width=1.1)
