"""S13, Chapter 5, fig:fla-lab-three-lamps. What the box may show for three lamps, as a brightness from 0 to 3 at seven colours.
A sketch by the book from published spectra: a hot wire gives more light toward the red; a white LED has a peak near 450 nm, a dark
place near 480 nm and a wide band (hong2022); a sodium lamp with a thin gas has one line. Nobody has measured these bars."""

from _s13 import page
from _s13_lines import colour

from chb.figlib import FULL, figure

COLOURS = "real"
PLACES = (("violet", 415), ("blue", 450), ("blue green", 485), ("green", 530), ("yellow", 580), ("orange", 605), ("red", 650))
LAMPS = (("a lamp with a hot wire", (1, 1, 2, 2, 3, 3, 3)), ("a white LED lamp", (0, 3, 1, 3, 3, 2, 2)), ("a sodium lamp, thin gas", (0, 0, 0, 0, 3, 0, 0)))


@figure("s13-05-lab-three-lamps", size=(FULL, 2.45), kind="graph", aspect="auto",
        alt="Three small graphs of brightness from 0 to 3 at violet, blue, blue green, green, yellow, orange and red. The lamp with a hot wire has light at all seven, and it grows toward the red. "
            "The white LED lamp has a strong blue, a weak blue green and strong green and yellow. The sodium lamp has only yellow.")
def lamps(c):
    page(c, FULL, 2.45)
    for j, (name, bars) in enumerate(LAMPS):
        x0, y0, k = 0.75 + 4.25 * j, 1.75, 1.05
        for b in range(4):
            c.segment((x0, y0 + k * b), (x0 + 3.75, y0 + k * b), color="muted", width=0.35 if b else 0.8)
            c.label((x0, y0 + k * b), str(b), pos="left", size="footnotesize", gap=2, tick=True)
        for i, ((word, nm), b) in enumerate(zip(PLACES, bars)):
            x = x0 + 0.3 + 0.525 * i
            if b:
                c.path([(x - 0.18, y0), (x + 0.18, y0), (x + 0.18, y0 + k * b), (x - 0.18, y0 + k * b)], closed=True, color="ink", width=0.5, fill=colour(nm))
        c.text((x0 + 0.3, 1.4), r"\strut violet", gap=0, size="footnotesize")
        c.text((x0 + 0.3 + 0.525 * 6, 1.4), r"\strut red", gap=0, size="footnotesize")
        c.arrow((x0 + 1.0, 1.4), (x0 + 3.0, 1.4), color="muted", width=0.6)
        c.text((x0 + 1.85, 0.75), rf"\strut {name}", gap=0, size="small")
    c.text((0.35, 5.45), "brightness", pos="right", gap=0, size="small")
