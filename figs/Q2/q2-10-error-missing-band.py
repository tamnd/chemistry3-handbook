"""Q2, Chapter 10, fig:irn-missing. The weak band of acetone near 3400 and the computed lines beside it."""

from _q2_10 import EXACT, FULL, HYBRID, MEASURED, Strip, films, lines, page, words

from chb.figlib import figure


@figure("q2-10-error-missing-band", size=(FULL, 2.6), kind="spectrum",
        alt="A strongly enlarged part of the curve of frozen acetone from 3500 to 2700 wavenumbers. A small clean band stands at 3400. The computed lines below "
            "stand only near 3000, and there is none at 3400.")
def fig(c):
    page(c, FULL, 2.6)
    got = [(w, v) for w, v in films("acetone") if 2700 <= w <= 3500]
    whole = max(v for _, v in films("acetone"))
    s = Strip(c, 0.8, 13.2, 3.0, 2.7, left=3500, right=2700, top=whole / 40)
    s.axis(ticks=(3400, 3200, 3000, 2800), labels=False, name="")
    s.draw(got, width=1.6)
    words(c, s.x(3400), 5.3, "3400", color=MEASURED)
    words(c, 0.9, 6.15, "measured, 40 times enlarged", pos="right")
    t = Strip(c, 0.8, 13.2, 1.3, 1.1, left=3500, right=2700, top=max(v for w, v in lines("acetone") if w > 2700))
    t.axis(ticks=(3400, 3200, 3000, 2800))
    t.sticks(lines("acetone"), factor=0.960, least=0.06)
    words(c, 0.9, 2.1, "computed", pos="right", color=HYBRID)
    words(c, s.x(3310), 1.75, "no line", color=EXACT)
