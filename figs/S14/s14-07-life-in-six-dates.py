"""S14, Chapter 7, fig:rng-six-dates. Six dates from the life of Kathleen Lonsdale, to scale."""

from _s14 import MARK, page

from chb.figlib import FULL, figure

EVENTS = ((1903, "born in", "Newbridge", 0), (1929, "the paper on", "the flat ring", 0), (1931, "the ring with", "six Cl", 1),
          (1943, "a month", "in prison", 0), (1945, "in the Royal", "Society", 1), (1971, "died in", "London", 0))


@figure("s14-07-life-in-six-dates", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="A time line from 1900 to 1975. 1903 born in Newbridge; 1929 the paper on the flat ring; 1931 the ring with six chlorine atoms; 1943 a month "
            "in prison; 1945 in the Royal Society; 1971 died in London.")
def life(c):
    page(c, FULL, 2.0)

    def at(year):
        return 0.6 + 12.2 * (year - 1900) / 75

    c.arrow((0.2, 2.5), (13.3, 2.5), width=1.1)
    for year in range(1900, 1971, 10):
        c.segment((at(year), 2.42), (at(year), 2.58), color="muted", width=0.8)
        if year != 1930:
            c.text((at(year), 2.2), str(year), color="mutedtext", size="tiny")
    for year, a, b, low in EVENTS:
        x, up = at(year), -1 if low else 1
        colour = "#B45309" if low else MARK
        u = min(max(x, 1.1), 12.2)
        c.segment((x, 2.5), (x, 2.5 + 0.62 * up), color=colour, width=1.0)
        c.circle((x, 2.5), 0.09, fill=colour, color=colour)
        y = 4.3 if up > 0 else 1.62
        c.text((u, y), r"\strut " + str(year), color=colour)
        c.text((u, y - 0.45), r"\strut " + a, size="small")
        c.text((u, y - 0.86), r"\strut " + b, size="small")
