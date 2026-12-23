"""S13, Chapter 11, fig:fam-foretell-the-next-one. The melting points go on to a sixth member."""

from _s13 import page
from _s13_11 import ALKALI, SOFT, card

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

M = [card(s).melting for s in ALKALI]
STEPS = [a - b for a, b in zip(M, M[1:], strict=False)]
assert [f"{v:.1f}" for v in STEPS] == ["82.7", "34.1", "24.4", "10.8"]
LOW, HIGH = M[-1] - STEPS[-1], M[-1]
assert (round(LOW), round(HIGH)) == (18, 29)


@figure("s13-11-foretell-the-next-one", size=(WIDE, 3.0), panels=1, kind="graph",
        alt="The melting points of lithium, sodium, potassium, rubidium and caesium as five points that fall in steps of 82.7, 34.1, 24.4 and 10.8 degrees. At the sixth place, francium, "
            "there is no point but a bar from 18 to 29 degrees Celsius with a question mark.")
def foretell(c):
    page(c, WIDE, 3.0)
    f = ph.Frame(c, (0.4, 6.7), (0, 200), box=(1.4, 0.9, 9.4, 6.6))
    f.axes("", r"\text{melts at}", "", r"\mathrm{^\circ C}", xticks=range(1, 7), xticklabels=[rf"\mathrm{{{s}}}" for s in (*ALKALI, "Fr")], yticks=range(0, 201, 50))
    f.curve((range(1, 6), M), color=SOFT, width=0.9, dash="dotted")
    for k, v in enumerate(M, 1):
        c.point(f(k, v), color=SOFT, r=2.8)
        c.label(f(k, v), f"{v:.1f}", pos="above right" if k < 5 else "above", size="footnotesize", gap=3, tick=True)
    for k, s in enumerate(STEPS, 1):
        if k < 4:
            c.text(f(k + 0.5, (M[k - 1] + M[k]) / 2 - 4), f"{s:.1f} less", pos="below left", size="footnotesize", gap=2, color="mutedtext")
    x = f(6, 0)[0]
    c.path([(x - 0.2, f(6, LOW)[1]), (x + 0.2, f(6, LOW)[1]), (x + 0.2, f(6, HIGH)[1]), (x - 0.2, f(6, HIGH)[1])], closed=True, color=SOFT, width=1.0, fill="white")
    c.label((x, f(6, HIGH)[1]), "?", pos="above", gap=3)
