"""F4, Chapter 11, fig:han-wavy. What a wedge, a plain line and a wavy line say about a centre."""

from _f4_06 import bond, clear, group, polar, unit
from _f4_11 import centre, drawn, note, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-wavy-line", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="Lactic acid three times. With OH on a full wedge: S. With OH on a plain line: the drawing says nothing. With OH on a wavy line: not known, or "
            "both. At the right a double bond with one wavy line at its end: E or Z not known, or both.")
def wavy(c):
    page(c, FULL, 2.05)
    y = 3.35
    g = {"COOH": (30, "-"), "CH3": (150, "-")}
    centre(c, (1.7, y), {**g, "OH": (242, "w"), "H": (298, "h")}, drawn({**g, "OH": (242, "w"), "H": (298, "h")}), size=0.95, ranks=False)
    hand = drawn({**g, "OH": (242, "w"), "H": (298, "h")})
    for x, kind in ((5.0, "-"), (8.3, "~")):
        for name, (a, k) in {**g, "OH": (270, kind)}.items():
            end = (x, y) + polar(a, 0.95)
            box = group(c, end, name, "left" if 90 < a < 270 else "right")
            bond(c, (x, y), end - clear(end, (x, y), box) * unit(end - (x, y)), k)
    x = 11.65
    for d in (0.075, -0.075):
        c.segment((x - 0.5, y + d), (x + 0.5, y + d), width=1.0)
    for s, a, name, k in ((-0.5, 120, "CH3", "-"), (0.5, 60, "CH3", "~"), (-0.5, 240, "H", "-"), (0.5, 300, "H", "-")):
        p = (x + s, y)
        end = p + polar(a, 0.9)
        box = group(c, end, name, "left" if s < 0 else "right")
        bond(c, p, end - clear(end, p, box) * unit(end - p), k)
    for x, a, b in ((1.7, rf"\emph{{{hand}}}", "this one"), (5.0, "nothing said", "about the hand"), (8.3, "not known,", "or both hands"),
                    (11.65, "not known,", r"or both \emph{E} and \emph{Z}")):
        note(c, (x, 0.95), a, "ink")
        note(c, (x, 0.45), b)
