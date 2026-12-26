"""E2, Chapter 1: the table of the lab, the summary, and the lake of a problem."""

from _e2_01 import (
    BLUE,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    SOIL,
    STUFF,
    WATER,
    card,
    figure,
    flow,
    page,
    tint,
    way,
    words,
)

JUICE = "#7E22CE"                         # the colour of the cabbage juice in the drawing


def cup(c, x, y, w, h, level, share, thick=1.2):
    """A cup that stands on (x, y), a little wider above. share is the strength of its colour, from 0 to 1."""
    out = lambda t: w / 2 * (0.86 + 0.14 * t)
    if level:
        c.polygon([(x - out(0), y), (x + out(0), y), (x + out(level), y + level * h), (x - out(level), y + level * h)], fill=tint(JUICE, 1 - 0.82 * share), color=None, layer=FILL)
        c.segment((x - out(level), y + level * h), (x + out(level), y + level * h), color=tint(JUICE, 1 - max(share, 0.3)), width=1.0)
    c.path([(x - out(1), y + h), (x - out(0), y), (x + out(0), y), (x + out(1), y + h)], color=INK, width=thick)


@figure("e2-01-lab-wash-out", size=(FULL, 2.9), kind="apparatus",
        alt="Left a large glass with 200 millilitres of violet water. In the middle a small cup with marks at 20 and 40 millilitres. One arrow goes from the glass over the cup to the sink, and one from the tap water over the cup into the glass. Right a row of six small cups on white paper, marked 100, 80, 50, 30, 20 and 10, from dark to pale, and below them one cup with a pale violet sample.")
def lab(c):
    page(c, FULL, 2.9)
    cup(c, 1.75, 1.7, 2.3, 4.0, 0.72, 0.64, 1.6)
    words(c, 1.75, 1.25, "the glass: 200 mL")
    words(c, 1.75, 0.8, "this is the box", GREY, size=FINE)
    cup(c, 5.05, 2.2, 1.3, 1.9, 0.0, 0, 1.4)
    for h, said in ((0.36, "20"), (0.72, "40")):
        c.segment((4.62, 2.2 + 1.9 * h), (5.05, 2.2 + 1.9 * h), color=INK, width=1.1)
        words(c, 5.1, 2.2 + 1.9 * h, said, pos="right", size=FINE)
    words(c, 5.05, 1.75, "the marked cup, in mL")
    flow(c, (3.15, 5.75), (6.7, 5.75), 0.2, source=False, color=JUICE)
    words(c, 4.9, 6.25, "40 mL out, to the sink", JUICE, size=FINE)
    flow(c, (6.7, 5.1), (3.15, 5.1), 0.2, color=WATER)
    words(c, 4.9, 4.62, "40 mL in, tap water", WATER, size=FINE)
    card(c, 7.25, 3.65, 13.3, 6.3)
    for k, share in enumerate((100, 80, 50, 30, 20, 10)):
        x = 7.8 + 0.99 * k
        cup(c, x, 4.45, 0.78, 1.15, 0.62, share / 100)
        words(c, x, 4.05, str(share), size=FINE)
    words(c, 10.28, 5.95, "the scale, percent of the full colour", size=FINE)
    card(c, 7.25, 1.0, 13.3, 3.35)
    cup(c, 8.6, 1.55, 0.78, 1.15, 0.62, 0.64)
    words(c, 9.4, 2.35, "the sample of one round:", pos="right", size=FINE)
    words(c, 9.4, 1.9, "between which two cups?", pos="right", size=FINE)


@figure("e2-01-summary-store-and-flow", size=(FULL, 2.9), kind="drawing",
        alt="Four numbered questions in a row, joined by arrows: Which box? How much is in it? How much passes through? Where next? From the first three, lines lead to three answers below: residence time is store divided by flow; the store grows if the source is larger than the loss; after three residence times 5 percent is left.")
def summary(c):
    page(c, FULL, 2.9)
    asked = (("Which", "box?"), ("How much", "is in it?"), ("How much", "goes through?"), ("Where does", "it go next?"))
    for k, (one, two) in enumerate(asked):
        x = 1.65 + 3.39 * k
        ink = GREY if k == 3 else STUFF
        c.rounded_rect(x - 1.4, 4.9, x + 1.4, 7.1, 0.16, color=ink, width=1.4, fill=tint(ink, 0.93))
        words(c, x, 6.65, rf"\textbf{{{k + 1}}}", ink)
        words(c, x, 6.0, one)
        words(c, x, 5.5, two)
        if k < 3:
            c.arrow((x + 1.47, 6.0), (x + 1.95, 6.0), color=INK, width=1.3)
    c.brace((9.83, 4.75), (0.25, 4.75))
    answers = (("How long does it stay?", r"store $\div$ flow"), ("Does the store grow?", r"source $-$ loss"), ("How long after a stop?", r"$3\tau$: 5 percent left"))
    for k, (one, two) in enumerate(answers):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.0, 1.5, x + 2.0, 3.4, 0.16, color=WATER, width=1.4, fill=tint(WATER, 0.93))
        words(c, x, 2.85, one)
        words(c, x, 2.15, two, WATER)
    c.segment((5.04, 4.35), (5.04, 3.9), color=INK, width=1.1)
    c.segment((2.25, 3.9), (11.21, 3.9), color=INK, width=1.1)
    for x in (2.25, 6.73, 11.21):
        c.arrow((x, 3.9), (x, 3.45), color=INK, width=1.1)
    words(c, 6.73, 0.9, "three answers that you can compute")


@figure("e2-01-problem-lake", size=(FULL, 2.2), kind="drawing",
        alt="A lake cut from the side. A river comes in on the left with 8.0 cubic metres a second, and a river leaves on the right with the same. A broken line a quarter below the surface parts the warm water above from the cold water below. The lake holds 2.0 cubic kilometres.")
def lake(c):
    page(c, FULL, 2.2)
    bed = [(2.6, 4.1), (3.3, 2.8), (4.4, 1.5), (6.2, 0.85), (8.0, 0.9), (9.4, 1.7), (10.2, 2.9), (10.8, 4.0)]
    c.polygon([(0.2, 4.5), (1.6, 4.35), *bed, (12.0, 3.85), (13.26, 3.7), (13.26, 0.3), (0.2, 0.3)], fill=tint(SOIL, 0.75), color=None, layer=FILL)
    c.polygon([(0.2, 4.75), (1.6, 4.6), (2.45, 4.3), (10.9, 4.3), (12.0, 4.1), (13.26, 3.95), (13.26, 3.7), (12.0, 3.85), *bed[::-1], (1.6, 4.35), (0.2, 4.5)],
              fill=tint(BLUE, 0.3), color=None, layer=FILL)
    c.path([(0.2, 4.75), (1.6, 4.6), (2.45, 4.3), (10.9, 4.3), (12.0, 4.1), (13.26, 3.95)], color=WATER, width=1.2)
    c.path([(0.2, 4.5), (1.6, 4.35), *bed, (12.0, 3.85), (13.26, 3.7)], color=SOIL, width=1.2)
    c.segment((2.95, 3.44), (10.5, 3.44), color=INK, width=1.1, dash="dashed")
    words(c, 6.7, 3.87, "warm in summer")
    words(c, 6.7, 2.4, "cold")
    words(c, 6.7, 1.75, "2.0 km³ in all")
    way(c, (0.35, 5.0), (1.75, 4.83), colour=WATER)
    way(c, (11.8, 4.4), (13.2, 4.22), colour=WATER, source=False)
    words(c, 0.3, 5.35, r"8.0 m³ in a second", WATER, pos="right")
    words(c, 13.2, 4.85, r"8.0 m³ in a second", WATER, pos="left")
