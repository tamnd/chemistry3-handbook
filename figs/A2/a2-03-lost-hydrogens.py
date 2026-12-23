"""A2, Chapter 3, fig:twp-lost. Chloromethane from 47 to 52, with each bar split into the ions that make it."""

from _a2_03 import C13, CL, FULL, INK, MASS, STRUT, figure, group, page, tint


@figure("a2-03-lost-hydrogens", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Six bars from 47 to 52 on a scale from 0 to 10 percent. The bars at 50 and 52 are cut and carry the numbers 100 "
            "and 33.1. The bar at 49 is a stack of CCl with chlorine 37 and CH2Cl with chlorine 35. The bar at 51 is a stack "
            "of CH2Cl with chlorine 37 and of the molecule with carbon 13, which almost reach the measured line.")
def lost_hydrogens(c):
    page(c, FULL, 3.0)
    x0, y0, high, top = 1.2, 1.3, 5.2, 10.0
    peaks = dict(group("CH3CL", 47, 48, 49, 50, 51, 52))
    r, q = CL / (1 - CL), C13 / (1 - C13)
    a = peaks[47]
    b = peaks[49] - r * a
    hc = peaks[48] - q * a
    FILL = {"C": "#E7C9A9", "CH": "white", "CH2": "#CF8A4B", "M": tint(MASS, 0.9), "?": "white"}
    parts = {47: [("C", a)], 48: [("CH", hc), ("C", q * a)], 49: [("C", r * a), ("CH2", b)], 50: [("M", 10.0)], 51: [("CH2", r * b), ("M", q * 99)], 52: [("M", 10.0)]}
    c.segment((x0, y0), (13.2, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y0 + high), color="ink", width=0.8)
    for h in range(0, 11, 2):
        c.tick((x0, y0 + high * h / top), (1, 0), length=5)
        c.text((x0 - 0.15, y0 + high * h / top), STRUT + str(h), pos="left", gap=0, color="mutedtext")
    for m in range(47, 53):
        x, low = x0 + 0.95 + 1.35 * (m - 47), 0.0
        for name, h in parts[m]:
            u, v = y0 + high * low / top, y0 + high * (low + h) / top
            c.polygon([(x - 0.4, u), (x + 0.4, u), (x + 0.4, v), (x - 0.4, v)], color="ink", width=0.8, fill=FILL[name])
            low += h
        if m in (50, 52):
            y = y0 + 0.86 * high
            c.polygon([(x - 0.55, y), (x + 0.55, y + 0.25), (x + 0.55, y + 0.45), (x - 0.55, y + 0.2)], color=None, fill="white")
            c.segment((x - 0.55, y), (x + 0.55, y + 0.25), color="ink", width=0.8)
            c.segment((x - 0.55, y + 0.2), (x + 0.55, y + 0.45), color="ink", width=0.8)
            c.text((x, y0 + high + 0.27), STRUT + ("100" if m == 50 else "33.1"))
        else:
            c.segment((x - 0.52, y0 + high * peaks[m] / top), (x + 0.52, y0 + high * peaks[m] / top), color=INK, width=2.2)
            c.text((x, y0 + high * peaks[m] / top + 0.27), STRUT + f"{peaks[m]:.2f}")
        c.text((x, y0 - 0.36), STRUT + str(m))
    c.text((5.2, 0.35), STRUT + "$m/z$")
    c.text((0.05, y0 + high + 0.42), STRUT + "percent", pos="right", gap=0)
    for k, (name, words) in enumerate((("C", "CCl$^+$"), ("CH", r"CHCl$^{\bullet+}$"), ("CH2", "CH$_2$Cl$^+$"), ("M", r"CH$_3$Cl$^{\bullet+}$"))):
        y = 5.6 - 0.62 * k
        c.polygon([(10.0, y - 0.18), (10.5, y - 0.18), (10.5, y + 0.18), (10.0, y + 0.18)], color="ink", width=0.8, fill=FILL[name])
        c.text((10.7, y), STRUT + words, pos="right", gap=0)
    c.segment((10.0, 3.12), (10.5, 3.12), color=INK, width=2.2)
    c.text((10.7, 3.12), STRUT + "measured", pos="right", gap=0)
