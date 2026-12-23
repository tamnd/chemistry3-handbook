"""The three heating curves of S14, Chapter 12, used by a problem and by its solution.

The flat pieces stand at the melting and boiling points of data/S14/thirty-substances (naphthalene 80 and 218, sodium chloride
801 degrees Celsius). The slopes and the lengths are invented. The third curve is a drawing of a plastic: no flat piece, and a
small bend near 100 degrees, where polystyrene begins to flow.
"""

from _s14_12 import COLOUR, thirty, unknowns
from chb.figlib.physics import Frame

_rows = {r["substance"]: r for r in thirty() + unknowns()}
MELT, BOIL = _rows["naphthalene"]["melts_C"], _rows["naphthalene"]["gas_C"]
SALT = _rows["sodium chloride"]["melts_C"]
CURVES = (
    ("naphthalene", "small molecules", "molecular", (0, 300), [0, 100, 200, 300], [(0, 20), (1.6, MELT), (3.4, MELT), (5.6, BOIL), (8.9, BOIL), (10, 285)]),
    ("table salt", "ions", "ionic", (0, 1200), [0, 400, 800, 1200], [(0, 20), (4.2, SALT), (6.9, SALT), (10, 1130)]),
    ("polystyrene", "long molecules", "molecular", (0, 300), [0, 100, 200, 300], [(0, 20), (2.4, 82), (3.4, 104), (4.6, 124), (10, 235)]),
)


def draw(c, names):
    for k, (name, kind, tag, y, ticks, points) in enumerate(CURVES):
        x0 = 1.0 + 4.55 * k
        f = Frame(c, (0, 10), y, box=(x0, 0.7, x0 + 3.05, 3.85))
        colour = COLOUR[tag] if names else "#1F2937"
        f.axes("", "", xticks=[], yticks=ticks, yticklabels=[f"{t:,}".replace(",", "{,}") for t in ticks], over=(0.25, 0.25))
        for t in ticks[1:]:
            c.segment(f(0, t), f(10, t), color="muted", width=0.4)
        c.path([f(*p) for p in points], color=colour, width=1.8)
        c.text((x0 + 3.05, 0.6), "time", pos="below", gap=3, size="footnotesize")
        c.text((x0 - 0.75, 4.3), "$t$ (°C)", pos="right", gap=0, size="footnotesize")
        if names:
            c.text((x0 + 1.9, 4.95), r"\strut " + name, pos="center", color=colour)
            c.text((x0 + 1.9, 4.53), r"\strut " + kind, pos="center", size="footnotesize")
        else:
            c.text((x0 + 1.9, 4.6), str(k + 1), pos="center")
