"""A2, Chapter 8, fig:cpl-lab-coins. The sheet of the lab: 60 throws of two coins and 60 throws of six. The throws are invented."""

from _a2_08 import FULL, GREY, PROTON, STRUT, figure, page, row, tint

SQ = 0.215
SHEETS = ((0.4, 4.6, 5, (17, 28, 15), "two coins"), (5.6, 13.1, 5, (1, 4, 16, 18, 13, 7, 1), "six coins"))
assert all(sum(s[3]) == 60 and len(s[3]) == len(row(len(s[3]) - 1)) for s in SHEETS)


@figure("a2-08-lab-coins-comb", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Two pieces of squared paper. With two coins the columns over 0, 1 and 2 heads have 17, 28 and 15 squares. With six coins the columns over 0 to 6 heads have 1, 4, 16, 18, 13, 7 and "
            "1 squares.")
def coins(c):
    page(c, FULL, 3.2)
    y0 = 1.2
    for left, right, pitch, counts, words in SHEETS:
        n = round((right - left) / SQ)
        for i in range(n + 1):
            c.segment((left + i * SQ, y0), (left + i * SQ, y0 + 30 * SQ), color=GREY, width=0.2)
        for i in range(31):
            c.segment((left, y0 + i * SQ), (left + n * SQ, y0 + i * SQ), color=GREY, width=1.0 if i == 0 else 0.2)
        first = left + ((n - (len(counts) - 1) * pitch) // 2) * SQ
        for k, m in enumerate(counts):
            x = first + k * pitch * SQ
            for i in range(m):
                c.polygon([(x, y0 + i * SQ), (x + SQ, y0 + i * SQ), (x + SQ, y0 + (i + 1) * SQ), (x, y0 + (i + 1) * SQ)], color=PROTON, fill=tint(PROTON, 0.55), width=0.7)
            c.text((x + SQ / 2, y0 + m * SQ + 0.22), STRUT + str(m), color=PROTON, size="small")
            c.text((x + SQ / 2, y0 - 0.25), STRUT + str(k))
        c.text(((left + right) / 2, 0.4), STRUT + f"heads with {words}")
