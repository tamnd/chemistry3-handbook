"""E3, Chapter 11, fig:hur-map. Five foods and five corners on a map of water activity and pH. It is the static twin of map-of-food."""

from _e3_11 import ACID, BACK, COLD, FULL, GREY, HEAT, INK, LIMITS, LIVE, SUGAR, dot, figure, graph, page, tint, words

COLORS = {"S. aureus": SUGAR, "Listeria": COLD, "C. botulinum": HEAT, "Salmonella": LIVE, "Campylobacter": ACID}


@figure("e3-11-map-of-food", size=(FULL, 3.5), aspect="auto", kind="phase-map",
        alt="A map with the water activity to the right, from 0.50 to 0.62 and from 0.80 to 1, and the pH upwards from 2 to 8. Dots: honey "
            "at 0.53 to 0.60 and pH 3.9, jam at 0.86 and about 3, a salami at 0.88 and 5.2, curd at 0.98 and 5.7, milk near 0.99 and 6.8. "
            "Five corners with a number: 1 Staphylococcus aureus at 0.83 and 4.0, 2 Listeria at 0.92 and 4.4, 3 Clostridium botulinum at "
            "0.935 and 4.6, 4 Salmonella at 0.94 and 3.7, 5 Campylobacter at 0.987 and 4.9.")
def food_map(c):
    page(c, FULL, 3.5)
    y0, y1 = 2.25, 7.9
    left = graph(c, (0.5, 0.62), (2, 8), (1.0, y0, 2.9, y1), [0.5, 0.6], [2, 3, 4, 5, 6, 7, 8], "", "pH")
    f = graph(c, (0.8, 1.0), (2, 8), (3.4, y0, 13.0, y1), [0.8, 0.85, 0.9, 0.95, 1.0], [2, 3, 4, 5, 6, 7, 8], "water activity", "", yl=[""] * 7)
    for s in (0, 0.14):
        c.segment((3.05 + s, y0 - 0.15), (3.15 + s, y0 + 0.15), color=INK, width=1.0)
    p, q = left.P((0.53, 3.9)), left.P((0.6, 3.9))
    c.segment(p, q, color=INK, width=4.0)
    words(c, (p[0] + q[0]) / 2, p[1] + 0.32, "honey")
    for k, (n, color) in enumerate(COLORS.items()):
        a, b = LIMITS[n][:2]
        c.polygon([f.P((a, b)), f.P((1.0, b)), f.P((1.0, 8)), f.P((a, 8))], fill=tint(color, 0.94), color=None, layer=BACK)
        c.path([f.P((a, 8)), f.P((a, b)), f.P((1.0, b))], color=color, width=1.4)
        x, y = f.P((a, b))
        dx, dy = ((-0.22, -0.2), (-0.24, -0.05), (0.24, 0.24), (-0.22, -0.2), (-0.24, 0.0))[k]
        c.circle((x + dx, y + dy), 0.17, fill=color, color=color)
        words(c, x + dx, y + dy, rf"\textbf{{{k + 1}}}", color="white", size="footnotesize")
        u, v = ((0.9, 0.9), (4.3, 0.9), (8.3, 0.9), (0.9, 0.35), (4.3, 0.35))[k]
        c.circle((u, v), 0.17, fill=color, color=color)
        words(c, u, v, rf"\textbf{{{k + 1}}}", color="white", size="footnotesize")
        full = {"S. aureus": "Staph. aureus", "C. botulinum": "Clostridium botulinum"}.get(n, n)
        words(c, u + 0.28, v, rf"\textit{{{full}}}", pos="right", color=color)
    lo, hi = f.P((0.86, 2.9)), f.P((0.86, 3.5))
    c.segment(lo, hi, color=INK, width=4.0)
    words(c, lo[0] - 0.2, (lo[1] + hi[1]) / 2, "jam", pos="left")
    for x, y, name, dx, dy, pos in ((0.881, 5.17, "salami", -0.2, 0.0, "left"), (0.98, 5.72, "curd", -0.2, 0.0, "left"), (0.99, 6.8, "milk", -0.2, 0.0, "left")):
        dot(c, f.P((x, y)), r=0.11)
        u, v = f.P((x, y))
        words(c, u + dx, v + dy, name, pos=pos)
    words(c, 8.3, 0.35, "right of a corner and further up it can grow", pos="right", color=GREY, size="footnotesize")
