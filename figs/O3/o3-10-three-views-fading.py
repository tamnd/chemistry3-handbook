"""O3, Chapter 10, fig:may-three-views. The colour that goes, the partner that comes, and the two lines of symbols."""

from _o3_10 import GREY, IN, OUT, bent, box, charge, page, tint, vial, words

from chb.figlib import FULL, figure

H = 2.7


def centre(c, x, y, joined):
    """The carbon atom with its two rings and its hydrogen atom; the partner before or after the bond."""
    for s in (-1, 1):
        c.segment((x, y), (x + s * 0.62, y - 0.36), color="ink", width=1.2)
        c.polygon([(x + s * 1.0 + 0.43 * a, y - 0.58 + 0.43 * b) for a, b in ((0.87, 0.5), (0, 1), (-0.87, 0.5), (-0.87, -0.5), (0, -1), (0.87, -0.5))], fill="white", color="ink", width=1.1)
        c.circle((x + s * 1.0, y - 0.58), 0.25, color="ink", width=0.8)
    c.segment((x, y), (x, y - 0.55), color="ink", width=1.2)
    words(c, x, y - 0.78, "H")
    c.circle((x, y), 0.22, fill="white", color=None)
    words(c, x, y, "C")
    if joined:
        c.segment((x, y + 0.22), (x, y + 0.78), color=IN, width=1.6)
        words(c, x, y + 1.0, "Nu", IN)
        charge(c, x + 0.42, y + 1.18, plus=True, r=0.14)
    else:
        charge(c, x + 0.36, y + 0.2, plus=True, r=0.14)


@figure("o3-10-three-views-fading", size=(FULL, H), kind="three-views",
        alt="Three frames. What you see: four small glasses, from a strong colour to none. What the particles do: a partner with an electron pair comes to a carbon atom "
            "with a plus, two rings and a hydrogen atom, and then it is bound to it and has the plus. What the symbols say: the reaction, and rate = k times the two concentrations.")
def views(c):
    page(c, FULL, H)
    for (x0, x1), t in zip(((0.1, 4.0), (4.15, 9.0), (9.15, 13.36)), ("what you see", "what the particles do", "what the symbols say"), strict=True):
        box(c, x0, 0.2, x1, 6.05)
        words(c, (x0 + x1) / 2, 6.45, t)
    for k, v in enumerate((0.25, 0.55, 0.82, 1.0)):
        vial(c, 0.62 + 0.96 * k, 2.6, 2.0, OUT, v, 0.34)
    c.arrow((0.4, 2.1), (3.7, 2.1), color=GREY, width=0.9)
    words(c, 2.05, 1.7, "time", GREY)
    words(c, 2.05, 5.2, "the colour goes")
    centre(c, 6.75, 4.35, False)
    words(c, 4.85, 5.4, "Nu", IN)
    for y in (5.32, 5.5):
        c.circle((5.2, y), 0.05, fill=IN, color=IN, width=0.4)
    bent(c, (5.3, 5.4), (6.55, 4.6), 0.35, IN)
    c.arrow((6.75, 3.05), (6.75, 2.65), color=GREY, width=1.0)
    centre(c, 6.75, 1.5, True)
    words(c, 8.15, 2.85, "no")
    words(c, 8.15, 2.45, "colour")
    words(c, 11.25, 5.0, r"$\mathrm{Nu\!: \;+\; R^+}$")
    words(c, 11.25, 4.35, r"$\longrightarrow\ \mathrm{Nu\!-\!R^+}$")
    words(c, 11.25, 3.75, "(a neutral partner)", "mutedtext")
    c.segment((9.4, 3.2), (13.1, 3.2), color=tint(GREY, 0.5), width=0.6, dash="dashed")
    words(c, 11.25, 2.45, r"$r = k\,[\mathrm{Nu}]\,[\mathrm{R^+}]$")
    words(c, 11.25, 1.55, "one pair of partners,")
    words(c, 11.25, 1.1, r"one constant $k$")
