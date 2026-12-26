"""P6, Chapter 10, fig:vir-misfit. The well less the table at nine temperatures."""

from _p6_10 import ENERGY, FULL, NINE, SMALL, graph, page, rect, well, words

from chb.figlib import figure


@figure("p6-10-misfit-of-the-well", size=(FULL, 2.4), kind="graph",
        alt="Nine bars. The first seven are between minus 0.23 and plus 0.29 cubic centimetres per mole. The last two, at 600 "
            "and 700 kelvin, rise to 0.68 and 1.07.")
def fig(c):
    page(c, FULL, 2.4)
    f = graph(c, (1.6, 1.35, 12.9, 5.1), (0, 9), (-0.5, 1.25), (), (-0.5, 0, 0.5, 1.0), "temperature / K", "well less table / (cm³/mol)")
    c.segment(f(0, 0), f(9, 0), width=0.9)
    miss = [well(t) - b for t, b in NINE]
    assert [round(m, 1) for m in miss] == [0.1, 0.1, -0.1, -0.2, -0.2, 0, 0.3, 0.7, 1.1]
    for i, ((t, _), m) in enumerate(zip(NINE, miss)):
        (x0, y0), (x1, y1) = f(i + 0.25, 0), f(i + 0.75, m)
        rect(c, x0, min(y0, y1), x1, max(y0, y1), color=ENERGY, fill=ENERGY, k=0.5 if m > 0 else 0.8)
        words(c, (x0 + x1) / 2, y1 + (0.27 if m > 0 else -0.27), f"{m:.1f}".replace("-0.0", "0.0").replace("-", "−"), size=SMALL)
        words(c, (x0 + x1) / 2, 1.08, f"{t:g}", size=SMALL, tick=True)
