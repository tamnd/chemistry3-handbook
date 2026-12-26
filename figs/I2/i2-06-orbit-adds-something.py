"""I2, Chapter 6, fig:spn-orbit. Measured moment minus the spin-only moment, for six ions near room temperature."""

from _i2_06 import HUE, MAGNETS, MOMENTS, TWIN, page, say, spin_only, tint
from chb.figlib import FULL, figure

SIX = (("KCr(SO4)2.12H2O", "Cr", "Cr(III)"), (TWIN["Mn"], "Mn", "Mn(II)"), (TWIN["Fe"], "Fe", "Fe(II)"), (TWIN["Co"], "Co", "Co(II)"), (TWIN["Ni"], "Ni", "Ni(II)"), ("CuSO4.5H2O", "Cu", "Cu(II)"))


@figure("i2-06-orbit-adds-something", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Bars of the measured moment minus the spin-only moment: chromium(III) minus 0.11, manganese(II) minus 0.03, iron(II) plus 0.59, cobalt(II) plus 1.01, nickel(II) plus 0.35 and copper(II) plus 0.20.")
def orbit_adds_something(c):
    page(c, FULL, 2.3)
    y = lambda v: 1.55 + 3.1 * v
    for v in (0, 0.5, 1):
        c.segment((1.4, y(v)), (13.2, y(v)), color="ink" if v == 0 else "light", width=1.1 if v == 0 else 0.7)
        say(c, 1.2, y(v), f"+{v}" if v else "0", pos="left", hue="muted")
    say(c, 0.2, 5.5, "measured minus spin only", pos="right", hue="muted")
    for k, (salt, metal, words) in enumerate(SIX):
        x = 2.5 + 1.95 * k
        n = MAGNETS[salt][1]
        more = round(MOMENTS[salt][-1], 2) - round(spin_only(n), 2)
        c.polygon([(x - 0.45, y(0)), (x + 0.45, y(0)), (x + 0.45, y(more)), (x - 0.45, y(more))], fill=tint(HUE[metal], 0.45), color=HUE[metal], width=1.1)
        say(c, x, max(y(more), y(0)) + 0.3, f"{more:+.2f}".replace("-", "−"), hue=HUE[metal])
        say(c, x, 0.85, words, bold=True, hue=HUE[metal])
        say(c, x, 0.35, f"{n} single", hue="muted", small=True)
