"""O1, Chapter 1, fig:car-timeline. Six years of organic chemistry to scale, and the chapters of this volume."""

from _o1_01 import CENTRE, OUT, STRUT, page

from chb.figlib import FULL, figure

EVENTS = ((1828, "Wöhler: urea", "Chapter 1", 0), (1848, "Pasteur sorts", "Chapter 6", 1), (1870, "Markovnikov", "Chapter 10", 0),
          (1896, "Walden: inside out", "Chapter 8", 1), (1900, "Gomberg: three bonds", "Chapter 12", 0), (1935, "Hughes: two clocks", "Chapter 8", 1))


@figure("o1-01-timeline-1828-1935", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="A time line from 1820 to 1940. 1828 Wöhler makes urea, Chapter 1. 1848 Pasteur sorts crystals, Chapter 6. 1870 Markovnikov asks which side, Chapter 10. "
            "1896 Walden turns a molecule inside out, Chapter 8. 1900 Gomberg finds a carbon with three bonds, Chapter 12. 1935 Hughes and two clocks, Chapter 8.")
def timeline(c):
    page(c, FULL, 1.95)

    def at(year):
        return 0.45 + 12.2 * (year - 1820) / 120

    c.arrow((0.2, 2.45), (13.35, 2.45), width=1.1)
    for year in range(1820, 1941, 10):
        c.segment((at(year), 2.37), (at(year), 2.53), color="muted", width=0.7)
    for year, words, chapter, low in EVENTS:
        x, up = at(year), -1 if low else 1
        colour = OUT if low else CENTRE
        u = min(max(x, 1.2), 11.75)
        c.segment((x, 2.45), (x, 2.45 + 0.6 * up), color=colour, width=1.0)
        c.circle((x, 2.45), 0.09, n=24, fill=colour, color=colour)
        y = 4.25 if up > 0 else 1.6
        c.text((u, y), STRUT + rf"\textbf{{{year}}}", color=colour)
        c.text((u, y - 0.44), STRUT + words)
        c.text((u, y - 0.88), STRUT + chapter, color="mutedtext")
