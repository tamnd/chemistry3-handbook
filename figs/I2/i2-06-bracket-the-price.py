"""I2, Chapter 6, fig:spn-bracket. Three ions, each with one high and one low complex on the axis of the gap."""

from _i2_06 import GAP, HUE, KJ, page, say
from chb.figlib import FULL, figure

PAIRS = (("Fe(II)", "[Fe(H2O)6]2+", r"\mathrm{[Fe(H_2O)_6]^{2+}}", "[Fe(CN)6]4-", r"\mathrm{[Fe(CN)_6]^{4-}}"), ("Fe(III)", "[Fe(H2O)6]3+", r"\mathrm{[Fe(H_2O)_6]^{3+}}", "[Fe(CN)6]3-", r"\mathrm{[Fe(CN)_6]^{3-}}"),
         ("Co(III)", "[CoF6]3-", r"\mathrm{[CoF_6]^{3-}}", "[Co(NH3)6]3+", r"\mathrm{[Co(NH_3)_6]^{3+}}"))


@figure("i2-06-bracket-the-price", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="An axis of the gap from 0 to 40,000 per centimetre, with kJ/mol below. Iron(II): water 10,400, high spin, and cyanide 32,800, low spin. Iron(III): water 14,300 high, cyanide 35,000 low. Cobalt(III): fluoride 13,000 high, "
            "ammonia 22,900 low. A grey bar joins the two points of each ion: the price of a pair lies in it.")
def bracket_the_price(c):
    page(c, FULL, 2.75)
    x = lambda v: 1.9 + v * 2.75e-4
    for v in range(0, 40001, 10000):
        c.segment((x(v), 1.25), (x(v), 1.4), width=1.0)
        say(c, x(v), 0.92, f"{v:,}" if v else "0")
        say(c, x(v), 0.42, f"{v * KJ:.0f}", hue="muted")
    c.segment((x(0), 1.25), (x(40000), 1.25), width=1.2)
    say(c, 1.55, 0.92, "cm⁻¹", pos="left", small=True)
    say(c, 1.55, 0.42, "kJ/mol", pos="left", small=True, hue="muted")
    for k, (ion, a, one, b, two) in enumerate(PAIRS):
        y, hue = 5.35 - 1.65 * k, HUE["Co" if ion[0] == "C" else "Fe"]
        u, v = GAP[a][0], GAP[b][0]
        say(c, 0.2, y, ion, pos="right", bold=True, hue=hue)
        c.polygon([(x(u), y - 0.13), (x(v), y - 0.13), (x(v), y + 0.13), (x(u), y + 0.13)], fill="light", color=None, width=0)
        say(c, x((u + v) / 2), y, "price in here", small=True)
        c.circle((x(u), y), 0.15, fill=hue, color=hue, width=1.3)
        c.circle((x(v), y), 0.15, fill="white", color=hue, width=1.6)
        c.label((x(u), y + 0.62), one, pos="center", gap=0)
        c.label((x(v), y + 0.62), two, pos="center", gap=0)
        say(c, x(u), y - 0.48, f"{u:,}, high", small=True, hue="muted")
        say(c, x(v), y - 0.48, f"{v:,}, low", small=True, hue="muted")
