"""F4, Chapter 1, fig:nam-timeline. Six years in the history of names, to scale."""

from _f4_names import COUNT, MARK, STRUT, page

from chb.figlib import FULL, figure

EVENTS = ((1787, "the method", "of Paris", 0), (1892, "Geneva: carbon", "compounds", 0), (1919, "Stock writes on", "inorganic names", 1),
          (1965, "the CAS register", "of numbers", 1), (2004, "PubChem", "opens", 1), (2005, "InChI: a name", "for computers", 0))


@figure("f4-01-timeline-names", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="A time line from 1780 to 2020. 1787 the method of Paris; 1892 Geneva, carbon compounds; 1919 Stock writes on names in "
            "inorganic chemistry; 1965 the CAS register of numbers; 2004 PubChem opens; 2005 InChI, a name for computers.")
def timeline_names(c):
    page(c, FULL, 2.0)

    def at(year):
        return 0.5 + 12.3 * (year - 1780) / 240

    c.arrow((0.2, 2.5), (13.35, 2.5), width=1.1)
    for year in range(1800, 2001, 50):
        c.segment((at(year), 2.42), (at(year), 2.58), color="muted", width=0.8)
        c.text((at(year), 2.18), str(year), color="mutedtext", size="tiny")
    for year, a, b, low in EVENTS:
        x, up = at(year), -1 if low else 1
        colour = COUNT if low else MARK
        u = min(max(x, 1.15), 12.0)
        c.segment((x, 2.5), (x, 2.5 + 0.62 * up), color=colour, width=1.0)
        c.circle((x, 2.5), 0.09, fill=colour, color=colour)
        y = 4.3 if up > 0 else 1.65
        c.text((u, y), STRUT + str(year), color=colour)
        c.text((u, y - 0.45), STRUT + a)
        c.text((u, y - 0.88), STRUT + b)
