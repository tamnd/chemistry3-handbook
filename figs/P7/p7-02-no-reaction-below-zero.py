"""P7, Chapter 2, fig:sit-no-reaction-below-zero. Zinc and lead on two rulers."""

from _p7 import STRUT, page
from _p7_02 import POTENTIAL, volts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W = 0.9 * FULL
ZN, PB = POTENTIAL["Zn"], POTENTIAL["Pb"]
assert round(PB - ZN, 3) == 0.635


@figure("p7-02-no-reaction-below-zero", size=(W, 2.5), kind="graph",
        alt="Two upright rulers. On the left one hydrogen is the zero, lead stands at -0.127 and zinc at -0.762. On the right one zinc is "
            "the zero and lead stands at +0.635. The distance between lead and zinc is 0.635 volts on both.")
def below(c):
    page(c, W, 2.5)

    def y(v):
        return 1.25 + 4.6 * (v + 0.85)

    for x, zero, words in ((3.0, 0.0, "zero at hydrogen"), (8.6, ZN, "zero at zinc")):
        c.segment((x, y(-0.85)), (x, y(0.1)), width=1.2)
        for v, name in ((PB, "lead"), (ZN, "zinc")):
            c.segment((x - 0.17, y(v)), (x + 0.17, y(v)), color="accent", width=2.0)
            c.text((x - 0.3, y(v)), STRUT + name, pos="left", gap=1)
            c.label((x + 0.25, y(v)), volts(v - zero), pos="right", color="accent", gap=1)
        if zero == 0.0:
            c.segment((x - 0.17, y(0)), (x + 0.17, y(0)), width=1.4)
            c.text((x - 0.3, y(0)), STRUT + "hydrogen", pos="left", gap=1)
            c.text((x + 0.25, y(0)), "0", pos="right", gap=1)
        c.text((x, 0.95), STRUT + words, pos="below", gap=0)
        ph.dimension(c, (x + 1.7, y(ZN)), (x + 1.7, y(PB)), None, offset=0.0, ext=False)
        c.text((x + 1.75, y((ZN + PB) / 2)), "0.635 V", pos="right", gap=1)
