"""P6, Chapter 7, fig:keq-card. The card of HD with one column filled in."""

from _p6_07 import D_E0, ENERGY, FACTOR, FULL, GREY, MANY, MASSES, ROOM, SMALL, WAY, floor, k_hd, page, ratio, rect, rot, vib, words

from chb.figlib import figure

ROWS = (("mass", r"$(m_\mathrm{HD}^2/m_\mathrm{H_2}m_\mathrm{D_2})^{3/2}$", f"{MASSES:.3f}", WAY),
        ("turning, HD", r"$q$, no weights", f"{rot('HD', ROOM):.3f}", MANY),
        ("turning, H$_2$", "$q$, weights 1/4 and 3/4", f"{rot('H2', ROOM):.3f}", MANY),
        ("turning, D$_2$", "$q$, weights 6/9 and 3/9", f"{rot('D2', ROOM):.3f}", MANY),
        ("turning", r"$q_\mathrm{HD}^2/(q_\mathrm{H_2}q_\mathrm{D_2})$", f"{ratio(rot, ROOM):.2f}", MANY),
        ("shaking", "the first step is 4305 K or more", f"{ratio(vib, ROOM):.2f}", FACTOR),
        ("floor", r"$\mathrm{e}^{-\Delta E_0/(RT)}$, $\Delta E_0 = 655.0$ J/mol", f"{floor(ROOM):.3f}", ENERGY),
        ("$K$", "the product of mass, turning, shaking, floor", f"{k_hd(ROOM):.2f}", "ink"))


@figure("p6-07-hd-card", size=(FULL, 3.0), kind="drawing",
        alt="A card with eight rows and two columns for numbers. The column for 298.15 kelvin is filled: mass 1.193, sums 4.988, 1.922 and 3.636, "
            "turning 3.56, shaking 1.00, floor 0.768, K 3.26. The column for 195 kelvin is empty.")
def f(c):
    page(c, FULL, 3.0)
    assert f"{D_E0:.1f}" == "655.0" and [r[2] for r in ROWS] == ["1.193", "4.988", "1.922", "3.636", "3.56", "1.00", "0.768", "3.26"]
    x0, x1, x2, x3, top, h = 0.2, 8.9, 11.05, 13.25, 6.6, 0.71
    rect(c, x0, top - 9 * h, x3, top, width=1.3)
    rect(c, x0, top - 9 * h, x3, top - 8 * h, color="ink", fill=GREY, k=0.85, width=0.6)
    words(c, x0 + 0.2, top - h / 2, r"H$_2$ + D$_2$ $\rightleftharpoons$ 2 HD", pos="right")
    words(c, (x1 + x2) / 2, top - h / 2, "298.15 K", color=ENERGY)
    words(c, (x2 + x3) / 2, top - h / 2, "195 K", color=ENERGY)
    for i, (name, how, value, color) in enumerate(ROWS):
        y = top - (i + 1.5) * h
        c.segment((x0, y + h / 2), (x3, y + h / 2), color=GREY, width=0.5)
        words(c, x0 + 0.2, y, name, pos="right", color=color)
        words(c, 2.75, y, how, pos="right", size=SMALL)
        words(c, x2 - 0.35, y, value, pos="left", color=color)
    for x in (x1, x2):
        c.segment((x, top), (x, top - 9 * h), width=0.9)
