"""A1, Chapter 12, fig:elc-silver-chloride. The coat gives a silver ion back, and takes one up."""

from _a1_12 import GREY, MINUS, SEA, SILVER, STRUT, ion, page, tint

from chb.figlib import FULL, figure

INK = "#4B5563"                                      # silver ions
SEAS = ((4.05, 1.25, 1), (4.75, 2.1, -1), (3.55, 2.35, -1), (5.55, 1.15, -1), (5.9, 2.55, 1), (4.35, 3.35, 1), (5.2, 3.55, -1), (6.05, 3.95, -1), (3.6, 4.15, -1), (5.0, 4.6, 1), (4.0, 4.95, -1),
        (5.9, 4.95, 1))


@figure("a1-12-silver-with-its-chloride", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Two pictures of a silver wire with a coat of silver and chloride ions in much potassium chloride. Left: a silver ion goes away, and an ion from the coat takes its place. Right: a new "
            "silver ion comes and goes onto the coat together with a chloride ion.")
def coat(c):
    page(c, FULL, 2.55)
    for x0, gives in ((0.1, True), (6.85, False)):
        c.polygon([(x0, 0.75), (x0 + 6.45, 0.75), (x0 + 6.45, 5.45), (x0, 5.45)], fill=tint(SEA, 0.9), color="light", width=0.8)
        c.polygon([(x0, 0.75), (x0 + 1.15, 0.75), (x0 + 1.15, 5.45), (x0, 5.45)], fill=SILVER, color="ink", width=0.8)
        for i in range(3):                           # the coat, silver and chloride in turn
            for j in range(11):
                x, y = x0 + 1.38 + 0.42 * i, 0.99 + 0.42 * j
                if gives and (i, j) == (2, 6):
                    c.circle((x, y), 0.2, n=24, color=GREY, width=0.8)
                    continue
                ion(c, x, y, 1 if (i + j) % 2 == 0 else -1, 0.2, ink=INK if (i + j) % 2 == 0 else None)
        for x, y, z in SEAS:
            if not gives and (x, y) in ((3.55, 2.35), (4.35, 3.35)):
                continue
            ion(c, x0 + x, y, z, 0.2)
        if gives:
            x, y = x0 + 1.38 + 0.84, 0.99 + 0.42 * 6
            ion(c, x0 + 3.3, 3.1, 1, 0.2, ink=INK, width=1.6)
            c.arrow((x + 0.25, y - 0.05), (x0 + 3.05, 3.2), color="ink", width=1.2)
            ion(c, x0 + 5.0, 2.85, 1, 0.2, ink=INK, width=1.6)
            c.arrow((x0 + 5.25, 2.95), (x0 + 6.75, 3.3), color="ink", width=1.4)
        else:
            x, y = x0 + 1.38 + 1.26, 0.99 + 0.42 * 5
            ion(c, x, y, 1, 0.2, ink=INK, width=1.6)
            ion(c, x, y - 0.42, -1, 0.2, width=1.6)
            ion(c, x0 + 4.4, 3.15, 1, 0.2, ink=INK, width=1.6)
            c.arrow((x0 + 4.15, 3.13), (x + 0.25, y), color="ink", width=1.4)
            c.arrow((x0 + 3.65, 2.35), (x + 0.25, y - 0.45), color=MINUS, width=1.2)
        c.text((x0 + 3.2, 5.9), STRUT + ("One silver ion is lost: the coat gives another." if gives else "One silver ion comes: it goes onto the coat."), size="footnotesize")
        c.text((x0 + 0.57, 0.38), STRUT + "silver", color="mutedtext")
        c.text((x0 + 1.8, 0.38), STRUT + "coat", color="mutedtext")
        c.text((x0 + 4.5, 0.38), STRUT + "potassium chloride", color="mutedtext")
