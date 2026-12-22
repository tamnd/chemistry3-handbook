"""F3, Chapter 12, fig:awt-what-cancels. Lead oxide, with the lightest and with the heaviest lead of the interval: the change of the
molar mass and the change of the share of lead in the mass."""

from _f3_12 import HEAVY, LIGHT, MEAN, ends, tint

from chb.figlib import WIDE, figure

OX = 15.999
A, B = ends("Pb")
assert f"{100 * (B - A) / (A + OX):.2f}" == "0.81"
F, G = A / (A + OX), B / (B + OX)
assert (f"{100 * F:.2f}", f"{100 * G:.2f}") == ("92.80", "92.86") and f"{100 * (G / F - 1):.2f}" == "0.06"


@figure("f3-12-what-cancels", size=(WIDE, 1.9), kind="drawing",
        alt="Two bars, cut into lead and oxygen: one with the lightest lead of the interval and one with the heaviest. The molar masses "
            "are 222.14 and 223.94 grams, a change of 0.8 percent. The shares of lead are 92.80 and 92.86 percent, a change of 0.06 percent.")
def what_cancels(c):
    for k, (pb, share) in enumerate(((A, F), (B, G))):
        y, w = -1.0 * k, 5.4
        c.polygon([(0, y - 0.3), (w * share, y - 0.3), (w * share, y + 0.3), (0, y + 0.3)], fill=tint(MEAN, 0.7), color=MEAN, width=0.9)
        c.polygon([(w * share, y - 0.3), (w, y - 0.3), (w, y + 0.3), (w * share, y + 0.3)], fill=tint(HEAVY, 0.6), color=HEAVY, width=0.9)
        c.text((w * share / 2, y), f"lead, {pb:.2f} g")
        c.text((w + 0.9, y), f"{pb + OX:.2f}")
        c.text((w + 2.5, y), f"{100 * share:.2f}\\%")
    c.text((2.5, 0.62), "one mole of PbO", color=LIGHT)
    c.text((6.3, 0.62), "mass in g")
    c.text((7.95, 0.62), "part of lead")
    c.text((2.5, -1.65), "change", color=HEAVY)
    c.text((6.3, -1.65), "0.8\\%", color=HEAVY)
    c.text((7.95, -1.65), "0.06\\%", color=HEAVY)
