"""P2, Chapter 6, fig:fas-what-the-gauge-shows. The gauge shows one pressure; the equation splits it into its parts."""

from _p2_06 import N2O5, NO2, O2, PI_26, _run26

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

_rows = {t: (p, x) for t, p, x in zip(_run26["t_min"], _run26["P_mmHg"], _run26["p_mmHg"], strict=True)}
END = _run26["P_mmHg"][-1]


def parts(t):
    """The pressures of N2O5, of O2 and of NO2 with N2O4 at a time of run 26, in mmHg. None is the end."""
    total, gone = (PI_26, 0.0) if t == 0 else (END, PI_26) if t is None else _rows[t]
    return total, PI_26 - gone, gone / 2, total - (PI_26 - gone) - gone / 2     # 2 N2O5 -> 4 NO2 + O2


@figure("p2-06-what-the-gauge-shows", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Four stacked bars for run 26: at the start 331 mmHg, all of it N2O5; at 8 minutes 525; at 18 minutes 616; "
            "at the end 674, with no N2O5. In each bar the part of N2O5 shrinks, and the parts of oxygen and of NO2 "
            "with N2O4 grow.")
def what_the_gauge_shows(c):
    pl.plot_frame(c, 0, 5.3, 0, 700, x="", y="P", yunit="mmHg", xticks=(), yticks=range(0, 701, 100))
    for i, t in enumerate((0, 8, 18, None)):
        x, y = 0.35 + 1.1 * i, 0.0
        total, *split = parts(t)
        assert abs(sum(split) - total) < 1e-9 and min(split) >= 0
        for value, colour in zip(split, (N2O5, O2, NO2), strict=True):
            if value:
                c.path([(x, y), (x + 0.75, y), (x + 0.75, y + value), (x, y + value)], color="white", fill=colour,
                       closed=True, width=0.8)
                c.label((x + 0.375, y + value / 2), f"{value:.0f}", pos="center", color="white")
            y += value
        c.label((x + 0.375, total), rf"\mathbf{{{total:.0f}}}", pos="above", gap=3)
        c.text((x + 0.375, 0), "start" if t == 0 else "end" if t is None else f"{t} min", pos="below", gap=4)
    c.label((4.4, 50), r"\mathrm{O_2}", pos="right", color=O2, gap=5)
    c.label((4.4, 476), r"\mathrm{NO_2}", pos="right", color=NO2, gap=5)
    c.text((4.4, 426), r"and N$_2$O$_4$", pos="right", color=NO2, gap=5)
    c.label((0.725, 400), r"\mathrm{N_2O_5}", pos="above", color=N2O5, gap=5)
