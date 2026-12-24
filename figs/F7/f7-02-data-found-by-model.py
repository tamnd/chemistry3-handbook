"""F7, Chapter 2, fig:knd-data-model. What 17 students found in 42 cases, by kind of element. The counts are those of markut2023."""

from _f7 import page

from chb.figlib import FULL, figure, tint

ROWS = [("main axis", (113, 6, 0, 0)), ("axes across", (54, 21, 8, 19)), ("centre", (45, 14, 3, 6)), ("mirror across", (56, 5, 2, 5)), ("mirrors along", (87, 19, 3, 10)), ("improper axis", (41, 28, 6, 27))]
FILL = [("from the drawing", "accent"), ("with the model", tint("accent", 0.55)), ("after a question", tint("accent", 0.2)), ("not found", "white")]


@figure("f7-02-data-found-by-model", size=(FULL, 2.8), kind="graph",
        alt="Six bars of equal length, each divided into four parts in percent. Main axis: 95 from the drawing, 5 with the model. Axes across: 53, 21, 8 and 19 not found. Centre: 66, 21, 4, 9. Mirror across: 82, 7, 3, 7. Mirrors along: 73, 16, 3, 8. Improper axis: 40, 27, 6, 26 percent.")
def bars(c):
    page(c, FULL, 2.8)
    assert [sum(r[k] for _, r in ROWS) for k in range(4)] == [396, 93, 22, 67]
    x0, w = 2.9, 10.2
    for j, (words, parts) in enumerate(ROWS):
        y, total, x = 5.35 - 0.8 * j, sum(parts), x0
        c.text((x0 - 0.2, y), words, pos="left", gap=0, size="footnotesize")
        for k, n in enumerate(parts):
            d = w * n / total
            if n:
                c.path([(x, y - 0.27), (x + d, y - 0.27), (x + d, y + 0.27), (x, y + 0.27)], closed=True, color="ink", width=0.8, fill=FILL[k][1])
                if d > 0.5:
                    c.label((x + d / 2, y), f"{100 * n / total:.0f}", pos="center", tick=True, color="white" if k == 0 else "ink")
            x += d
    for x, (words, fill) in zip((0.6, 4.2, 7.55, 10.95), FILL, strict=True):
        c.path([(x, 6.35), (x + 0.32, 6.35), (x + 0.32, 6.67), (x, 6.67)], closed=True, color="ink", width=0.8, fill=fill)
        c.text((x + 0.42, 6.5), words, pos="right", gap=0, size="footnotesize")
    for p in (0, 25, 50, 75, 100):
        c.segment((x0 + w * p / 100, 1.0), (x0 + w * p / 100, 0.88), width=0.9)
        c.label((x0 + w * p / 100, 0.62), rf"{p}\,\%", pos="center", tick=True)
    c.segment((x0, 1.0), (x0 + w, 1.0), width=0.9)
    c.text((x0 - 0.55, 0.62), "of all cases", pos="left", gap=0, size="footnotesize")
