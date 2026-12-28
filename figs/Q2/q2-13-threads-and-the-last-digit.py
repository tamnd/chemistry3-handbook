"""Q2, Chapter 13, fig:aga-threads. The same run with one, two and four threads: the digits that agree and the ones that do not."""
from _q2_13 import BAD, FULL, HYBRID, INK, STRUT, figure, file, lines, moves, page, tint

RUNS = [(int(r["threads"]), r["energy_Eh"]) for r in moves(what="threads")]
same = next(i for i in range(40) if len({e[:i + 1] for _, e in RUNS}) > 1)
print("equal decimals", same - RUNS[0][1].index(".") - 1, RUNS)


@figure("q2-13-threads-and-the-last-digit", size=(FULL, 1.9), kind="drawing", alt="TODO")
def chart(c):
    page(c, FULL, 1.9)
    file(c, 0.4, 0.15, 13.0, 4.65, color=INK)
    lines(c, 0.8, 4.2, "threads", pos="right", color="muted")
    lines(c, 9.6, 4.2, "energy, hartree", pos="left", color="muted")
    for k, (n, e) in enumerate(RUNS):
        y = 3.4 - 0.85 * k
        lines(c, 1.4, y, str(n))
        for i, ch in enumerate(e.replace("-", "−")):
            x = 3.6 + 0.36 * i
            if i >= same:
                c.path([(x - 0.17, y - 0.3), (x + 0.17, y - 0.3), (x + 0.17, y + 0.3), (x - 0.17, y + 0.3)], closed=True, color=tint(BAD, 0.8), fill=tint(BAD, 0.8), width=0.5, layer=1)
            c.text((x, y), STRUT + r"\texttt{" + ch + "}", color=BAD if i >= same else INK)
        lines(c, 11.3, y, "the first run" if not k else "again" if k == 2 else "", color=HYBRID, size="footnotesize")
