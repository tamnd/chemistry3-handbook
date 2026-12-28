"""E3, Chapter 10: area and rise against the size, the way of a drop in a glass, stiffness against the share of oil, and two problems."""

from _e3_10 import (
    COMPUTED,
    FAT,
    FULL,
    GREY,
    INK,
    INVENTED,
    MAYO,
    PLATE,
    PROTEIN,
    WATER,
    Plot,
    figure,
    math,
    np,
    page,
    words,
)

G = 9.81


def rise(d, drho, eta):
    """The speed in m/s of a drop of the diameter d (m) after Stokes."""
    return d**2 * drho * G / (18 * eta)


def log_axes(p, xs, ys, xlabel, ylabel):
    c = p.c
    x0, y0, x1, y1 = p.frame
    for x, name in xs:
        u = p.at(math.log10(x), p.ys[0])
        c.segment(u, (u[0], u[1] - 0.09), color="ink", width=0.6)
        c.text((u[0], u[1] - 0.32), "\\strut " + name, size="footnotesize", tick=True)
    for y, name in ys:
        u = p.at(p.xs[0], math.log10(y))
        c.segment(u, (u[0] - 0.09, u[1]), color="ink", width=0.6)
        c.text((u[0] - 0.16, u[1]), name, pos="left", gap=0, size="footnotesize", tick=True)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.text(((x0 + x1) / 2, y0 - 0.78), "\\strut " + xlabel)
    c.text((x0 - 0.1, y1 + 0.32), "\\strut " + ylabel, pos="right", gap=0)


SIZES = ((0.3, "0.3"), (1, "1"), (3, "3"), (10, "10"), (30, "30"))


@figure("e3-10-area-against-size", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A straight falling line. Across: the diameter of the drops from 0.3 to 30 micrometres, in steps of ten. Upward: the area of 100 millilitres of oil from 10 to 3000 square metres, in steps of ten. Dots at 1 micrometre and 600, 3 micrometres and 200, 10 micrometres and 60 square metres.")
def area_size(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.15, 12.9, 6.6), (math.log10(0.3), math.log10(30)), (1, math.log10(3000)))

    def f(d):
        return 6 * 100e-6 / (d * 1e-6)
    x = np.linspace(*p.xs, 50)
    p.points(x, [math.log10(f(10**u)) for u in x], COMPUTED, 2.4)
    log_axes(p, SIZES, ((10, "10"), (30, "30"), (100, "100"), (300, "300"), (1000, "1000"), (3000, "3000")), "diameter of the drops / µm", "area of 100 mL of oil / $\\mathrm{m^2}$")
    for d, a in ((1, 600), (3, 200), (10, 60)):
        assert abs(f(d) - a) < 1e-6
        c.point(p.at(math.log10(d), math.log10(a)), color=INK, r=3.0)
        p.text(math.log10(d) + 0.04, math.log10(a) + 0.12, f"{d} µm, ${a}\\ \\mathrm{{m^2}}$", pos="right")


@figure("e3-10-rise-against-size", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A straight rising line. Across: the diameter of the drop from 0.3 to 30 micrometres, in steps of ten. Upward: the way in an hour from 0.001 to 10 centimetres, in steps of ten. Dots at 1 micrometre and 0.016, 3 micrometres and 0.14, 10 micrometres and 1.6 centimetres.")
def rise_size(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.15, 12.9, 6.6), (math.log10(0.3), math.log10(30)), (-3, math.log10(15)))

    def f(d):
        return rise(d * 1e-6, 80, 1.0e-3) * 3600 * 100
    x = np.linspace(*p.xs, 50)
    p.points(x, [math.log10(f(10**u)) for u in x], COMPUTED, 2.4)
    log_axes(p, SIZES, ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")), "diameter of the drop / µm", "way in an hour / cm")
    for d, a in ((1, "0.016"), (3, "0.14"), (10, "1.6")):
        assert abs(f(d) / float(a) - 1) < 0.03, f(d)
        c.point(p.at(math.log10(d), math.log10(f(d))), color=INK, r=3.0)
        p.text(math.log10(d) + 0.05, math.log10(f(d)) - 0.12, f"{d} µm, {a} cm", pos="right")


@figure("e3-10-drop-that-rises", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three straight lines from zero. Across: the time from 0 to 24 hours. Upward: the height of a drop from 0 to 8 centimetres, which is the top of the glass. The drop of 10 micrometres is at the top after 5.1 hours, the one of 5 micrometres after 20 hours, and the one of 1 micrometre has risen 0.4 centimetres after a day.")
def drop_rises(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.2, 1.15, 11.6, 6.5), (0, 24), (0, 8))
    p.axes(range(0, 25, 4), range(0, 9, 2), "time / h", "height of the drop / cm")
    p.level(8, color=GREY)
    p.text(12, 7.62, "top of the glass", color=GREY)
    for d, color, dash in ((10, COMPUTED, "solid"), (5, PROTEIN, "solid"), (1, WATER, "solid")):
        v = rise(d * 1e-6, 80, 1.0e-3) * 3600 * 100
        t = min(24, 8 / v)
        p.points([0, t], [0, v * t], color, 2.4, dash)
        if d > 1:
            c.point(p.at(t, 8), color=color, r=3.0)
    assert abs(8 / (rise(10e-6, 80, 1e-3) * 360000) - 5.1) < 0.05 and abs(8 / (rise(5e-6, 80, 1e-3) * 360000) - 20.4) < 0.1 and abs(rise(1e-6, 80, 1e-3) * 360000 * 24 - 0.38) < 0.01
    p.text(4.6, 5.2, "10 µm", pos="right", color=COMPUTED)
    p.text(14.6, 5.0, "5 µm", pos="right", color=PROTEIN)
    p.text(24.3, 0.4, "1 µm", pos="right", color=WATER)


@figure("e3-10-stiff-against-share", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Across: the share of oil from 0 to 90 percent. Upward: stiffness, without numbers. The line lies at zero up to about 64 percent and then rises steeply. The part on the left has the name liquid, the part on the right has the name stands. A dashed upright line marks 64 percent.")
def stiff(c):
    page(c, FULL, 2.8)
    p = Plot(c, (0.9, 1.15, 12.9, 6.35), (0, 90), (0, 1))
    p.axes(range(0, 91, 10), (), "share of oil by volume / \\%", "stiffness (no numbers)")
    p.room(64, 90, FAT, 0.88)
    x = np.linspace(64, 88, 60)
    y = 0.96 * ((x - 64) * x) / ((88 - 64) * 88)                    # the form of Mason's rule for equal drops: phi (phi - 0.64)
    p.points([0, 64], [0.008, 0.008], COMPUTED, 2.6)
    p.points(x, np.maximum(y, 0.008), COMPUTED, 2.6)
    p.upright(64, 0, 0.93)
    p.text(32, 0.5, "a liquid: the drops move past each other")
    p.text(71, 0.82, "it stands")
    p.text(63, 0.82, r"64 \%", pos="left")


@figure("e3-10-problem-overrun", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three times the same tub on a scale. Empty: 40 grams. Full of the mix: 590 grams. Full of the ice cream: 370 grams.")
def overrun(c):
    page(c, FULL, 2.7)
    for k, (name, mass, fill) in enumerate((("empty", 40, None), ("full of the mix", 590, MAYO), ("full of the ice cream", 370, "#F9E3E8"))):
        x = 2.25 + 4.48 * k
        low = 2.45
        body = [(x - 1.1, low), (x + 1.1, low), (x + 1.4, low + 2.9), (x - 1.4, low + 2.9)]
        if fill:
            c.polygon(body, fill=fill, color=None, layer=PLATE)
        if k == 2:
            for u, v, r in ((-0.6, 0.5, 0.12), (0.3, 0.9, 0.16), (-0.3, 1.5, 0.14), (0.7, 1.7, 0.11), (-0.9, 2.2, 0.13), (0.2, 2.3, 0.15), (0.8, 0.4, 0.1), (-0.85, 1.2, 0.1), (0.95, 2.5, 0.12), (-0.25, 0.75, 0.09)):
                c.circle((x + u, low + v), r, n=20, color=GREY, fill="white", width=0.8)
        c.path([body[3], body[0], body[1], body[2]], color=INK, width=1.5)
        c.segment(body[3], body[2], color=INK if fill else GREY, width=0.8)
        c.polygon([(x - 1.7, low - 0.18), (x + 1.7, low - 0.18), (x + 1.7, low - 0.02), (x - 1.7, low - 0.02)], color=INK, fill="#D1D5DB", width=0.9)
        c.rounded_rect(x - 1.75, 1.2, x + 1.75, low - 0.2, 0.12, color=INK, fill="#E5E7EB", width=1.1)
        c.rounded_rect(x - 0.95, 1.38, x + 0.95, 2.08, 0.06, color=INK, fill="white", width=0.8)
        words(c, x, 1.73, f"{mass} g")
        words(c, x, 0.65, name)
        if k == 1:
            words(c, x, 6.1, "the same tub")
    assert abs((590 - 370) / (370 - 40) - 2 / 3) < 1e-9


@figure("e3-10-problem-two-creams", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two straight lines from zero. Across: the time from 0 to 7 days. Upward: the way of a drop from 0 to 18 centimetres. The upper line, A, reaches 16.6 centimetres after three days. The lower line, B, reaches 0.6 centimetres after seven days.")
def two_creams(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.2, 1.15, 12.2, 6.8), (0, 7), (0, 18))
    p.axes(range(0, 8), range(0, 19, 2), "time / days", "way of the drop / cm")
    va, vb = (rise(d * 1e-6, 110, 1.5e-3) * 86400 * 100 for d in (4, 0.5))
    assert abs(va - 5.5) < 0.05 and abs(3 * va - 16.6) < 0.06 and abs(7 * vb - 0.6) < 0.02 and abs(va / vb - 64) < 1e-6
    p.points([0, 3], [0, 3 * va], COMPUTED, 2.4)
    p.points([0, 7], [0, 7 * vb], PROTEIN, 2.4)
    for t in (1, 2, 3):
        p.level(t * va, 0, t, width=0.6)
        p.upright(t, 0, t * va, width=0.6)
    c.point(p.at(3, 3 * va), color=COMPUTED, r=3.0)
    c.point(p.at(7, 7 * vb), color=PROTEIN, r=3.0)
    p.text(3.12, 3 * va, "A: 16.6 cm after 3 days", pos="right")
    p.text(6.95, 7 * vb + 1.0, "B: 0.6 cm after 7 days", pos="left")


@figure("e3-10-lab-height-against-time", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Invented points as open rings. Across: the time after stirring from 0 to 40 minutes. Upward: h divided by H from 0 to 1. Cup A: 0.1 at 1 minute, 0.25 at 2, 0.55 at 5, 0.8 at 10, 0.92 at 20 and 0.96 at 40 minutes. Cup B: zero up to 5 minutes, then 0.05, 0.15 and 0.3. A dashed line at one half meets the line of A at 4.5 minutes.")
def lab_time(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.2, 1.15, 12.2, 6.5), (0, 42), (0, 1))
    p.axes(range(0, 41, 5), (0, 0.25, 0.5, 0.75, 1), "time after stirring / min", "$h/H$")
    t = (0, 1, 2, 5, 10, 20, 40)
    a, b = (0, 0.1, 0.25, 0.55, 0.8, 0.92, 0.96), (0, 0, 0, 0, 0.05, 0.15, 0.3)
    half = float(np.interp(0.5, a, t))
    assert abs(half - 4.5) < 1e-9
    for y, dash in ((a, "solid"), (b, "dashed")):
        p.points(t, y, GREY, 1.2, dash)
        p.dots(t[1:], y[1:], 2.6, INVENTED, True)
    p.level(0.5, 0, half, PROTEIN, 1.2)
    p.upright(half, 0, 0.5, PROTEIN, 1.2)
    p.text(5.6, 0.42, "one half of the oil is back: 4.5 min", pos="right", color=PROTEIN)
    p.text(30, 0.87, "cup A, without mustard")
    p.text(30, 0.12, "cup B, with mustard")
    p.text(41.5, 0.62, "all points are invented", pos="left", color=GREY)
