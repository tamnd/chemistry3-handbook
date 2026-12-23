"""A1, Chapter 8, fig:rdx-one-to-one. A burette gave 0.60 mmol of thiosulfate: read as particles, and read as electrons."""

from _a1_08 import ANALYTE, RIGHT, STRUT, TITRANT, WRONG, cross, electron, hook, page, thio, tint

from chb.figlib import FULL, figure

H = 2.75
GAVE = 0.60                                            # mmol of thiosulfate
assert round(GAVE / 6, 2) == 0.10


@figure("a1-08-error-last-titrant-is-one", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two panels under one reading of 0.60 millimoles of thiosulfate. Left, crossed out: six thiosulfates stand for six dichromates, 0.60 millimoles. "
            "Right, with a tick: six thiosulfates give six electrons to one dichromate with six places, 0.10 millimoles.")
def one(c):
    page(c, FULL, H)
    c.text((6.73, 6.6), STRUT + "the burette gave 0.60 mmol of thiosulfate", color=TITRANT)
    for x0, head, colour in ((0.1, "particle for particle", WRONG), (6.9, "electron for electron", RIGHT)):
        c.path([(x0, 0.1), (x0 + 6.46, 0.1), (x0 + 6.46, 5.55), (x0, 5.55)], closed=True, color=colour, width=1.0)
        c.text((x0 + 0.95, 5.05), STRUT + head, pos="right", color=colour)
        (cross if colour == WRONG else hook)(c, x0 + 0.5, 5.05)
        for k in range(6):
            x = x0 + 0.95 + 0.91 * k
            thio(c, x, 3.85, 0.27)
            electron(c, x, 3.85 - 0.02, 0.09)
            if colour == WRONG:
                c.arrow((x, 3.5), (x, 2.75), color="muted", width=0.9)
                c.rounded_rect(x - 0.3, 2.1, x + 0.3, 2.65, 0.08, color=ANALYTE, width=1.0, fill=tint(ANALYTE, 0.85))
            else:
                c.arrow((x, 3.5), (x, 2.8), color="muted", width=0.9)
                electron(c, x, 2.38, 0.14, False)
    c.rounded_rect(7.35, 2.0, 12.9, 2.75, 0.12, color=ANALYTE, width=1.2, fill=tint(ANALYTE, 0.88), layer=0)
    c.text((3.33, 1.6), STRUT + "6 dichromates", color=ANALYTE)
    c.text((10.13, 1.6), STRUT + "1 dichromate with 6 places", color=ANALYTE)
    c.text((3.33, 0.75), STRUT + "so 0.60 mmol of dichromate")
    c.text((10.13, 0.75), STRUT + "so 0.10 mmol of dichromate")
