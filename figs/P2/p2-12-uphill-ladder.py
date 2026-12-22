"""P2, Chapter 12, fig:cor-uphill-ladder. What water needs and what a source gives, for 2 mol of water."""

from _p2_12_push import E_WATER, ELECTRON, F

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph


@figure("p2-12-uphill-ladder", size=(WIDE, 2.7), kind="graph",
        alt="Three bars for the energy in kilojoules. The first is the least work that two moles of water need, 474. The "
            "second is the work of a source of 1.5 volts, 579, and the third the work of a source of 1.8 volts, 695. In "
            "the second and third bar the part above 474 is work that nobody gets back, 105 and 220.")
def bars(c):
    f = ph.Frame(c, (0, 3), (0, 800), box=(0, 0, 8.4, 4.6))
    need = 4 * F * E_WATER / 1000
    c.arrow((0, 0), (0, 5.0), width=0.9)
    c.segment((0, 0), (8.4, 0), width=0.9)
    for v in (0, 200, 400, 600, 800):
        y = f(0, v)[1]
        c.segment((-0.08, y), (0, y), width=0.8)
        c.text((-0.2, y), str(v), pos="left", gap=0, size="footnotesize")
    c.text((0, 5.3), "energy in kJ", pos="right", gap=0)
    for i, (volt, name) in enumerate(((E_WATER, "least: 1.23 V"), (1.5, "source: 1.5 V"), (1.8, "source: 1.8 V"))):
        x, work = 0.7 + 2.6 * i, 4 * F * volt / 1000
        y0, y1 = f(0, need)[1], f(0, work)[1]
        c.path([(x, 0), (x + 1.7, 0), (x + 1.7, y0), (x, y0)], closed=True, width=0.6, fill=tint(ELECTRON, 0.55), layer=BACK)
        if i:
            c.path([(x, y0), (x + 1.7, y0), (x + 1.7, y1), (x, y1)], closed=True, width=0.6, fill=tint("#C2571A", 0.55), layer=BACK)
            c.text((x + 0.85, (y0 + y1) / 2), f"{work - need:.0f} more", size="footnotesize")
        c.text((x + 0.85, y0 / 2), f"{need:.0f}")
        c.text((x + 0.85, -0.38), name)
    c.segment((0, f(0, need)[1]), (8.4, f(0, need)[1]), color="muted", width=0.6, dash="dashed")
