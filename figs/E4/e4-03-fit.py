"""E4, Chapter 3: what a misfit costs. A stiff seat, the curve of fit from eq:gst-fit, and the measured coefficients of
data/E4/forsterite-melt/extract/coefficients.csv."""

from _e4_gst import (
    BACK,
    BAD,
    FILL,
    FULL,
    GREY,
    INK,
    ION,
    MARK,
    OLIVINE,
    PALE,
    W,
    Plot,
    ball,
    bold,
    figure,
    math,
    np,
    page,
    radii,
    rect,
    share,
    table,
    ten,
    tint,
    way,
    words,
)


@figure("e4-03-a-stiff-seat", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Three drawings of a seat between six oxygens. Left, a guest that is too small, and arrows on the oxygens point inward. In the middle a guest that fits, without arrows. Right, a guest that is too large, and the arrows point outward.")
def stiff_seat(c):
    """E4, Chapter 3, fig:gst-stiff-seat."""
    page(c, FULL, 2.5)
    s = 190.0
    oxygen, seat = 140 / s, 72 / s
    ring = seat + oxygen
    for x, r, head, foot in ((2.3, 52, "too small", "pulled inward"), (6.73, 72, "it fits", "nobody moves"), (11.16, 92, "too large", "pushed outward")):
        y = 3.2
        bold(c, x, 6.0, head)
        words(c, x, 0.35, foot)
        move = (r - 72) / s * 0.5
        for k in range(6):
            a = math.radians(60 * k + 30)
            u, v = math.cos(a), math.sin(a)
            d = ring + 0.32
            p = (x + d * u, y + d * v)
            c.circle(p, oxygen * 0.86, color="#9CA3AF", fill="#EEF0F3", width=1.0, layer=BACK)
            if move:
                q = 0.38 * (1 if move > 0 else -1)
                way(c, (p[0] - q * u, p[1] - q * v), (p[0] + q * u, p[1] + q * v), color=BAD, width=1.8)
        ball(c, x, y, r / s, OLIVINE, k=0.5, layer=FILL)
        c.circle((x, y), seat, color=INK, width=1.0, dash="dashed", layer=MARK)
    words(c, W - 0.1, 0.02, "", pos="left")


def fit_axes(c, height, rows=(-9, 0), wide=(60, 140)):
    p = Plot(c, (1.35, 1.15, 13.2, 2.54 * height - 0.75), wide, rows)
    return p


@figure("e4-03-curve-of-fit", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The share that enters against the radius of the guest, on an axis where each step is a factor of ten. The model curve is flat near 72 pm and falls ever more steeply. Rings mark nickel, cobalt, iron, manganese, calcium at 0.046, strontium near one in ten thousand and barium near three in a billion.")
def curve_of_fit(c):
    """E4, Chapter 3, fig:gst-curve."""
    page(c, FULL, 3.2)
    p = fit_axes(c, 3.2, rows=(-10, 0.6), wide=(40, 140))
    for y in range(-10, 1, 2):
        p.level(y, color=PALE, width=0.6, dash="solid")
    p.axes(range(40, 141, 20), range(-10, 1, 2), "radius of the guest with six neighbours, pm", "share that enters, model", fy=lambda k: "1" if k == 0 else ten(k).replace("$", "$"))
    x = np.linspace(40, 140, 600)
    y = np.log10(share(x))
    keep = y > -10
    p.points(x[keep], y[keep], color=OLIVINE, width=2.0)
    size = radii(6)
    values = {}
    for name, dx, dy, pos in (("Ni", -2.2, -0.75, "center"), ("Fe", 1.4, 0.45, "center"), ("Mn", 1.6, 0.42, "right"), ("Ca", 1.8, 0.35, "right"), ("Sr", 1.8, 0.35, "right"), ("Ba", 1.5, 0.45, "right")):
        r = size[name, 2]
        values[name] = float(share(r))
        p.rings([r], [math.log10(values[name])], color=INK)
        p.text(r + dx, math.log10(values[name]) + dy, name, pos=pos)
    assert abs(values["Ca"] - 0.046) < 0.0005 and abs(values["Fe"] - 0.89) < 0.005 and 2.5e-9 < values["Ba"] < 3.5e-9 and 7.5e-5 < values["Sr"] < 8.5e-5
    p.upright(72, y1=0.1, color=GREY)
    p.text(73, -8.9, "the ideal size of the seat, 72 pm", pos="right", color=GREY)
    p.text(125, -1.0, "model: 150 GPa, 1300 °C", color=GREY)


@figure("e4-03-curve-against-measurement", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Measured coefficients of ten ions between olivine and melt against their radius, on an axis with steps of ten, with a model curve that has its top at 63 pm. Magnesium, cobalt, manganese, cadmium, calcium and strontium lie on the curve. Nickel lies a little above it, copper and zinc below it, and barium far above it.")
def measured(c):
    """E4, Chapter 3, fig:gst-measured."""
    page(c, FULL, 3.4)
    p = fit_axes(c, 3.4, rows=(-9, 1), wide=(50, 140))
    for y in range(-8, 1, 2):
        p.level(y, color=PALE, width=0.6, dash="solid")
    p.axes(range(60, 141, 20), range(-8, 1, 2), "radius with six neighbours, pm", "crystal over melt", fy=lambda k: "1" if k == 0 else ten(k))
    top = 1.7
    curve = lambda r: top * share(r, 63, 143, 1590)                         # noqa: E731
    x = np.linspace(50, 140, 600)
    y = np.log10(curve(x))
    p.points(x[y > -9], y[y > -9], color=OLIVINE, width=1.8)
    off = {"Cu", "Zn", "Ni", "Ba"}
    where = {"Ni": (-1.5, 0.4, "left"), "Mg": (0.9, 0.55, "center"), "Cu": (-1.4, -0.35, "left"), "Zn": (1.6, -0.42, "right"), "Co": (3.0, 0.42, "center"), "Mn": (1.5, 0.35, "right"),
             "Cd": (1.5, 0.35, "right"), "Ca": (1.5, 0.35, "right"), "Sr": (1.5, 0.35, "right"), "Ba": (0, 0.65, "center")}
    for r in table("forsterite-melt", "coefficients.csv"):
        name, pm, d, u = r["ion"], float(r["radius_pm"]), float(r["coefficient"]), float(r["u"])
        a, b = math.log10(d - u), math.log10(d + u)
        if b - a > 0.1:
            c.segment(p.at(pm, a), p.at(pm, b), color=INK, width=1.0)
        color = BAD if name in off else INK
        c.point(p.at(pm, math.log10(d)), color=color, r=2.6)
        dx, dy, pos = where[name]
        p.text(pm + dx, math.log10(d) + dy, rf"\textbf{{{name}}}" if name in off else name, pos=pos, color=color)
        if name not in off:
            assert abs(math.log10(d / float(curve(pm)))) < 0.37, (name, d, float(curve(pm)))
    p.text(110, -6.75, "model curve of the authors:", pos="left", color=GREY)
    p.text(110, -7.4, "top at 63 pm, 143 GPa", pos="left", color=GREY)


@figure("e4-03-nickel-and-its-extra", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="A table with arrows for magnesium and nickel. By their size both ions fit the seat, and there is no arrow. By their electrons magnesium has no arrow, and nickel has one that points to the crystal, with the words 10 kilojoules per mole or less.")
def nickel(c):
    """E4, Chapter 3, fig:gst-nickel."""
    page(c, FULL, 1.8)
    bold(c, 4.4, 4.15, "by its size")
    bold(c, 10.2, 4.15, "by its electrons")
    for y, name, size in ((2.75, "Mg", "72 pm"), (0.95, "Ni", "69 pm")):
        rect(c, 0.1, y - 0.8, W - 0.1, y + 0.8, color=None, fill="#F3F4F6", layer=BACK)
        ball(c, 1.0, y, 0.58 if name == "Mg" else 0.555, ION[name], name, k=0.55)
        words(c, 4.4, y + 0.25, f"{size}: it fits")
        words(c, 4.4, y - 0.25, "no arrow", color=GREY)
    words(c, 10.2, 3.0, "no d electrons, no gain")
    words(c, 10.2, 2.5, "no arrow", color=GREY)
    way(c, (12.6, 1.2), (7.8, 1.2), color=ION["Ni"], width=3.0)
    words(c, 10.2, 0.6, "to the crystal, 10 kJ/mol or less")


@figure("e4-03-check-read-the-curve", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The model curve with equal steps on both axes, from 50 to 110 pm. It has its top, 1, at 72 pm and falls on both sides. A mark X stands on it at 90 pm, where the share is about 0.3.")
def read_the_curve(c):
    """E4, Chapter 3, fig:gst-read-the-curve."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.35, 1.15, 13.2, 6.1), (40, 120), (0, 1.05))
    for y in (0.2, 0.4, 0.6, 0.8, 1.0):
        p.level(y, color=PALE, width=0.6, dash="solid")
    for x in range(50, 120, 10):
        p.upright(x, color=PALE, width=0.6, dash="solid")
    p.axes(range(40, 121, 10), (0, 0.2, 0.4, 0.6, 0.8, 1.0), "radius of the guest, pm", "share that enters, model", fy="{:.1f}")
    p.curve(share, color=OLIVINE, width=2.0)
    v = float(share(90))
    p.rings([90], [v], color=INK, r=2.4)
    p.text(91.5, v + 0.05, r"\textbf{X}", pos="right")
    print(f"X at 90 pm: {v:.3f}")
