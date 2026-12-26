"""A3, Chapter 3, the home lab: six cups on paper, the sheet for twenty blanks, and an empty graph for the drops."""

from _a3_03 import (
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    card,
    figure,
    page,
    rect,
    tint,
    words,
)
from _a3_numbers import share

DYE = "#BE123C"


def cup(c, x, y, w, h, water, label=None, level=0.84):
    d = 0.1 * w
    side = lambda t: (x - w / 2 + d * (1 - t), x + w / 2 - d * (1 - t))
    c.polygon([(side(0)[0], y), (side(0)[1], y), (side(level)[1], y + level * h), (side(level)[0], y + level * h)], fill=water, color=None)
    c.path([(side(1)[0], y + h), (side(0)[0], y), (side(0)[1], y), (side(1)[1], y + h)], color=INK, width=1.1)
    if label:
        card(c, x - 0.3, y + 0.12, x + 0.3, y + 0.6, GREY, width=0.6, r=0.05)
        words(c, x, y + 0.36, label, size=FINE)


@figure("a3-03-lab-cups-on-paper", size=(FULL, 2.7), kind="apparatus",
        alt="Left the table from the side: the phone stands on books at the left and looks to the right, a cup stands on a tray with white paper, and behind it a white sheet stands upright, taped to books. Right the picture of the phone: six cups in a row before the white sheet, with the labels a quarter, a half, 1, 0, 2 and 4. The water is redder with more drops, and the cup 0 is clear. A white strip stands at the edge.")
def cups(c):
    page(c, FULL, 2.7)
    # the table from the side
    c.segment((0.1, 0.95), (5.75, 0.95), color=INK, width=1.6)
    for k, ink in enumerate(("#4D7C0F", "#1D4ED8", "#A16207")):
        rect(c, 0.35, 0.95 + 0.3 * k, 1.75, 1.25 + 0.3 * k, tint(ink, 0.7), INK, 0.7)
    c.rounded_rect(0.98, 1.85, 1.16, 3.65, 0.05, color=INK, width=1.0, fill=tint(INK, 0.7))
    c.rounded_rect(0.72, 1.85, 0.98, 2.25, 0.05, color=INK, width=0.8, fill="white")
    c.path(((2.6, 1.3), (2.6, 1.05), (4.75, 1.05), (4.75, 1.3)), color=GREY, width=1.2)
    c.segment((2.75, 1.14), (4.65, 1.14), color=INK, width=0.7)
    cup(c, 3.65, 1.18, 1.05, 1.9, tint(DYE, 0.86))
    rect(c, 4.98, 0.95, 5.65, 3.5, tint("#4D7C0F", 0.75), INK, 0.7)
    rect(c, 4.86, 1.0, 4.98, 3.9, "white", INK, 0.8)
    c.segment((1.2, 3.2), (4.75, 3.2), color=GREY, width=0.8, dash="dashed")
    c.segment((1.2, 3.2), (4.75, 1.35), color=GREY, width=0.8, dash="dashed")
    words(c, 1.1, 4.1, "phone")
    words(c, 3.55, 3.6, "cup")
    words(c, 4.9, 4.3, "white sheet")
    words(c, 1.05, 0.45, "books")
    words(c, 3.65, 0.45, "tray, paper")
    words(c, 5.3, 0.45, "books")
    words(c, 2.9, 5.9, r"\textbf{from the side}")
    # what the phone sees
    words(c, 9.8, 5.9, r"\textbf{what the phone sees}")
    c.rounded_rect(6.3, 0.75, 13.35, 5.3, 0.12, color=INK, width=1.4, fill=tint(GREY, 0.8))
    rect(c, 6.5, 1.35, 13.15, 4.9, "#FAFAF7", GREY, 0.6)
    rect(c, 6.5, 0.9, 13.15, 1.35, "white", GREY, 0.6)
    rect(c, 12.55, 1.5, 12.95, 4.7, "white", INK, 0.8)
    words(c, 12.45, 4.45, "strip", pos="left", size=FINE)
    for k, (label, pale) in enumerate((("¼", 0.93), ("½", 0.87), ("1", 0.78), ("0", None), ("2", 0.64), ("4", 0.42))):
        x = 7.05 + 1.0 * k
        cup(c, x, 1.12, 0.88, 2.0, tint("#1D4ED8", 0.97) if pale is None else tint(DYE, pale), label)
        if label == "0":
            c.arrow((x, 4.0), (x, 3.3), color=INK, width=1.4, both=True)
            words(c, x, 4.35, "20 times")


@figure("a3-03-lab-blank-sheet", size=(FULL, 3.2), kind="drawing",
        alt="A sheet with two blocks of ten lines for the blanks 1 to 20 and the columns: cup 0, strip, ratio, percent. Line 1 has the computed example 205, 211, 0.937 and 99.4. All other fields are empty.")
def blanks(c):
    page(c, FULL, 3.2)
    ratio = share(205) / share(211)
    assert round(ratio, 3) == 0.937 and round(100 * ratio / 0.943, 1) == 99.4, ratio
    wide = (0.95, 1.3, 1.3, 1.3, 1.45)
    top, row = 7.0, 0.58
    for j, x0 in enumerate((0.2, 6.95)):
        x = [x0]
        for w in wide:
            x.append(x[-1] + w)
        for k, said in enumerate(("blank", "cup 0", "strip", "ratio", "percent")):
            words(c, (x[k] + x[k + 1]) / 2, top + 0.35, said, size=FINE)
        for k in range(11):
            c.segment((x[0], top - row * k), (x[-1], top - row * k), color=GREY, width=1.0 if k in (0, 10) else 0.5)
        for v in x:
            c.segment((v, top), (v, top - 10 * row), color=GREY, width=0.5)
        for k in range(10):
            words(c, (x[0] + x[1]) / 2, top - row * (k + 0.5), str(k + 1 + 10 * j), size=FINE)
        if j == 0:
            for k, said in enumerate(("205", "211", f"{ratio:.3f}", "99.4")):
                words(c, (x[k + 1] + x[k + 2]) / 2, top - row / 2, said, "mutedtext", size=FINE)
    words(c, 0.2, 0.75, "ratio: share of light of the cup, divided by that of the strip", pos="right")
    words(c, 0.2, 0.28, "percent: the ratio, divided by the mean of all twenty ratios (example: 0.943)", pos="right")


@figure("a3-03-lab-line-of-drops", size=(FULL, 2.9), kind="graph",
        alt="An empty graph with a grid. Across: drops of food colour in a litre from 0 to 4. Up: the light that is missing, from 0 to 20 percent. A faint broken line goes from zero to 18 percent at 4 drops.")
def drops(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.2, 13.0, 6.3), (0, 4.4), (0, 20))
    for k in range(1, 18):
        p.upright(0.25 * k, color=tint(GREY, 0.72), width=0.4, dash="solid")
    for k in range(1, 11):
        p.level(2 * k, color=tint(GREY, 0.72), width=0.4, dash="solid")
    p.axes((0, 0.25, 0.5, 1, 2, 3, 4), range(0, 21, 4), "drops in a litre", "signal: light that is missing, percent", fx=lambda v: {0.25: "¼", 0.5: "½"}.get(v, f"{v:g}"))
    p.points((0, 4), (0, 18), tint(GREY, 0.35), 1.2, dash="dashed")
    p.text(2.95, 12, "computed example", "mutedtext", pos="right")
