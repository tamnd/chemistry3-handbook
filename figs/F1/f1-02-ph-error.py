"""F1, Chapter 2, fig:lgs-ph-error. The same uncertainty of 0.10 in pH at 3.2 and at 4.2, on the axis of the concentration."""

from _f1_02 import BLUE, GREEN, RED

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("f1-02-ph-error", size=(FULL, 2.9), kind="graph",
        alt="The concentration of hydrogen ions falls steeply with the pH. A band from pH 3.1 to 3.3 becomes a tall band from 0.50 to "
            "0.79 millimole per litre. A band of the same width from pH 4.1 to 4.3 becomes a thin band from 0.050 to 0.079.")
def ph_error(c):
    f = ph.Frame(c, (3, 5), (0, 1.0), box=(0, 0, 16.5, 9.4))
    f.axes(r"\mathrm{pH}", r"[\mathrm{H}^+]", "", r"\mathrm{mmol/L}", xticks=(3, 3.5, 4, 4.5, 5), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.4)

    def conc(p):
        return 1000 * 10 ** -p

    for mid, colour in ((3.2, RED), (4.2, BLUE)):
        a, b = mid - 0.1, mid + 0.1
        top, low = conc(a), conc(b)
        assert round(top / low, 3) == round(10 ** 0.2, 3)
        c.polygon([f(3, top), *f.fn(conc, a, b, n=30), f(b, 0), f(a, 0), f(a, low), f(3, low)], fill=tint(colour, 0.72), color="none", width=0, layer=0)
        c.points([f(mid, conc(mid))], color=colour, r=3)
    c.curve(f.fn(conc, 3, 5, n=200), color=GREEN, width=1.8)
    c.text(f(3.36, 0.66), "from 0.50 to 0.79", pos="right", color=RED, gap=0)
    c.text(f(4.33, 0.13), "from 0.050 to 0.079", pos="right", color=BLUE, gap=0)
    assert [round(conc(p), 3) for p in (3.1, 3.3, 4.1, 4.3)] == [0.794, 0.501, 0.079, 0.050]
