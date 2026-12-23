"""Q1, Chapter 2, fig:box-needle-over-metal. The needle of a scanning tunnelling microscope over a row of atoms. Not to scale with the wires."""

from _q1_02 import BACK, FILL, FULL, GREY, INK, KINETIC, PLUS, WALL, math, page, text, tint

from chb.figlib import figure

H = 2.8
R = 0.52


@figure("q1-02-needle-over-metal", size=(FULL, H), kind="apparatus",
        alt="A needle of atoms with one atom at its end stands over a flat row of atoms. Pale clouds around the end atom and around the row overlap in the gap. An arrow shows electrons that go down through the gap. A wire "
            "joins needle and metal over a battery and a meter for the current.")
def needle(c):
    page(c, FULL, H)
    x0, top = 5.5, 1.6
    row = [x0 + 2 * R * i for i in range(-4, 5)]
    end = top + R + 0.95 + R
    for x in row:                                                 # clouds first, then the atoms
        c.circle((x, top), R * 2.2, n=60, color=None, fill=tint(PLUS, 0.8), layer=BACK)
    c.circle((x0, end), R * 2.2, n=60, color=None, fill=tint(PLUS, 0.8), layer=BACK)
    c.path([(row[0] - R * 2.2, top), (row[-1] + R * 2.2, top), (row[-1] + R * 2.2, 0.3), (row[0] - R * 2.2, 0.3)], closed=True, color=None, fill="white", layer=BACK)
    atoms = [(x, top) for x in row] + [(x + R, top - R * math.sqrt(3)) for x in row[:-1]]
    tip = [(x0, end)] + [(x0 + s * R, end + R * math.sqrt(3)) for s in (-1, 1)] + [(x0 + 2 * s * R, end + 2 * R * math.sqrt(3)) for s in (-1, 0, 1)]
    for p in atoms:
        c.circle(p, R * 0.98, n=60, color=WALL, fill=tint(WALL, 0.62), width=0.8, layer=FILL)
    for p in tip:
        c.circle(p, R * 0.98, n=60, color=WALL, fill=tint(GREY, 0.5), width=0.8, layer=FILL)
    c.arrow((x0, end - R - 0.02), (x0, top + R + 0.04), color=KINETIC, width=2.0)
    text(c, x0 + 1.25, end - 0.35, "electrons", KINETIC, "right", gap=2)
    text(c, x0 - 1.25, end - 0.35, "gap, some 0.5 nm", INK, "left", gap=2)
    # the circuit
    xr = 11.6
    y1 = end + 2 * R * math.sqrt(3)
    c.path([(x0 + 3 * R, y1), (xr, y1), (xr, 5.1)], color=INK, width=1.0)
    c.path([(xr, 4.75), (xr, 3.55)], color=INK, width=1.0)
    c.path([(xr, 2.35), (xr, top), (row[-1] + R, top)], color=INK, width=1.0)
    c.segment((xr - 0.45, 5.1), (xr + 0.45, 5.1), color=INK, width=1.0)
    c.segment((xr - 0.25, 4.75), (xr + 0.25, 4.75), color=INK, width=2.4)
    text(c, xr - 0.5, 4.93, "small voltage", INK, "left", gap=3)
    c.circle((xr, 2.95), 0.6, n=60, color=INK, fill="white", width=1.0)
    text(c, xr, 2.95, "A", INK, size="normalsize")
    text(c, xr - 0.65, 2.95, "current", INK, "left", gap=3)
