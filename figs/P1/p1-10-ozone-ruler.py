"""P1, Chapter 10, fig:lew-ozone-ruler. The bond of ozone between a single and a double bond of oxygen."""

from _p1_10 import LENGTH, MARK

from chb.figlib import FULL, figure

DOUBLE, OZONE_, SINGLE = LENGTH["O2"], LENGTH["O3"], LENGTH["H2O2"]
MEAN = (DOUBLE + SINGLE) / 2
assert (DOUBLE, OZONE_, SINGLE, round(MEAN, 1)) == (120.8, 127.8, 145.2, 133.0)


@figure("p1-10-ozone-ruler", size=(FULL, 1.45), kind="graph",
        alt="A number line of bond lengths between two oxygen atoms, from 118 to 148 picometres. The double bond of O2 is at "
            "120.8, the single bond of hydrogen peroxide at 145.2, and both bonds of ozone at 127.8, between them.")
def ozone_ruler(c):
    c.aspect = "auto"
    c.view(116, 150, -0.75, 2.1)
    c.segment((118, 0), (148, 0), width=0.9)
    for t in range(120, 149, 5):
        c.tick((t, 0), color="ink")
        c.text((t, 0), str(t), pos="below", size="footnotesize", gap=5)
    c.text((148.6, 0), "pm", pos="right", gap=0)
    for d, w in ((DOUBLE, r"\text{double: }\mathrm{O_2}"), (SINGLE, r"\text{single: }\mathrm{H_2O_2}")):
        c.point((d, 0), color="ink", hollow=True, r=2.6)
        c.label((d, 0.3), w, pos="above", gap=1)
        c.text((d, 0.75), f"{d}", pos="above", gap=3)
    c.point((OZONE_, 0), color=MARK, r=3.0)
    c.segment((OZONE_, 0.15), (OZONE_, 0.95), color=MARK, width=0.8)
    c.text((OZONE_, 0.95), f"ozone, both bonds: {OZONE_}", pos="above", gap=2, color=MARK)
