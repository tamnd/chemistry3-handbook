"""Shared by the graphs of P2, Chapter 6, that show a line and its residuals: two panels with one horizontal axis."""

from chb.figlib import physics as pl

W, LOW, HIGH = 20.0, 3.6, 6.4                          # the width and the two edges between the panels


def panels(c, xr, yr, rr, top=16.4):
    """The panel of the data and, below it, the panel of the residuals, as two frames."""
    return pl.Frame(c, xr, yr, box=(0, HIGH, W, top)), pl.Frame(c, xr, rr, box=(0, 0, W, LOW))


def residuals(c, g, xs, rs, color, unit="", yerr=None, join=False, **kw):
    """The residuals in the lower panel `g`, with the line of zero. `kw` goes to the axes."""
    g.axes(over=(0.8, 0.5), y="", **kw)
    c.path([g(g.xr[0], 0), g(g.xr[1], 0)], color="ink", width=0.8)
    if join:
        c.curve(list(g.pts(xs, rs)), color=color, width=0.7, dash="dashed")
    g.errorbars(xs, rs, yerr=yerr, color=color, r=2.0)
    c.text(g(g.xr[0], g.yr[1]) + (0.1, 0.55), "residuals" + unit, pos="right", gap=4)
