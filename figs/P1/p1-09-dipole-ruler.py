"""P1, Chapter 9, fig:bon-dipole-ruler. The measured dipole moment beside that of one whole charge, for HCl and NaCl."""

from _p1_09 import APART, DEBYE, DIPOLE, MARK, SHARE, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
WHOLE = {k: DEBYE * APART[k] for k in ("HCl", "NaCl")}
assert [f"{WHOLE[k]:.2f}" for k in WHOLE] == ["6.12", "11.34"] and [round(SHARE[k]) for k in WHOLE] == [18, 79]
K = 1 / 236.0795 * 4.6                   # 4.6 units of the drawing for the length of NaCl; debye and pm keep one ratio


@figure("p1-09-dipole-ruler", size=(FULL, 2.2), panels=2, kind="drawing",
        alt="Two molecules, each with two bars under it. HCl: the bar for one whole charge is as long as the bond and "
            "means 6.12 debye. The measured bar, 1.08 debye, fills 18 percent of it. NaCl: 11.34 debye for a whole charge, "
            "9.00 measured, and the bar is filled to 79 percent.")
def dipole_ruler(*panels):
    for c, name, left, radii in zip(panels, WHOLE, ("H", "Na"), ((0.3, 0.52), (0.4, 0.52)), strict=True):
        c.view(-0.9, 5.6, -2.5, 1.0)
        long = K * APART[name]
        c.segment((0, 0), (long, 0), width=1.4)
        el.atom(c, (0, 0), left, r=radii[0])
        el.atom(c, (long, 0), "Cl", r=radii[1])
        for x in (0, long):
            c.segment((x, -0.6), (x, -2.15), color="muted", width=0.7, dash="dashed")
        c.arrow((0, -0.78), (long, -0.78), both=True, color="muted", width=0.8)
        c.text((long / 2, -0.78), f"{APART[name]:.1f} pm", halo=True)
        part = long * SHARE[name] / 100
        c.polygon([(0, -1.95), (long, -1.95), (long, -1.4), (0, -1.4)], fill="white", width=0.9)
        c.polygon([(0, -1.95), (part, -1.95), (part, -1.4), (0, -1.4)], fill=tint(MARK, 0.35), width=0.9)
        c.text((long, -1.67), f"{WHOLE[name]:.2f} D", pos="right", gap=5)
        c.text((part / 2 if name == "NaCl" else part, -1.96), f"measured {DIPOLE[name]:.2f} D", pos="below", color=MARK, gap=4)
        c.caption = f"{'hydrogen' if name == 'HCl' else 'sodium'} chloride: {round(SHARE[name])} percent of one charge"
