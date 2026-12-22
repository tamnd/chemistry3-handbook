"""P2, Chapter 11, fig:ele-bower-cell. The cell of 1954 as a drawing: two electrodes in one acid, and no bridge."""

from _p2_11 import glass, liquid, plate

from chb.figlib import BACK, WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

X0, X1, HIGH, TOP = 0.0, 5.0, 2.5, 4.9


@figure("p2-11-bower-cell", size=(WIDE, 3.3), kind="apparatus",
        alt="One vessel with hydrochloric acid. On the left a glass tube brings hydrogen to a sheet of platinum. On the "
            "right a silver wire with a grey coat of silver chloride stands in the same acid. A voltmeter joins the two, "
            "and there is no salt bridge.")
def bower_cell(c):
    liquid(c, X0, 0, X1, HIGH, "muted", 0.93)
    glass(c, X0, 0, X1, HIGH + 0.55)
    # hydrogen at platinum
    x0, x1 = X0 + 0.5, X0 + 1.8
    c.path([(x0, 0.45), (x0, 3.75), (x1, 3.75), (x1, 0.45)], color=None, fill="white", layer=BACK)
    c.path([(x0, 0.45), (x0, 3.75), (x1, 3.75), (x1, 0.45)], width=0.9)
    liquid(c, x0, 0.45, x1, 1.4, "muted", 0.93)
    m = (x0 + x1) / 2
    plate(c, m - 0.34, 0.75, m + 0.34, 2.0, "#8A8F98")
    c.segment((m, 2.0), (m, TOP), width=0.9)
    for y in (3.05, 3.35):
        c.segment((x0, y), (X0 - 1.0, y), width=0.9)
    c.arrow((X0 - 1.8, 3.2), (X0 - 0.5, 3.2), width=1.0)
    c.label((X0 - 1.45, 3.6), ch.tex("H2"), pos="center")
    for x, y, r in ((0.66, 0.62, 0.07), (0.7, 1.0, 0.09), (1.64, 0.8, 0.08), (1.98, 0.5, 0.07), (0.3, 0.6, 0.07),
                    (2.02, 1.15, 0.09), (1.96, 1.8, 0.1), (0.3, 1.5, 0.09), (0.32, 2.15, 0.1)):
        c.circle((X0 + x, y), r, width=0.5, fill="white")
    # silver with its chloride
    s = X1 - 1.1
    plate(c, s - 0.2, 0.55, s + 0.2, 2.0, "#9A8FA0", width=0.6)
    c.segment((s, 0.7), (s, TOP), width=1.6, color="#A9ADB3")
    # the meter
    mid = (m + s) / 2
    pl.wire(c, [(m, TOP), (mid - 0.75, TOP)])
    pl.wire(c, [(mid + 0.75, TOP), (s, TOP), (s, TOP - 0.3)])
    c.rounded_rect(mid - 0.75, TOP - 0.4, mid + 0.75, TOP + 0.4, 0.12, width=0.9, fill="white")
    c.text((mid, TOP), "$E$")
    c.text((m - 0.25, TOP - 0.35), "$-$", pos="center")
    c.text((s + 0.3, TOP - 0.35), "$+$", pos="center")
    for y, words, x in ((3.4, "silver", s), (1.3, "silver chloride", s + 0.2)):
        c.segment((X1 + 0.35, y), (x, y), color="muted", width=0.5)
        c.text((X1 + 0.45, y), words, pos="right", gap=0)
    c.segment((X0 - 0.35, 1.6), (m - 0.34, 1.6), color="muted", width=0.5)
    c.text((X0 - 0.45, 1.6), "platinum", pos="left", gap=0)
    c.text(((X0 + X1) / 2, -0.4), "hydrochloric acid, $m$ from 0.001 to 0.1 mol/kg")
