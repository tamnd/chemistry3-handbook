"""S14, Chapter 10, fig:ice-warms-slowly. The energy that one gram takes for one degree, for five substances."""

from _s14 import MARK, page

from chb.figlib import FULL, figure, tint

# J per mole and kelvin near 25 degrees Celsius, and g per mole: water from nistfluid2026, ethanol and octane from linstrom2026, quartz and iron from robie1995.
FIVE = (("water", 75.33, 18.015, "4.18"), ("ethanol", 112.4, 46.07, "2.44"), ("octane, in petrol", 255.68, 114.23, "2.24"), ("quartz, in sand", 44.59, 60.084, "0.74"), ("iron", 25.10, 55.845, "0.45"))
for _, cp, m, shown in FIVE:
    assert f"{cp / m:.2f}" == shown
assert round(3 * 75.33 / 18.015 / (44.59 / 60.084)) == 17


@figure("s14-10-warms-slowly", size=(FULL, 2.7), kind="graph",
        alt="Five bars in joules for one gram and one degree: water 4.18, ethanol 2.44, octane 2.24, quartz 0.74, iron 0.45.")
def warms(c):
    page(c, FULL, 2.7)
    x0, k = 3.7, 8.0 / 4.5
    for e in range(5):
        c.segment((x0 + k * e, 1.0), (x0 + k * e, 6.6), color="light" if e else "ink", width=0.8 if e else 1.1)
        c.text((x0 + k * e, 0.7), str(e), size="small")
    c.text((x0 + 4.0, 0.25), "joules for one gram and one degree", size="small")
    for j, (name, cp, m, shown) in enumerate(FIVE):
        y, long, colour = 6.05 - 1.1 * j, k * cp / m, MARK if j == 0 else "#6B7280"
        c.text((x0 - 0.2, y), name, pos="left", gap=0, size="small")
        c.polygon([(x0, y - 0.32), (x0 + long, y - 0.32), (x0 + long, y + 0.32), (x0, y + 0.32)], fill=tint(colour, 0.45), color=colour, width=0.9)
        c.text((x0 + long + 0.15, y), shown, pos="right", gap=0, halo=True)
