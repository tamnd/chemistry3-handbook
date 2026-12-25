"""O3, Chapter 5, fig:hid-check-read. Seven points with bars, to read a ceiling and a half point from."""

from _o3_05 import bend, graph, model, page

from chb.figlib import FULL, figure


@figure("o3-05-check-read-the-bend", size=(FULL, 2.2), kind="graph",
        alt="Seven points with error bars that rise and bend. The highest one is near 1.05 per second at 0.20 mol per litre.")
def views(c):
    page(c, FULL, 2.2)
    f = graph(c, (1.5, 1.3, 11.0, 4.6), (0, 0.21), (0, 1.4), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$",
              (0, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18, 0.21), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4),
              ["0", "0.03", "0.06", "0.09", "0.12", "0.15", "0.18", "0.21"], ["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2", "1.4"])
    bs = (0.006, 0.015, 0.03, 0.06, 0.10, 0.15, 0.20)
    off = (0.01, -0.012, 0.008, -0.015, 0.02, -0.02, 0.012)
    f.errorbars(bs, [bend(b, 1.2, 1 / 0.030) + d for b, d in zip(bs, off, strict=True)], yerr=0.04)
    model(c, 13.3, 0.25)
