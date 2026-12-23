"""A1, Chapter 2, fig:sep-check-door. Four samples with their analytes: rock salt, an eggshell, spinach and window glass."""

from _a1_02 import ANALYTE, W, box, lines, page, round_way

from chb.figlib import FULL, figure

H = 1.85


@figure("a1-02-check-choose-a-door", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four pictures. (a) Cubes of rock salt; the analyte is chloride. (b) A broken eggshell; the analyte is calcium. (c) A leaf of spinach; the analyte is iron. (d) A pane "
            "of window glass; the analyte is silicon.")
def samples(c):
    page(c, FULL, H)
    s = W / 4
    x = s / 2
    for u, v, k in ((-0.75, 2.0, 0.75), (0.1, 2.0, 0.6), (-0.35, 2.78, 0.62), (0.75, 2.0, 0.4)):
        box(c, x + u, v, x + u + k, v + k, fill="#F1F5F9", color="#475569", width=1.0)
        c.polygon([(x + u, v + k), (x + u + 0.18, v + k + 0.16), (x + u + k + 0.18, v + k + 0.16), (x + u + k, v + k)], fill="white", color="#475569", width=0.8)
        c.polygon([(x + u + k, v), (x + u + k + 0.18, v + 0.16), (x + u + k + 0.18, v + k + 0.16), (x + u + k, v + k)], fill="#DDE4EC", color="#475569", width=0.8)
    x += s
    c.polygon([*round_way([(x - 0.9, 3.0), (x - 0.75, 2.2), (x, 1.85), (x + 0.75, 2.2), (x + 0.9, 3.0)], 6)[:-6], (x + 0.55, 2.75), (x + 0.3, 3.15), (x, 2.7), (x - 0.3, 3.1), (x - 0.6, 2.75)],
              fill="#F6E3CF", color="#9A6B3F", width=1.2)
    x += s
    c.polygon(round_way([(x - 0.15, 2.0), (x - 0.75, 2.35), (x - 0.6, 3.2), (x, 4.1), (x + 0.6, 3.2), (x + 0.75, 2.35), (x + 0.15, 2.0)], 6), fill="#5E9A4B", color="#2F5A22", width=1.2)
    c.path([(x, 1.7), (x, 3.9)], color="#2F5A22", width=1.4)
    for v in (2.5, 2.95, 3.4):
        for t in (-1, 1):
            c.segment((x, v), (x + 0.42 * t, v + 0.3), color="#2F5A22", width=0.8)
    x += s
    c.polygon([(x - 0.95, 1.95), (x + 0.6, 1.95), (x + 0.95, 2.3), (x + 0.95, 4.0), (x - 0.6, 4.0), (x - 0.95, 3.65)], fill="#E0F0F4", color="#5B8A96", width=1.1)
    for u in (-0.45, -0.1):
        c.segment((x + u, 2.4), (x + u + 0.6, 3.5), color="white", width=2.0)
    for i, (t, a) in enumerate((("rock salt", "chloride"), ("eggshell", "calcium"), ("spinach", "iron"), ("window glass", "silicon"))):
        lines(c, (i + 0.5) * s, 1.2, (f"({'abcd'[i]}) {t}",))
        lines(c, (i + 0.5) * s, 0.6, (f"analyte: {a}",), color=ANALYTE)
