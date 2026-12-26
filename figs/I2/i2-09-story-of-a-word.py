"""I2, Chapter 9, fig:hsb-story. The word and its critics from 1958 to 2026."""

from _i2_09 import HARD, METAL, STRUT, page, tint

from chb.figlib import FULL, figure

BOXES = (("1958", "class a", "and class b", "", False), ("1963", "Pearson: hard", "and soft", "", False), ("1983", "a number", "for hardness", "", False),
         ("2011", "a farewell", "in one field", "", True), ("2026", "a new scale", "from size", "and cloud", True))


@figure("i2-09-story-of-a-word", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Five boxes on a line of time. 1958: class a and class b. 1963: Pearson, hard and soft. 1983: a number for hardness. 2011: a farewell in one field. 2026: a new scale "
            "from size and cloud.")
def story(c):
    page(c, FULL, 1.5)
    years = [int(b[0]) for b in BOXES]
    assert years[-1] - years[0] == 68
    at = lambda y: 0.5 + 12.4 * (y - 1955) / 73
    c.arrow((0.2, 0.75), (13.3, 0.75), width=1.1)
    for k, (year, one, two, three, critic) in enumerate(BOXES):
        x, w = 0.1 + 2.68 * k, 2.52
        hue = HARD if critic else METAL
        c.rounded_rect(x, 1.55, x + w, 3.7, 0.1, color=hue, width=1.1, fill=tint(hue, 0.88) if critic else "white")
        c.text((x + w / 2, 3.4), STRUT + r"\textbf{" + year + "}", gap=0)
        for j, line in enumerate((one, two, three)):
            if line:
                c.text((x + w / 2, 2.92 - 0.43 * j), STRUT + line, gap=0)
        c.path([(x + w / 2, 1.55), (at(int(year)), 0.75)], color=hue, width=0.8)
        c.circle((at(int(year)), 0.75), 0.08, n=32, fill=hue, color=hue)
    for y in (1960, 1980, 2000, 2020):
        c.text((at(y), 0.32), str(y), gap=0, size="footnotesize", tick=True, color="mutedtext")
        c.segment((at(y), 0.68), (at(y), 0.82), width=0.8)
