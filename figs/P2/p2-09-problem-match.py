"""P2, Chapter 9, fig:buf-problem-match. Three titration curves without names, and three boxes of particles."""

from _p2_09 import KA, partner, titrate

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

NH4 = 10 ** -9.2449                                    # bates1949
CURVES = (("1", (NH4,), "dotted"), ("2", (KA,), None), ("3", (), "dashed"))
assert [[round(titrate(v, ks), 2) for v in (0, 12.5, 25, 37.5)] for _, ks, _ in CURVES] == [
    [5.12, 9.24, 10.97, 12.30], [2.88, 4.76, 8.73, 12.30], [1.00, 1.48, 7.00, 12.30]], [
    [round(titrate(v, ks), 2) for v in (0, 12.5, 25, 37.5)] for _, ks, _ in CURVES]


@figure("p2-09-problem-match", size=(FULL, 3.1), kind="graph", aspect="auto", panels=2,
        alt="Left, three titration curves without names, each 25 mL of 0.10 mol/L with sodium hydroxide of the same strength. "
            "Curve 1 starts at 5.1, is flat near 9.2 and has hardly a jump. Curve 2 starts at 2.9, is flat near 4.8 and "
            "jumps at 25 mL. Curve 3 starts at 1.0, stays low and jumps at 25 mL by the most. Right, three boxes with six "
            "acid particles left. X: 6 molecules HA and 6 ions A-. Y: 6 oxonium ions and 12 chloride ions. Z: 6 "
            "ions HB+ and 6 molecules B.")
def problem_match(panels):
    c, d = panels
    pl.plot_frame(c, 0, 40, 0, 14, x="\\mathrm{mL}", y="\\mathrm{pH}", xticks=(0, 12.5, 25, 40),
                  xticklabels=("0", "12.5", "25", "40"), yticks=range(0, 15, 2))
    grid = [k / 5 for k in range(120)] + [24 + k / 50 for k in range(100)] + [26 + k / 5 for k in range(71)]
    for name, ks, dash in CURVES:
        c.curve([(v, titrate(v, ks)) for v in grid], color="accent" if dash is None else "ink", width=1.6,
                **({"dash": dash} if dash else {}))
        c.label((8, titrate(8, ks)), name, pos="above", tick=True, gap=4)
    for j, (name, kinds) in enumerate((("X", ("HA", "A-")), ("Y", ("H3O+", "Cl-")), ("Z", ("HB+", "B")))):
        y = 3.3 * (2 - j)
        d.path([(0, y), (6.6, y), (6.6, y + 2.7), (0, y + 2.7)], closed=True, width=0.8)
        d.text((-0.25, y + 1.35), name, pos="left", gap=2)
        rows = 3 if name == "Y" else 2                 # 6 H3O+ are left, and all of the 12 Cl- are still there
        drawn = [kinds[(n + n // 6) % rows != 0] for n in range(6 * rows)]
        assert [drawn.count(k) for k in kinds] == [6, 6 * rows - 6], drawn
        for n, kind in enumerate(drawn):
            at = (0.6 + 1.08 * (n % 6), y + (0.75 + 1.2 * (n // 6) if rows == 2 else 0.47 + 0.88 * (n // 6)))
            if kind in ("HA", "A-"):
                partner(d, at, kind, r=0.36)
            else:
                ball(d, at, kind)
    d.view(-1.4, 7.4, -0.2, 9.6)


def ball(c, at, kind, r=0.36):
    """The particles of the strong acid and of the ammonium ion."""
    x, y = at
    fill = {"H3O+": "#E9A27A", "Cl-": "#DDE1E7", "HB+": "#B9D3C2", "B": "#B9D3C2"}[kind]
    if kind == "HB+":
        c.circle((x + 0.92 * r, y + 0.42 * r), 0.52 * r, n=30, fill="#E9A27A", color="ink", width=0.7)
    c.circle((x, y), r, n=40, fill=fill, color="ink", width=0.7)
    if kind != "B":
        c.segment((x - 0.45 * r, y), (x + 0.45 * r, y), width=1.2)
    if kind in ("H3O+", "HB+"):
        c.segment((x, y - 0.45 * r), (x, y + 0.45 * r), width=1.2)
