"""F2, Chapter 12, fig:nbk-words-that-measure. A word that everybody reads in another way, and the entry that takes its place."""

from _f2_12 import ASK, hand, said, strike

from chb.figlib import FULL, figure

ROWS = [("warm", 0.95, "40 °C", "a thermometer in the water"), ("some water", 1.85, "50 mL", "a measuring jug"), ("a while", 1.2, "16:25 to 16:34", "the clock on the wall"),
        ("until dry", 1.45, "12.6 g on Thursday and on Friday", "the scale, twice"), ("washed well", 1.9, "two rinses, 15 mL each", "the jug again"),
        ("a white powder", 2.35, "grains of 1 mm, white, dry", "the eye and a ruler")]
HIGH = 0.7 + 0.6 * len(ROWS)


@figure("f2-12-words-that-measure", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A table with three columns: the word, the entry in its place, and what it takes. " + " ".join(f"{a}: {b}, {d}." for a, _, b, d in ROWS))
def words_that_measure(c):
    c.view(0, 13.46, 0, HIGH)
    top = HIGH - 0.66
    for x, s in ((0.2, "the word"), (3.8, "what stands in its place"), (9.3, "what it takes")):
        c.text((x, HIGH - 0.32), r"\strut\textbf{" + s + "}", pos="right", gap=0, size="small")
    c.segment((0.05, top), (13.4, top), width=0.9)
    for i, (a, w, b, d) in enumerate(ROWS):
        y = top - 0.3 - 0.6 * i
        hand(c, 0.2, y, a, size="small", color="mutedtext")
        strike(c, 0.13, 0.27 + w, y, colour=ASK)
        c.arrow((2.95, y), (3.6, y), width=0.9)
        hand(c, 3.8, y, b, size="small")
        said(c, 9.3, y, d, size="small")
        c.segment((0.05, y - 0.3), (13.4, y - 0.3), color="light", width=0.6)
