"""The staircase from uranium-238 to lead-206 on the map of nuclides, for all chapters of P10. Chapter 3 owns it.

    CHAIN                                       the 15 stairs from uranium-238: name, short name, protons, neutrons, step (a or b), half-life in words, in seconds
    stairs(c, (x0, y0, x1, y1), upto=15)        draws the staircase in a frame in centimetres, the first `upto` stairs in colour
    small_map(c, (x0, y0, x1, y1))              a small picture of the whole map with a frame around the corner of the staircase

Neutrons go to the right and protons go up. An alpha step (yellow) goes two down and two to the left, a beta step (blue) one up and one to the left. The
half-lives in seconds come from data/P10/nuclides. Side ways with less than one decay in a thousand are left out.
"""

from _p10_clk import ALPHA, BACK, BETA, FILL, GREY, INK, MARK, PALE, STABLE, np, rect, table, tint, words

STEPS = (("uranium-238", "U-238", "a", "4.468 billion years"), ("thorium-234", "Th-234", "b", "24.16 days"), ("protactinium-234m", "Pa-234", "b", "1.159 minutes"),
         ("uranium-234", "U-234", "a", "245,500 years"), ("thorium-230", "Th-230", "a", "75,580 years"), ("radium-226", "Ra-226", "a", "1600 years"),
         ("radon-222", "Rn-222", "a", "3.822 days"), ("polonium-218", "Po-218", "a", "3.097 minutes"), ("lead-214", "Pb-214", "b", "27.06 minutes"),
         ("bismuth-214", "Bi-214", "b", "19.71 minutes"), ("polonium-214", "Po-214", "a", "163.5 microseconds"), ("lead-210", "Pb-210", "b", "22.20 years"),
         ("bismuth-210", "Bi-210", "b", "5.012 days"), ("polonium-210", "Po-210", "a", "138.4 days"), ("lead-206", "Pb-206", "", "stable"))
ROWS = {r["nuclide"]: r for r in table("nuclides", "nuclides.csv")}
CHAIN = [(name, short, int(ROWS[name]["z"]), int(ROWS[name]["n"]), step, words_, float(ROWS[name]["half_life_s_of_service"]) if step else None)
         for name, short, step, words_ in STEPS]
ELEMENTS = {92: "U", 91: "Pa", 90: "Th", 89: "Ac", 88: "Ra", 87: "Fr", 86: "Rn", 85: "At", 84: "Po", 83: "Bi", 82: "Pb"}


def place(frame, n, z):
    x0, y0, x1, y1 = frame
    return x0 + (n - 123) / 24 * (x1 - x0), y0 + (z - 81.4) / 11.2 * (y1 - y0)


def stairs(c, frame, upto=15, r=0.27, axes=True):
    """The staircase. Each disc has its mass number, and the rows have the signs of the elements. With axes=False only the discs and arrows."""
    x0, y0, x1, y1 = frame
    for z, sign in ELEMENTS.items() if axes else ():
        y = place(frame, 0, z)[1]
        c.segment((x0, y), (x1, y), color="#ECEEF1", width=0.6, layer=BACK)
        words(c, x0 - 0.2, y, f"{sign} {z}", pos="left", size="footnotesize", color=INK if any(s[2] == z for s in CHAIN) else GREY)
    if axes:
        for n in range(124, 147, 2):
            words(c, place(frame, n, 82)[0], y0 - 0.3, str(n), size="footnotesize", tick=True)
    for k, (_, _, z, n, step, _, _) in enumerate(CHAIN):
        p = place(frame, n, z)
        on = k < upto
        color = {"a": ALPHA, "b": BETA, "": STABLE}[step] if on else PALE
        c.circle(p, r, color=color, fill=tint(color, 0.8) if step else tint(STABLE, 0.45 if on else 0.85), width=1.3, layer=MARK)
        if axes:
            words(c, *p, str(z + n), size="footnotesize", color=INK if on else GREY)
        if step:
            q = place(frame, *((n - 2, z - 2) if step == "a" else (n - 1, z + 1)))
            d = np.array(q) - np.array(p)
            d = d / np.hypot(*d) * (r + 0.03)
            c.arrow(tuple(np.array(p) + d), tuple(np.array(q) - d), color=color if k + 1 < upto else PALE, width=1.5)


def small_map(c, frame):
    """The band of the known nuclides, drawn from a smooth line and not from a table, and a frame around the staircase."""
    x0, y0, x1, y1 = frame
    a = np.arange(1, 296)
    z = a / (1.98 + 0.0155 * a ** (2 / 3))                                    # the line of the most strongly bound nuclei for a given mass number
    n = a - z
    wide = 1.2 + 11 * np.sin(np.pi * np.clip(a / 320, 0, 1))

    def at(u, v):
        return x0 + u / 190 * (x1 - x0), y0 + v / 122 * (y1 - y0)

    c.polygon([at(max(u - w, 0), v + w) for u, v, w in zip(n, z, wide / 2, strict=True)] + [at(u + w, max(v - w, 0)) for u, v, w in zip(n[::-1], z[::-1], wide[::-1] / 2, strict=True)],
              fill="#C9CED6", color=None, layer=FILL)
    c.segment((x0, y0), (x1, y0), color=GREY, width=0.8)
    c.segment((x0, y0), (x0, y1), color=GREY, width=0.8)
    (u0, v0), (u1, v1) = at(121, 80), at(149, 94)
    rect(c, u0, v0, u1, v1, color="#BE123C", width=1.4, layer=MARK)
