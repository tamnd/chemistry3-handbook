"""M3, Chapter 6, fig:jnc-summary. Five small pictures: foreign atoms, border, voltage, colour, count."""

from _m3_06 import (
    ATOM,
    BACK,
    ELECTRON,
    FILL,
    FULL,
    GLOW,
    HOLE,
    MAIN,
    MARK,
    N_SIDE,
    P_SIDE,
    VT,
    bands,
    card,
    dot,
    ev,
    figure,
    ion,
    lamp,
    mix,
    np,
    page,
    pl,
    say,
    tint,
    visible,
    wave,
)

COLOURS = "real"


@figure("m3-06-summary-junction", size=(FULL, 3.5), kind="drawing",
        alt="Five small pictures. Foreign atoms: phosphorus with an extra electron, boron with an electron hole. Border: a crystal with an empty zone and ions in it. Voltage: a small step in two bands, "
            "and an electron that goes over it. Colour: the gap of a mixture bends down over the colours. Count: ten electrons and five photons at a lamp.")
def summary(c):
    page(c, FULL, 3.5)
    for box, words in (((0.2, 4.6, 6.5, 8.7), "foreign atoms"), ((6.9, 4.6, 13.2, 8.7), "border"), ((0.2, 0.2, 4.35, 4.3), "voltage"),
                       ((4.65, 0.2, 8.8, 4.3), "colour"), ((9.1, 0.2, 13.2, 4.3), "count")):
        card(c, *box, r=0.1)
        say(c, (box[0] + box[2]) / 2, box[3] - 0.35, words)
    for x, name, words in ((1.8, "P", ("one electron", "more, n-type")), (4.9, "B", ("one electron", "hole, p-type"))):
        for dx, dy in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            c.segment((x, 6.75), (x + 0.95 * dx, 6.75 + 0.95 * dy), color=ATOM, width=1.4, layer=BACK)
            for s in (0.55, 0.75):
                if not (name == "B" and dx == 1 and s == 0.55):
                    c.circle((x + s * dx, 6.75 + s * dy), 0.06, color=ATOM, width=0.5, fill=ATOM, layer=MARK)
        c.circle((x, 6.75), 0.33, color=ATOM, width=1.1, fill=GLOW, layer=FILL)
        say(c, x, 6.75, name)
        say(c, x, 5.45, *words)
    dot(c, 2.4, 7.3, ELECTRON, r=0.13)
    dot(c, 5.45, 6.75, HOLE, r=0.11)
    x0, w, y0, h, mid = 7.3, 0.55, 6.1, 1.5, 10.05
    c.polygon([(x0, y0), (mid - 2 * w, y0), (mid - 2 * w, y0 + h), (x0, y0 + h)], color=None, fill=N_SIDE, layer=BACK)
    c.polygon([(mid + 2 * w, y0), (mid + 5 * w, y0), (mid + 5 * w, y0 + h), (mid + 2 * w, y0 + h)], color=None, fill=P_SIDE, layer=BACK)
    c.polygon([(x0, y0), (mid + 5 * w, y0), (mid + 5 * w, y0 + h), (x0, y0 + h)], color=ATOM, width=0.8, fill=None, layer=MAIN)
    c.segment((mid, y0 - 0.1), (mid, y0 + h + 0.1), color="ink", width=1.3)
    for i in range(5):
        ion(c, mid - (i + 0.5) * w, y0 + 0.4, 1, r=0.16)
        ion(c, mid + (i + 0.5) * w, y0 + 0.4, -1, r=0.16)
        if i > 1:
            dot(c, mid - (i + 0.5) * w, y0 + 1.1, r=0.11)
            dot(c, mid + (i + 0.5) * w, y0 + 1.1, HOLE, r=0.11)
    say(c, mid, 5.55, "empty zone: the carriers", "are gone, the ions stay")
    edge = bands(c, 0.6, 3.95, 1.45, 1.0, 0.35, 0.5, depth=0.35)
    for i in range(3):
        dot(c, 0.8 + 0.27 * i, 2.45 + 0.15, r=0.09)
        dot(c, 3.75 - 0.27 * i, 1.8 - 0.15, HOLE, r=0.09)
    c.path([(1.6, 2.68), (2.75, edge(2.75) + 0.24)], color=ELECTRON, width=1.2, arrow="->")
    say(c, 2.27, 0.65, f"{1000 * VT * np.log(10):.1f} mV: ten times")
    f = pl.Frame(c, (0, 1), (0, 3.6), box=(5.1, 1.2, 8.5, 3.45))
    for nm in range(400, 700, 6):
        a, b = f(0, ev(nm + 6)), f(1, ev(nm))
        c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], b[1] + 0.01), (a[0], b[1] + 0.01)], color=None, fill=tint(visible(nm + 3), 0.45), layer=BACK)
    f.axes(x="", y="", xticks=[], yticks=[])
    c.path([f(x, mix(x)) for x in np.linspace(0, 1, 60)], color="ink", width=1.6)
    say(c, 6.75, 0.65, "more indium, smaller gap")
    blue = visible(467)
    lamp(c, 11.15, 1.7, 0.9, blue, legs=0.2)
    for i in range(10):
        dot(c, 9.4 + 0.39 * i, 1.25, r=0.09)
    for i in range(5):
        d = i - 2
        wave(c, (11.15 + 0.25 * d, 2.8 - 0.07 * abs(d)), (11.15 + 0.65 * d, 3.6 - 0.14 * abs(d)), blue, n=2, size=0.07)
    say(c, 11.15, 0.65, "10 electrons, 5 photons")
