"""A1, Chapter 8, fig:rdx-made-and-counted. The two halves of iodometry: the analyte makes iodine from too much iodide, and thiosulfate counts it."""

from _a1_08 import ANALYTE, STRUT, TITRANT, W, iodide, iodine, lines, page, row, thio, tint

from chb.figlib import FULL, figure

H = 3.0
MADE, LEFT = 3, 5                           # iodine molecules that dichromate makes, and iodide ions that wait
assert 2 * MADE == 6                        # one dichromate takes six electrons


@figure("a1-08-iodine-made-and-counted", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: one particle of the analyte takes six electrons from six iodide ions, and three molecules of iodine form while five iodide ions wait. "
            "Right: six thiosulfate ions from the burette give six electrons to the three molecules of iodine, and iodide forms again.")
def halves(c):
    page(c, FULL, H)
    for x0, head in ((0.1, "the analyte makes iodine"), (6.95, "thiosulfate counts it")):
        c.path([(x0, 0.95), (x0 + 6.4, 0.95), (x0 + 6.4, 6.75), (x0, 6.75)], closed=True, color="light", width=0.9, layer=0)
        c.text((x0 + 3.2, 7.15), STRUT + head)
    c.rounded_rect(0.5, 4.85, 2.7, 5.9, 0.14, color=ANALYTE, width=1.3, fill=tint(ANALYTE, 0.9))
    lines(c, 1.6, 5.38, ("analyte",), color=ANALYTE)
    c.arrow((4.25, 5.38), (2.8, 5.38), width=1.1)
    row(c, 3.55, 5.72, 6, step=0.235, r=0.095)
    for k in range(6):
        iodide(c, 4.7 + 0.55 * (k % 3), 5.65 - 0.52 * (k // 3), 0.18)
    c.arrow((5.25, 4.75), (5.25, 3.95), width=1.1)
    for k in range(MADE):
        iodine(c, 4.45 + 0.8 * k, 3.5, 0.17)
    c.text((5.25, 2.95), STRUT + "iodine", color="mutedtext")
    for k in range(LEFT):
        iodide(c, 0.85 + 0.5 * k, 2.35, 0.18)
    c.text((1.85, 1.8), STRUT + "iodide that waits", color="mutedtext")
    for k in range(MADE):
        iodine(c, 7.75 + 0.8 * k, 5.35, 0.17)
    c.arrow((11.1, 5.35), (9.95, 5.35), width=1.1)
    row(c, 10.55, 5.72, 6, step=0.2, r=0.085)
    for k in range(6):
        thio(c, 11.5 + 0.6 * (k % 3), 5.55 - 0.52 * (k // 3), 0.2)
    c.text((12.1, 4.45), STRUT + "thiosulfate", color=TITRANT)
    c.arrow((8.55, 4.75), (8.55, 3.95), width=1.1)
    for k in range(6):
        iodide(c, 7.3 + 0.5 * k, 3.5, 0.18)
    c.text((8.55, 2.95), STRUT + "iodide again", color="mutedtext")
    c.text((3.3, 0.5), STRUT + "more iodide than it can use", color="mutedtext")
    c.text((10.15, 0.5), STRUT + "from the burette, exactly", color="mutedtext")
    lines(c, 10.15, 1.9, ("6 thiosulfates, 3 iodines,", "1 dichromate"))
    assert W > 13
