"""M1, Chapter 6, fig:gel-check-critical. Three mixtures before the reaction."""

from _m1_06 import GREY, MARK, ONE, TWO, go, page, panel, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-check-critical", size=(FULL, 2.0), kind="drawing",
        alt="Three panels. P: units with four equal arms. Q: units with three arms with filled ends and short partners with two open ends. R: units with six arms with filled ends and short partners with two open ends.")
def check_critical(c):
    page(c, FULL, 2.0)
    for k, n in enumerate((4, 3, 6)):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.13, 0.2, x + 2.13, 4.9)
        words(c, x - 1.85, 4.5, "PQR"[k])
        full = k > 0
        for (px, py), turn in zip([[(-1.0, 3.35), (0.85, 3.65), (-0.95, 1.35), (1.05, 1.55)], [(-1.0, 3.35), (0.85, 3.65)], [(0.0, 3.4)]][k], (20, 50, 75, 5)):
            p = (x + px, py)
            for q in range(n):
                e = go(p, turn + 360 * q / n, 0.55)
                c.segment(p, e, color="ink", width=1.1)
                c.circle(e, 0.085, fill=ONE if full else GREY, color=ONE if full else GREY, width=0.8, layer=MARK)
            unit(c, p, 0.12, "ink")
        if full:
            for px, py in [(-1.05, 1.95), (0.0, 1.35), (0.95, 0.85)]:
                c.segment((x + px - 0.35, py - 0.1), (x + px + 0.35, py + 0.1), color=TWO, width=2.6)
                for s in (-1, 1):
                    c.circle((x + px + 0.43 * s, py + 0.12 * s), 0.095, fill="white", color=TWO, width=1.2, layer=MARK)
