"""A1, Chapter 8, fig:rdx-leaks. An open flask from which iodine goes out and into which oxygen comes, and the same flask with a stopper."""

from _a1_08 import ANALYTE, GLASS, IODINE, STRUT, WRONG, flask, iodide, iodine, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.8


def oxygen_molecule(c, x, y, r=0.15):
    for s in (-1, 1):
        c.circle((x + 0.85 * s * r, y), r, n=24, fill="#D9413A", color="#7F1D1D", width=0.6)


@figure("a1-08-two-leaks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: an open flask with a brown liquid. Iodine molecules go up and out of its neck, and oxygen molecules come in and turn iodide into iodine. Right: the "
            "same flask with a stopper, in the dark.")
def leaks(c):
    page(c, FULL, H)
    x, y, s = 4.75, 0.35, 3.3
    flask(c, x, y, s, 0.58, "#D9A66F")
    for a, b in ((x - 0.25, 3.0), (x - 0.35, 4.0), (x - 0.62, 5.95), (x - 1.35, 6.35)):
        iodine(c, a, b, 0.15)
    c.arrow((x - 0.33, 4.35), (x - 0.5, 5.65), color=WRONG, width=1.4)
    for a, b in ((x + 1.35, 6.4), (x + 0.7, 6.0), (x + 0.35, 3.3)):
        oxygen_molecule(c, a, b)
    c.arrow((x + 0.5, 5.7), (x + 0.38, 3.7), color=ANALYTE, width=1.4)
    for a in (-1.35, -0.85, -0.35):
        iodide(c, x + a, 0.75, 0.17)
    c.text((x - 0.85, 1.25), STRUT + "iodide")
    c.text((x + 1.05, 1.25), STRUT + "iodine")
    c.arrow((x + 0.05, 0.75), (x + 0.55, 0.75), width=1.0)
    iodine(c, x + 1.1, 0.75, 0.17)
    lines(c, 0.2, 5.6, ("iodine goes out:", "too little is counted"), pos="right", color=WRONG)
    lines(c, 6.45, 4.7, ("air comes in:", "too much is counted"), pos="right", color=ANALYTE)
    c.polygon([(10.3, 0.1), (13.4, 0.1), (13.4, 4.5), (10.3, 4.5)], fill="#E3E5EA", color=None, layer=0)
    flask(c, 11.85, 0.45, 2.1, 0.58, IODINE)
    c.polygon([(11.85 - 0.4, 3.45), (11.85 + 0.4, 3.45), (11.85 + 0.5, 3.95), (11.85 - 0.5, 3.95)], fill="#FFFFFF", color=GLASS, width=1.0)
    lines(c, 11.85, 5.2, ("a stopper,", "cool and dark"))
