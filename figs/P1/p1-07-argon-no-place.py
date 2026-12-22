"""P1, Chapter 7, fig:per-argon-no-place. Argon and the full table of 1895, and the same place today.
The weights are those of Mendeleev, The Principles of Chemistry (1897), volume II, page 497."""

from _p1_07 import ACC, WARM, tint

from chb.figlib import WIDE, figure


def card(c, x, y, top, below, fill="white", dash=None, colour="ink"):
    c.polygon([(x, y), (x + 1.5, y), (x + 1.5, y + 1.3), (x, y + 1.3)], fill=fill, width=0.9, color=colour, dash=dash)
    c.text((x + 0.75, y + 0.86), top, pos="center")
    c.text((x + 0.75, y + 0.36), below, pos="center", size="small")


@figure("p1-07-argon-no-place", size=(WIDE, 1.75), kind="drawing",
        alt="Left, 1895: three cards side by side without a gap, chlorine 35.5, potassium 39 and calcium 40, and a card for argon, about 40, that "
            "hangs above them with a question mark. Right, today: chlorine 17, argon 18, potassium 19 and calcium 20 in one line.")
def argon_no_place(c):
    c.text((2.25, -0.35), "1895: by atomic weight", pos="center")
    for i, (s, m) in enumerate((("Cl", "35.5"), ("K", "39"), ("Ca", "40"))):
        card(c, 1.5 * i, 0, s, m)
    card(c, 1.5, 1.75, "A", "about 40", fill=tint(WARM, 0.75), dash="dashed", colour=WARM)
    c.text((3.15, 2.4), "?", pos="right", size="large", color=WARM)
    c.text((9.3, -0.35), "today: by protons", pos="center")
    for i, (s, z) in enumerate((("Cl", "17"), ("Ar", "18"), ("K", "19"), ("Ca", "20"))):
        card(c, 6.3 + 1.5 * i, 0, s, z, fill=tint(ACC, 0.75) if s == "Ar" else "white")
    c.view(-0.2, 12.5, -0.75, 3.2)
