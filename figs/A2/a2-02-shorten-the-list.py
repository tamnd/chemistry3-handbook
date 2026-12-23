"""A2, Chapter 2, fig:mas-shorten. Thirteen formulas and two sieves: a whole D, and the peak at 167."""

from _a2_02 import FULL, GREY, OUT, RIGHT, STRUT, figure, formulas, hook, page, pattern, tex, tint, unsaturation

AT = 166.0623


@figure("a2-02-shorten-the-list", size=(FULL, 3.55), aspect="auto", kind="story",
        alt="Three columns. Left: thirteen formulas. In the middle, after the sieve whole D, eight are left with the computed height "
            "of the peak at 167 beside each, and five are grey with a line through them. Right, after the sieve 8.5 to 11.5 percent, "
            "two are left: C9H10O3 with 10.0 and C8H10N2O2 with 9.6.")
def shorten(c):
    page(c, FULL, 3.55)
    rows = sorted((f for m, f in formulas(166) if abs(m - AT) / AT <= 1e-4), key=lambda f: (unsaturation(f) % 1 != 0, -pattern(f)[167]))
    heads = (("the net of 100 ppm", 2.1), ("sieve 1: is $D$ whole?", 6.7), ("sieve 2: 8.5 to 11.5\\,\\%?", 11.2))
    for words, x in heads:
        c.text((x, 8.68), STRUT + words)
    for x in (4.3, 9.1):
        c.segment((x, 0.1), (x, 8.9), color=GREY, width=0.5)
    n = 0
    for j, f in enumerate(rows):
        y, d, h = 7.98 - 0.63 * j, unsaturation(f), pattern(f)[167]
        whole, fits = d == int(d), 8.5 <= h <= 11.5
        c.text((1.2, y), STRUT + tex(f), pos="right", gap=0)
        c.text((4.75, y), STRUT + f"$D$ = {d:g}", pos="right", gap=0, color="ink" if whole else OUT)
        c.text((6.55, y), STRUT + tex(f), pos="right", gap=0, color="ink" if whole else OUT)
        if not whole:
            c.segment((4.65, y), (8.5, y), color=OUT, width=1.1)
            continue
        c.text((9.5, y), STRUT + f"{h:.1f}\\,\\%", pos="right", gap=0, color="ink" if fits else OUT)
        c.text((10.95, y), STRUT + tex(f), pos="right", gap=0, color="ink" if fits else OUT)
        if fits:
            n += 1
            hook(c, 13.0, y, 0.17)
        else:
            c.segment((9.4, y), (12.65, y), color=OUT, width=1.1)
    c.text((11.2, 1.55), STRUT + f"{n} stay on the list", color=RIGHT)
