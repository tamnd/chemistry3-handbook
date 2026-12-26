"""I2, Chapter 8, fig:mlo-metal-charge. The oxidation number of titanium in four molecules, and the charge that a computation finds on it."""

from _i2_08 import AIMS, page
from chb.figlib import FULL, figure


@figure("i2-08-charge-on-the-metal", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale of charge from 0 to 4 plus. For four titanium(IV) compounds a ring stands at 4, the oxidation number, and a full point at the computed charge: with fluoride 2.5, with chloride 2.7, with bromide 2.7, with cyanide 2.9.")
def charge_on_the_metal(c):
    page(c, FULL, 2.2)
    x = lambda v: 3.2 + 2.2 * v
    for v in range(5):
        c.segment((x(v), 0.95), (x(v), 4.7), color="light", width=0.8)
        c.text((x(v), 0.62), rf"\strut {v}" + ("$+$" if v else ""), gap=0, color="muted")
    c.text((x(2), 0.2), r"\strut charge on the titanium atom", gap=0, color="muted")
    c.text((x(4), 5.1), r"\strut oxidation number", gap=0, color="muted")
    c.text((x(2.7), 5.1), r"\strut computed", gap=0, color=AIMS)
    for k, (name, v) in enumerate(((r"\mathrm{TiF_4}", 2.5), (r"\mathrm{TiCl_4}", 2.7), (r"\mathrm{TiBr_4}", 2.7), (r"\mathrm{Ti(CN)_4}", 2.9))):
        y = 4.35 - 0.95 * k
        c.label((x(0) - 0.3, y), name, pos="left", gap=0)
        c.segment((x(v), y), (x(4) - 0.17, y), color="muted", width=0.9, dash="dashed")
        c.circle((x(v), y), 0.16, fill=AIMS, color=AIMS)
        c.text((x(v) - 0.28, y), f"{v}", pos="left", gap=0, color=AIMS)
        c.circle((x(4), y), 0.16, fill="white", color="ink", width=1.3)
