"""A1, Chapter 8, fig:rdx-summary. The road of the electrons from the burette to the analyte, with its two holes."""

from _a1_08 import ANALYTE, GLASS, STRUT, TITRANT, W, WRONG, iodine, lines, page, row, tint

from chb.figlib import FULL, figure

H = 2.7
STANDS = ((1.55, ANALYTE, ("the analyte", "takes them")), (6.73, GLASS, ("iodine and iodide", "carry them")), (11.91, TITRANT, ("thiosulfate", "gives them")))


@figure("a1-08-summary-electron-road", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three boxes in a row: thiosulfate on the right gives electrons, iodine and iodide in the middle carry them, and the analyte on the left takes them. Over the "
            "middle box iodine goes out into the air. Under it oxygen of the air takes electrons too.")
def road(c):
    page(c, FULL, H)
    for x, colour, words in STANDS:
        wide = 3.6 if x == 6.73 else 2.8
        c.rounded_rect(x - wide / 2, 2.75, x + wide / 2, 4.05, 0.14, color=colour, width=1.4, fill=tint(colour, 0.92))
        lines(c, x, 3.4, words, color=colour)
    for a, b in ((10.4, 8.65), (4.8, 3.05)):
        c.arrow((a, 3.3), (b, 3.3), width=1.3)
        row(c, (a + b) / 2, 3.75, 4, step=0.34)
    c.arrow((6.73, 4.15), (6.73, 5.35), color=WRONG, width=1.3, dash="dashed")
    iodine(c, 6.73, 5.7, 0.17)
    lines(c, 7.2, 5.1, ("first hole: iodine goes out,", "and the count is too low"), pos="right", color=WRONG)
    c.arrow((6.73, 2.65), (6.73, 1.25), color=WRONG, width=1.3, dash="dashed")
    for s in (-1, 1):
        c.circle((6.73 + 0.14 * s, 0.95), 0.16, n=24, fill="#D9413A", color="#7F1D1D", width=0.6)
    lines(c, 7.2, 1.05, ("second hole: air takes some too,", "and the count is too high"), pos="right", color=WRONG)
    for x in (1.55, 11.91):
        c.text((x, 2.0), STRUT + "in the account", color="mutedtext")
        c.segment((x, 2.3), (x, 2.65), color="muted", width=0.8)
    c.text((0.1, 0.45), STRUT + "electrons given = electrons taken", pos="right")
    assert W > 13
