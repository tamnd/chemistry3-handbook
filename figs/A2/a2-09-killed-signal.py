"""A2, Chapter 9, fig:exh-killed. Two methylphenylmethanols: one from its list and one as measured, with the place of the radio waves."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, WRONG, Sheet, figure, page, printed, shifts, table, trace

WAVES = next(float(r["place_ppm"]) for r in table("program") if int(r["record"][-6:]) == 540)
assert abs(WAVES - 4.64) < 0.005


@figure("a2-09-killed-signal", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Two proton spectra from 8 to 1 ppm. Above, record 520 drawn from its list: the ring near 7.2, a CH2 at 4.63 and a CH3 at 2.35. Below, record 540 as "
            "measured: the ring, a CH3 at 2.36 and a low hill of OH near 1.85. At 4.66 the curve is flat inside a dashed box, and an arrow marks radio waves at 4.64.")
def killed(c):
    page(c, FULL, 3.5)
    s = Sheet(c, (0.3, WIDE - 0.3, 5.0, 8.2), 8, 1, "proton", (), "", mark=False)
    printed(c, s, [(at, n, (), None, None) for at, n in shifts(520)], mhz=500, top=0.62, width=6)
    s.name(4.633, 0.5, r"CH$_2$", colour=PROTON)
    s.name(2.348, 0.66, r"CH$_3$", colour=PROTON)
    s.name(7.2, 0.5, "ring", colour=PROTON)
    c.text((s.x(4.5), 8.4), STRUT + "(4-methylphenyl)methanol, record 520, drawn from its list", color="mutedtext")
    s = Sheet(c, (0.3, WIDE - 0.3, 1.15, 4.35), 8, 1, "proton", range(1, 9), AXIS, mark=False)
    trace(c, s, 540, cut=0.45, top=0.62, width=1.0)
    s.name(2.36, 0.66, r"CH$_3$", colour=PROTON)
    s.name(7.15, 0.38, "ring", colour=PROTON)
    s.name(1.75, 0.1, "OH", colour=PROTON)
    c.rounded_rect(s.x(4.655) - 0.42, 1.25, s.x(4.655) + 0.42, 2.45, 0.1, color=WRONG, width=1.1, dash="dashed")
    c.text((s.x(4.655) + 0.6, 1.85), STRUT + r"no CH$_2$", color=WRONG, pos="right", gap=0)
    c.arrow((s.x(WAVES), 3.55), (s.x(WAVES), 2.6), color=GREY, width=1.4)
    c.text((s.x(WAVES), 3.8), STRUT + "radio waves", color=GREY)
    c.text((s.x(4.5), 4.45), STRUT + "(3-methylphenyl)methanol, record 540, as measured", color="mutedtext")
