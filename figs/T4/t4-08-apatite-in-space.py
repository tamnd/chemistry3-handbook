"""T4, Chapter 8: one box of the crystal and the shares of the mass, the still picture of apatite-in-space"""

from _t4_08 import APATITE, apatite, CALCIUM, FLUORIDE, GREY, molar, page, PHOSPHATE_INK, says, tint, words

from chb.figlib import FULL, figure

H = 2.8


@figure("t4-08-apatite-in-space", size=(FULL, H), aspect="auto", kind="crystal",
        alt="On the left one box of the crystal, a leaning prism with a rhombus as its floor: ten calcium ions in violet, six phosphate groups in brown, each with four pale oxygen atoms, and green fluoride ions on the upright edges. On the right three bars with the count in one box and the share of the mass: calcium 10 and 39.7 percent, phosphate 6 and 56.5 percent, fluoride 2 and 3.8 percent.")
def f(c):
    page(c, FULL, H)
    apatite(c, 3.5, 3.75, 0.43, turn=-48, tilt=18)
    words(c, 9.9, 6.3, "in one box, and as a share of the mass")
    shares = (("calcium", CALCIUM, 10, 5 * molar("Ca")), ("phosphate", PHOSPHATE_INK, 6, 3 * molar("PO4")), ("fluoride", FLUORIDE, 2, molar("F")))
    for k, (name, ink, n, m) in enumerate(shares):
        y, part = 4.9 - 1.35 * k, m / APATITE
        c.circle((7.0, y + 0.55), 0.16, fill=ink, color="ink", width=0.5)
        words(c, 7.35, y + 0.55, f"{name}: {n}", pos="right")
        c.polygon([(6.85, y - 0.2), (6.85 + 6.2, y - 0.2), (6.85 + 6.2, y + 0.2), (6.85, y + 0.2)], fill="#ffffff", color=GREY, width=0.7)
        c.polygon([(6.85, y - 0.2), (6.85 + 6.2 * part, y - 0.2), (6.85 + 6.2 * part, y + 0.2), (6.85, y + 0.2)], fill=tint(ink, 0.35), color=ink, width=0.9)
        words(c, 13.05, y + 0.55, rf"{100 * part:.1f} \%", pos="left")
    words(c, 3.5, 0.4, "side 0.94 nm, height 0.69 nm", colour=GREY)
    says(c, 13.3, 0.4, "drawn from a measured crystal")
