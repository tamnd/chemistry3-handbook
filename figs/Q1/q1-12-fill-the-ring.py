"""Q1, Chapter 12, fig:huc-fill-the-ring. The sum of x over the electrons, for rings with 3 to 8 atoms (interactive/fill-the-ring)."""

from _q1_12 import FULL, GREY, SQUARE, STRUT, bar, fill, page, ring, solve

from chb.figlib import figure

BEST = {3: (2, 4.0), 4: (2, 4.0), 5: (6, 6.472), 6: (6, 8.0), 7: (6, 8.988), 8: (6, 9.657)}
WORDS = ("three", "four", "five", "six", "seven", "eight")


@figure("q1-12-fill-the-ring", size=(FULL, 3.4), kind="graph",
        alt="Six small bar charts, one for each ring from three to eight atoms. The bars give the sum of x for 0 electrons up to a full ring. For three atoms the "
            "highest bar is at 2 electrons, for five, six and seven atoms at 6. For four atoms the bars from 2 to 6 electrons have one height, and for eight atoms "
            "those from 6 to 10. The largest sums are 4, 4, 6.472, 8, 8.988 and 9.657.")
def rings(c):
    page(c, FULL, 3.4)
    for k, n in enumerate(range(3, 9)):
        x0, y0 = 0.75 + 4.45 * (k % 3), 4.95 if k < 3 else 0.85
        x = solve(n, ring(n))[0]
        e = [float(fill(x, m) @ x) for m in range(2 * n + 1)]
        top = max(e)
        first = next(m for m in range(2 * n + 1) if e[m] > top - 1e-9)
        assert (first, round(top, 3)) == (BEST[n][0], round(BEST[n][1], 3)), (n, first, top)
        w = 3.75 / 17
        for m, v in enumerate(e):
            if v > 1e-9:
                colour = SQUARE if v > top - 1e-9 else GREY
                bar(c, x0 + (m + 0.12) * w, y0, x0 + (m + 0.88) * w, y0 + 0.28 * v, colour, k=0.45 if colour == SQUARE else 0.75, width=0.6)
        c.segment((x0, y0), (x0 + 3.75, y0), color="ink", width=0.9)
        for m in range(0, 2 * n + 1, 2):
            c.label((x0 + (m + 0.5) * w, y0 - 0.22), str(m), pos="center", size="scriptsize", tick=True)
        c.text((x0, y0 + 3.28), STRUT + f"ring of {WORDS[n - 3]}", pos="right", gap=0)
        c.label((x0 + (first + (2.5 if n % 4 == 0 else 0.5)) * w, y0 + 0.28 * top), f"{top:.2f}".rstrip("0").rstrip("."), pos="above", gap=2, size="footnotesize", tick=True)
    c.text((6.9, 0.2), STRUT + "number of electrons", size="footnotesize")
