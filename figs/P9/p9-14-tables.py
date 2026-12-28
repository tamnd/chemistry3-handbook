"""P9, Chapter 14: figures that are mostly words: what happens in a leaf, three machines, three sentences, the sheet of the milestone."""

from _p9_gma import (
    BACK,
    DONE,
    FULL,
    GLOW,
    GREY,
    INK,
    PALE,
    bold,
    card,
    figure,
    grid,
    page,
    words,
)

COLOURS = "real"                         # the colour of the words is the kind of event


@figure("p9-14-check-which-chapter", size=(0.95 * FULL, 2.5), aspect="auto", kind="drawing",
        alt="Five numbered lines, each with an empty box. 1. A blue photon has lifted a chlorophyll, and a picosecond later it stands as low as after a red one. 2. One pigment is on the ground again, and its neighbour is excited. 3. The centre has lost an electron, and a carrier has one more. 4. Deep red light leaves a chlorophyll. 5. An excited chlorophyll suddenly lives a million times longer.")
def which(c):
    """P9, Chapter 14, fig:gma-check-chapter."""
    page(c, 0.95 * FULL, 2.5)
    events = (("A blue photon has lifted a chlorophyll. A picosecond later", "it stands as low as after a red one."), ("One pigment is on the ground again, and its neighbour", "is excited."),
              ("The centre has lost an electron, and a carrier", "has one more."), ("Deep red light leaves", "a chlorophyll."), ("An excited chlorophyll suddenly lives", "a million times longer."))
    for k, (a, b) in enumerate(events):
        y = 5.65 - 1.22 * k
        if k:
            c.segment((0.2, y + 0.61), (12.6, y + 0.61), color=PALE, width=0.8)
        words(c, 0.5, y, bold(str(k + 1)))
        words(c, 0.95, y + 0.23, a, pos="right")
        words(c, 0.95, y - 0.23, b, pos="right")
        card(c, 9.7, y - 0.36, 12.5, y + 0.36, color=GREY)


@figure("p9-14-leaf-beside-panel", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A table with three machines. Solar panels on a typical roof: about 10 percent, electricity, mean over a year. Panels with a powder in water: 0.76 percent at best, hydrogen, a test over months. A crop in the field: 1 to 2 percent, starch, wood or oil, one season.")
def beside(c):
    """P9, Chapter 14, fig:gma-panel-table. wikipediaphotosyntheticefficiency2026 and nishiyama2021."""
    page(c, FULL, 2.8)
    grid(c, (0.3, 4.4, 7.4, 10.6), 6.6, ("the machine", "of 100 parts", "the product", "over which time"),
         (("solar panels on a roof", bold("about 10"), "electricity", "a year, the mean"), (("panels with a", "powder in water"), (bold("0.76"), "at best"), "hydrogen", "a test of months"), ("a crop in the field", bold("1 to 2"), ("starch, wood,", "oil"), "one season")),
         1.6, first=1.3, colors={(0, 1): GLOW, (1, 1): GLOW, (2, 1): DONE})
    words(c, 6.7, 0.45, "Other products and other times: the numbers in the second column are no race.", color=GREY)


@figure("p9-14-check-fair-comparison", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three scraps of a newspaper with invented sentences. 1: At noon in June our panel makes 22 percent, and the field next to it makes 1 percent in a year. 2: Over one year the panel with its water splitter stores 9 percent as hydrogen, and the pond with algae gives 1 percent as hydrogen. 3: A leaf uses 85 percent of its photons, and a panel only 20 percent of the energy of sunlight.")
def fair(c):
    """P9, Chapter 14, fig:gma-check-fair. Invented."""
    page(c, FULL, 2.6)
    texts = (("At noon in June our", "panel makes 22 percent.", "The field next to it", "makes 1 percent", "in a year."), ("Over one year the panel", "with its water splitter", "stores 9 percent as", "hydrogen. The pond with", "algae stores 1 percent", "as hydrogen."),
             ("A leaf uses 85 percent", "of the photons that it", "absorbs. A panel uses", "only 20 percent of the", "energy of sunlight."))
    for k, rows in enumerate(texts):
        x = 0.25 + 4.42 * k
        c.polygon([(x, 0.55), (x + 4.1, 0.35), (x + 4.1, 5.35), (x, 5.35)], fill="#F6F3EA", color=INK, width=1.0, layer=BACK)
        c.segment((x + 0.25, 4.85), (x + 3.85, 4.85), color=INK, width=2.2)
        for i, s in enumerate(rows):
            words(c, x + 0.25, 4.25 - 0.62 * i, s, pos="right")
        words(c, x + 2.05, 5.85, bold(str(k + 1)))


@figure("p9-14-milestone-sheet", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="An empty sheet with four lines: the line of acetone and helium, the rate of quinine, the yield at 302 nanometres, the ruler that moves. Each line has empty boxes for the number, its unit, its doubt and the limit of the model.")
def milestone(c):
    """P9, Chapter 14, fig:gma-milestone."""
    page(c, FULL, 2.9)
    xs = (0.3, 4.1, 6.1, 8.0, 9.9)
    for x, s in zip(xs, ("", "number", "unit", "doubt", "limit of the model"), strict=True):
        if s:
            words(c, x, 6.75, bold(s), pos="right")
    for k, (a, b) in enumerate((("1. a line", "helium and acetone"), ("2. a rate", "meetings that count"), ("3. a yield", "light of 302 nm"), ("4. a ruler", "0.80 again"))):
        y = 5.6 - 1.45 * k
        words(c, xs[0], y + 0.24, bold(a), pos="right")
        words(c, xs[0], y - 0.24, b, pos="right", color=GREY)
        for x, w in zip(xs[1:], (1.7, 1.6, 1.6, 3.3), strict=True):
            card(c, x, y - 0.5, x + w, y + 0.5, color=GREY)
