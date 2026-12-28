"""Q2, Chapter 7, fig:cnf-order. The energies of eleven shapes of alanine by MMFF94 and by GFN2-xTB. Data: data/Q2/alanine-shapes, cheap.csv."""
from _q2_07 import CHEAP, EXACT, FIELD, FULL, GREY, INK, XTB, figure, num, page, spread, words


@figure("q2-07-order-changes", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Two columns of energies with a line for each of eleven shapes of alanine. On the left, by MMFF94, shapes 1 and 2 lie at 0.0 and 0.1 kJ/mol, shapes 3 to 8 between 16.7 and 27.0, and 9 to 11 between 41.7 and 58.0. On the right, by GFN2-xTB, shape 4 is the lowest one, shapes 1 and 2 lie at 10.3 and 12.6, and the lines of 1, 2 and 4 cross. Shape 6 ends at the place of 4, and 11 at the place of 10.")
def order(c):
    page(c, FULL, 3.5)
    y0, k, xl, xr = 0.55, 0.121, 4.3, 9.2
    for x, name, col in ((xl, "MMFF94", FIELD), (xr, "GFN2-xTB", XTB)):
        c.segment((x, y0 - 0.15), (x, y0 + 60 * k), color=GREY, width=0.8)
        words(c, x, 8.35, name, color=col)
    left = spread([y0 + k * CHEAP[s][0] for s in range(1, 12)], 0.4)
    lift = 0.2 - min(left)
    left = [v + max(0.0, lift) if s < 3 else v for s, v in enumerate(left, 1)]
    ends = {}
    for s in range(1, 12):
        a, b = (xl, y0 + k * CHEAP[s][0]), (xr, y0 + k * CHEAP[s][1])
        col, width = {1: (FIELD, 2.0), 2: (FIELD, 2.0), 4: (EXACT, 2.4)}.get(s, (GREY, 0.8))
        c.segment(a, b, color=col, width=width)
        c.segment(a, (xl - 0.4, left[s - 1]), color=col, width=0.6)
        words(c, xl - 0.5, left[s - 1], f"shape {s}: {num(CHEAP[s][0])}", pos="left", gap=0, color=INK if s in (1, 2, 4) else GREY)
        ends.setdefault(round(CHEAP[s][1], 1), []).append(s)
    es = sorted(ends)
    for e, y in zip(es, spread([y0 + k * e for e in es], 0.4)):
        hot = any(s in (1, 2, 4) for s in ends[e])
        c.segment((xr, y0 + k * e), (xr + 0.4, y), color=GREY, width=0.6)
        words(c, xr + 0.5, y, f"{num(e)}: " + " and ".join(str(s) for s in ends[e]), pos="right", gap=0, color=INK if hot else GREY)
    words(c, 13.36, 8.35, "kJ/mol", pos="left", gap=0, color=GREY)
