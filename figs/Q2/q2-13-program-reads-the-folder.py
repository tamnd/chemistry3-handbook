"""Q2, Chapter 13, fig:aga-reads-folder. What the program prints for the good folder and for the broken one."""
from _q2_13 import BAD, FULL, GOOD, card, figure, lines, page, tint, tt

GOODS = (("first-page.txt", "ok"), ("input.txt", "ok"), ("raw/seed-1.txt", "ok"), ("raw/seed-2.txt", "ok"), ("raw/seed-3.txt", "ok"), ("table.txt", "ok"), ("versions.txt", "ok"), ("seed?", "1 2 3"), ("version?", "go1.27.5"), ("table again?", "the same"), ("", "0 holes"))
BROKEN = (("first-page.txt", "ok"), ("input.txt", "ok"), ("raw/seed-1.txt", "changed"), ("raw/seed-2.txt", "ok"), ("raw/seed-3.txt", "ok"), ("raw/seed-4.txt", "not in the list"), ("table.txt", "ok"), ("versions.txt", "missing"), ("seed?", "NOT FOUND"), ("version?", "NOT FOUND"), ("table again?", "ANOTHER ONE"), ("", "6 holes"))


@figure("q2-13-program-reads-the-folder", size=(FULL, 3.2), kind="drawing",
        alt="Two cards with the output of the program. Left, the good folder: seven files are ok, seed and version are found, the table is the same, 0 holes. Right, the broken folder: raw/seed-1.txt changed, raw/seed-4.txt not in the list, versions.txt missing, seed not found, version not found, another table, 6 holes.")
def chart(c):
    page(c, FULL, 3.2)
    for x0, body, col, head in ((0.1, GOODS, GOOD, "the folder on the first day"), (6.83, BROKEN, BAD, "the folder a year later")):
        lines(c, x0 + 3.26, 7.8, head, color=col)
        card(c, x0, 0.1, x0 + 6.53, 7.4, color=col, fill=tint(col, 0.96))
        for k, (a, b) in enumerate(body):
            y = 7.0 - 0.59 * k
            bad = b not in ("ok", "1 2 3", "go1.27.5", "the same", "0 holes")
            lines(c, x0 + 0.25, y, tt(a), pos="right", size="footnotesize")
            lines(c, x0 + 3.55, y, tt(b), pos="right", size="footnotesize", color=BAD if bad else GOOD if b == "0 holes" else "ink")
