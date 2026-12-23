"""P3, Chapter 2, fig:acc-cv-cp. The two heat capacities of four substances at 25 °C and 1 bar (nistfluid2026)."""

from _p3 import HEAT, STRUT, WORK, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.6
ROWS = (("helium", 12.5, 20.8), ("nitrogen", 20.8, 29.2), ("carbon dioxide", 28.9, 37.4), ("liquid water", 74.5, 75.3))


@figure("p3-02-cv-cp-bars", size=(W, H), kind="graph",
        alt="Bars for four substances, in joules for one mole and one kelvin: at fixed volume and at fixed pressure. Helium 12.5 and 20.8. Nitrogen 20.8 and 29.2. Carbon dioxide 28.9 and 37.4. Liquid water 74.5 and 75.3. For the three "
            "gases the extra part has the same height, 8.3 to 8.5. For the liquid it is very thin.")
def cv_cp(c):
    page(c, W, H)
    f = ph.Frame(c, (0, 4), (0, 80), box=(1.3, 1.0, 9.7, 6.0))
    for t in (0, 20, 40, 60, 80):
        c.segment(f(0, t), f(4, t), color="light" if t else "ink", width=0.5 if t else 1.0, layer=0)
        c.text((1.15, f(0, t)[1]), STRUT + str(t), pos="left", gap=0)
    c.text((0.3, 6.35), "J/(mol K)", pos="right", gap=0, color="mutedtext")
    for k, (name, cv, cp) in enumerate(ROWS):
        a, b = f(k + 0.27, 0)[0], f(k + 0.73, 0)[0]
        z0, z1, z2 = f(0, 0)[1], f(0, cv)[1], f(0, cp)[1]
        c.polygon([(a, z0), (b, z0), (b, z1), (a, z1)], fill=tint(HEAT, 0.35), color=HEAT, width=0.8)
        c.polygon([(a, z1), (b, z1), (b, z2), (a, z2)], fill=tint(WORK, 0.75), color=WORK, width=0.8)
        c.text(((a + b) / 2, 0.65), STRUT + name)
        c.text((b + 0.08, (z1 + z2) / 2 + (0.12 if cp > 70 else 0)), STRUT + (f"+{cp - cv:.1f}"), pos="right", gap=0, color=WORK)
        c.text(((a + b) / 2, (z0 + z1) / 2), STRUT + f"{cv:.1f}", color="white" if cv > 15 else "ink")
    c.polygon([(10.2, 4.9), (10.6, 4.9), (10.6, 5.3), (10.2, 5.3)], fill=tint(WORK, 0.75), color=WORK, width=0.8)
    c.text((10.75, 5.1), STRUT + "for the piston,", pos="right", gap=0)
    c.text((10.75, 4.65), STRUT + "$R = 8.3$ for a gas", pos="right", gap=0)
    c.polygon([(10.2, 3.5), (10.6, 3.5), (10.6, 3.9), (10.2, 3.9)], fill=tint(HEAT, 0.35), color=HEAT, width=0.8)
    c.text((10.75, 3.7), STRUT + "at fixed volume", pos="right", gap=0)
