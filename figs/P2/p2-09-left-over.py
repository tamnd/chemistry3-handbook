"""P2, Chapter 9, fig:buf-left-over. Ammonia and hydrochloric acid in two glasses, in millimoles before and after the reaction."""

from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint

NH3, H3O, NH4 = "\\mathrm{NH_3}", "\\mathrm{H_3O^+}", "\\mathrm{NH_4^+}"
GLASSES = (("First glass: a buffer", 50 * 0.10, 30 * 0.10), ("Second glass: no buffer", 50 * 0.10, 50 * 0.10))
AFTER = [(n - h, h) for _, n, h in GLASSES]
assert [tuple(round(v, 3) for v in a) for a in AFTER] == [(2.0, 3.0), (0.0, 5.0)]
H = 0.62


def bars(c, x0, items):
    """Bars for amounts in mmol, each with its number and its name."""
    c.segment((x0, 0), (x0 + 1.55 * len(items) + 0.2, 0), width=0.9)
    for k, (name, n, col) in enumerate(items):
        x = x0 + 0.25 + 1.55 * k
        if n > 0.01:
            c.path([(x, 0), (x + 1.15, 0), (x + 1.15, H * n), (x, H * n)], closed=True, fill=tint(col, 0.45), color="ink", width=0.7)
        c.label((x + 0.57, H * n), f"{n:.1f}", pos="above", gap=2, tick=True)
        c.label((x + 0.57, 0), name, pos="below", gap=4, tick=True)


@figure("p2-09-left-over", size=(FULL, 1.8), kind="graph",
        alt="Two glasses with amounts in millimoles. In the first 5.0 of ammonia and 3.0 of oxonium become 2.0 of ammonia and 3.0 of "
            "ammonium. In the second 5.0 and 5.0 become no ammonia and 5.0 of ammonium.")
def left_over(c):
    for k, (name, n, h) in enumerate(GLASSES):
        x0 = 10.6 * k
        bars(c, x0, ((NH3, n, BASE), (H3O, h, ACID)))
        c.arrow((x0 + 3.75, 1.4), (x0 + 5.05, 1.4), width=1.1, color="accent")
        bars(c, x0 + 5.5, ((NH3, n - h, BASE), (NH4, h, "#9AA3AF")))
        c.text((x0 + 4.4, 5.1), name, pos="center")
    c.view(-0.2, 19.6, -0.9, 5.5)
