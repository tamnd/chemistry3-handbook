"""E2, Chapter 13: the row of glasses of the lab, the page of the summary, and pictures for problems."""

from _e2_13 import (
    BACK,
    COMPUTED,
    DIRT,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LINE,
    STUFF,
    WATER,
    Plot,
    bottle,
    figure,
    glass,
    ground,
    machine,
    math,
    mix,
    np,
    page,
    rect,
    rows,
    rule,
    sheet,
    spread,
    table,
    way,
    words,
)

COLOURS = "real"


@figure("e2-13-lab-row-of-glasses", size=(FULL, 2.5), kind="apparatus",
        alt="Eleven cups in a row. Cup 1 is violet blue, cup 2 paler, cup 3 paler still, and cups 4 to 7 are drawn without a colour and with a question mark. An arrow over cups 1 to 7 says: each has a third of the one before. Cups 8 to 11 have tap water. The numbers are under the cups.")
def lab(c):
    page(c, FULL, 2.5)
    ground(c, 0.2, 13.26, 1.5, "#A8A29E")
    for k in range(11):
        x = 0.95 + 1.13 * k + (0.35 if k > 6 else 0)
        fill = mix("#5B4BA8", 1 - 0.75 / 3**k) if k < 3 else mix("#BAE6FD", 0.7)
        glass(c, x, 1.5, 0.92, 1.35, 0.72, fill, "#64748B")
        if 3 <= k < 7:
            words(c, x, 1.98, "?", GREY)
        c.rounded_rect(x - 0.24, 1.0, x + 0.24, 1.4, 0.05, fill="#FEF9C3", color=GREY, width=0.7)
        words(c, x, 1.19, str(k + 1), size=FINE)
    for k in range(6):
        a = 0.95 + 1.13 * k
        c.path([(a + 0.2, 3.15), (a + 0.56, 3.55), (a + 0.93, 3.2)], color=COMPUTED, width=1.2, arrow="->", smooth=True)
    words(c, 4.35, 4.15, "50 mL into the next cup, with 100 mL of water", COMPUTED)
    words(c, 4.35, 5.4, r"\textbf{each cup has a third of the one before}")
    words(c, 10.95, 5.4, r"\textbf{tap water only}")
    c.path([(9.0, 3.3), (9.0, 3.5), (12.95, 3.5), (12.95, 3.3)], color=WATER, width=1.1)
    words(c, 10.95, 4.15, "blanks", WATER)
    words(c, 6.73, 0.45, "the numbers are on the bottom, and nobody sees them", GREY, size=FINE)


@figure("e2-13-summary-trace", size=(FULL, 3.6), kind="drawing",
        alt="A table with five stops from top to bottom. The place and the day: the sample is not the field; many samples and a good plan show it. The bottle and the hand: dirt gets in; the field blank shows it. The bench: dirt and lost substance; the bench blank and a sample with a known amount show it. The instrument: noise; seven blanks show it and give the limit. The desk: a number typed in for a gap; a range shows it.")
def summary(c):
    page(c, FULL, 3.6)
    for x, t in ((3.95, "where"), (6.35, "what can go wrong"), (10.15, "what shows it")):
        words(c, x, 8.6, rf"\textbf{{{t}}}", GREY, pos="right")
    stops = ((("the place", "and the day"), ("a gram is not a hill,", "a day is not a year"), ("many samples,", "a plan for the question")),
             (("the bottle", "and the hand"), ("dirt that was not", "in the river"), ("the field blank,", "the trip blank")),
             (("the bench", ""), ("dirt of the room,", "part of it gets lost"), ("the bench blank,", "a known amount")),
             (("the instrument", ""), ("it jumps, and near zero", "all looks the same"), ("seven blanks:", "the detection limit")),
             (("the desk", ""), ("a number typed in", "for a gap"), ("the mean as a range,", "limit beside each value")))
    for k, (name, wrong, shows) in enumerate(stops):
        y = 7.6 - 1.55 * k
        c.rounded_rect(3.75, y - 0.62, 13.2, y + 0.62, 0.12, fill=mix("#92400E", 0.93) if k % 2 == 0 else "white", color=mix("#6B7280", 0.5), width=0.7, layer=BACK)
        for x, said, color in ((3.95, name, INK), (6.35, wrong, DIRT), (10.15, shows, COMPUTED)):
            both = [t for t in said if t]
            for j, t in enumerate(both):
                words(c, x, y + 0.23 * (len(both) - 1) - 0.46 * j, rf"\textbf{{{t}}}" if x < 4 else t, color, pos="right", size=FINE)
        if k < 4:
            way(c, (0.55, y - 0.35), (0.55, y - 1.2), colour=GREY, width=1.8)
    x = 2.2
    t = np.linspace(0, 1, 40)
    c.polygon([(x - 1.2 + 2.4 * v, 7.1 + 1.0 * math.sin(math.pi * v)) for v in t], fill=mix("#92400E", 0.6), color="#92400E", width=1.0, layer=FILL)
    for j, (u, v) in enumerate(((1.7, 7.5), (2.4, 7.75), (2.7, 7.35))):
        c.point((u, v), color=STUFF, r=2.4)
    bottle(c, x, 5.55, 0.62, 0.75, 0.85)
    rect(c, x - 0.95, 3.95, x + 0.95, 4.08, "#D6D3D1", INK, 0.8, layer=FILL)
    glass(c, x - 0.4, 4.08, 0.5, 0.75)
    glass(c, x + 0.4, 4.08, 0.5, 0.75, 0.45)
    machine(c, x, 2.4, 1.4, 1.0)
    sheet(c, x - 0.75, 0.75, x + 0.75, 2.0, 0.2)
    words(c, x, 1.4, "$<$ 4", size=FINE)
    words(c, x, 1.02, "ng/L", size=FINE)


@figure("e2-13-problem-report", size=(FULL, 3.3), kind="drawing",
        alt="Two sheets. Page 1, well in Mill Lane, results: nitrate 12 plus or minus 1 milligrams per litre, lead 1.4372 plus or minus 0.4 micrograms per litre, PFOA 0.0 nanograms per litre. Page 2, about the measurement: reporting limits nitrate 0.5 milligrams per litre, lead 0.5 micrograms per litre, PFOA empty. Field blank: nitrate below 0.5, lead 1.1. Day of the sample: empty.")
def report(c):
    page(c, FULL, 3.3)
    for x0, name in ((0.4, "page 1"), (6.95, "page 2")):
        sheet(c, x0, 0.4, x0 + 6.1, 8.0)
        words(c, x0 + 3.05, 0.75, name, GREY, size=FINE)
    words(c, 0.8, 7.45, r"\textbf{Well in Mill Lane}", pos="right", size="large")
    words(c, 0.8, 6.85, "results", GREY, pos="right")
    rule(c, 0.8, 6.1, 6.5)
    table(c, 0.8, 5.9, (2.0, 3.3), (("nitrate", "12 $\\pm$ 1 mg/L"), ("lead", "1.4372 $\\pm$ 0.4 µg/L"), ("PFOA", "0.0 ng/L")), 1.0, head=False)
    words(c, 7.35, 7.45, r"\textbf{About the measurement}", pos="right", size="large")
    table(c, 7.35, 6.7, (1.55, 2.1, 1.7), (("", "limit", "field blank"), ("nitrate", "0.5 mg/L", "$<$ 0.5 mg/L"), ("lead", "0.5 µg/L", "1.1 µg/L"), ("PFOA", "", "")), 0.95, size=FINE)
    for x, w in ((9.0, 1.2), (11.0, 1.2)):
        rule(c, x, x + w, 3.65, GREY, 0.7, "dotted")
    words(c, 7.35, 2.5, "day of the sample:", pos="right", size=FINE)
    rule(c, 9.9, 12.4, 2.35, GREY, 0.7, "dotted")
    words(c, 7.35, 1.7, "method: see our price list", pos="right", size=FINE)


ONE = ((0.8, 0.1), (2.4, 0.3), None, (1.6, 0.2), (0.6, 0.1), (3.8, 0.4))
TWO = (None, (2.9, 0.4), None, None, (1.4, 0.2), (3.5, 0.5))


@figure("e2-13-problem-two-labs", size=(FULL, 3.1), kind="graph",
        alt="Six bottles, two results for each, in micrograms per litre. Laboratory one: 0.8, 2.4, below 0.5, 1.6, 0.6 and 3.8, with uncertainties of 0.1 to 0.4. Laboratory two: below 1, 2.9, below 1, below 1, 1.4 and 3.5, with uncertainties of 0.2 to 0.5.")
def two_labs(c):
    page(c, FULL, 3.1)
    p = Plot(c, (1.2, 1.15, 10.3, 7.1), (0.5, 6.5), (0, 4.5))
    p.axes(range(1, 7), (0, 1, 2, 3, 4), "bottle", "µg/L")
    for y in (1, 2, 3, 4):
        rule(c, 1.2, 10.3, p.at(0, y)[1], mix("#6B7280", 0.8), 0.5)
    for shift, values, limit, color in ((-0.17, ONE, 0.5, COMPUTED), (0.17, TWO, 1.0, "#B8720B")):
        for k, v in enumerate(values):
            x = k + 1 + shift
            if v is None:
                rect(c, *p.at(x - 0.1, 0), *p.at(x + 0.1, limit), mix(color, 0.55), color, 1.0, layer=FILL)
            else:
                a, b = p.at(x, v[0] - v[1]), p.at(x, v[0] + v[1])
                c.segment(a, b, color=color, width=1.5)
                for q in (a, b):
                    c.segment((q[0] - 0.1, q[1]), (q[0] + 0.1, q[1]), color=color, width=1.5)
                p.dots((x,), (v[0],), 3.4, color)
    for k, (name, limit, color) in enumerate((("laboratory one", "from 0.5 µg/L on", COMPUTED), ("laboratory two", "from 1 µg/L on", "#B8720B"))):
        y = 6.4 - 1.5 * k
        c.point((10.75, y), color=color, r=3.4)
        words(c, 10.95, y, name, color, pos="right", size=FINE)
        words(c, 10.95, y - 0.45, limit, GREY, pos="right", size=FINE)


@figure("e2-13-problem-grid", size=(FULL, 3.1), kind="drawing",
        alt="A square field of 100 metres with 25 sample points in a square grid 20 metres apart, and five round spots with a radius of 5 metres. One spot, near the upper edge, has a sample point inside. The other four lie between the points.")
def grid(c):
    page(c, FULL, 3.1)
    x0, y0, s = 2.9, 0.75, 0.064
    at = lambda u, v: (x0 + s * u, y0 + s * v)
    rect(c, *at(0, 0), *at(100, 100), mix("#4D7C0F", 0.82), "#4D7C0F", 1.2, layer=FILL)
    for u, v in SPOTS:
        c.circle(at(u, v), 5 * s, fill=mix("#BE123C", 0.55), color=STUFF, width=1.0)
    for i in range(5):
        for j in range(5):
            c.point(at(10 + 20 * i, 10 + 20 * j), color=INK, r=2.4)
    c.segment(at(0, -4), at(100, -4), color=INK, width=0.8)
    for u in (0, 100):
        c.segment(at(u, -5.5), at(u, -2.5), color=INK, width=0.8)
    words(c, at(50, 0)[0], 0.25, "100 m", size=FINE)
    c.path([at(110, 50), at(110, 70)], color=INK, width=0.9, arrow="<->")
    words(c, at(113, 60)[0], at(0, 60)[1], "20 m from point to point", pos="right", size=FINE)
    c.circle(at(114, 85), 5 * s, fill=mix("#BE123C", 0.55), color=STUFF, width=1.0)
    words(c, at(122, 85)[0], at(0, 85)[1], "a spot, radius 5 m", pos="right", size=FINE)
    c.point(at(114, 30), color=INK, r=2.4)
    words(c, at(118, 30)[0], at(0, 30)[1], "a sample", pos="right", size=FINE)


SPOTS = ((21, 79), (73, 88), (41, 41), (88, 61), (60, 19))


@figure("e2-13-problem-map", size=(FULL, 2.9), kind="map",
        alt="One invented country with 100 water works, drawn three times. With a limit of 40 nanograms per litre no dot is dark, with a limit of 10 four dots, and with a limit of 4 eighteen dots.")
def country(c):
    page(c, FULL, 2.9)
    a = np.linspace(0, 2 * math.pi, 120, endpoint=False)
    r = 1 + 0.09 * np.sin(2 * a + 0.6) + 0.06 * np.sin(3 * a + 2) + 0.035 * np.sin(7 * a) + 0.02 * np.sin(11 * a + 1)
    inside = lambda u, v: math.hypot(u / 1.95, v / 2.35) < 0.93 * float(np.interp(math.atan2(v / 2.35, u / 1.95) % (2 * math.pi), a, r))
    places = [q for q in spread(230, -2.1, -2.6, 2.1, 2.6, seed=13, far=0.31) if inside(*q)][:100]
    assert len(places) == 100, len(places)
    order = np.random.default_rng(6).permutation(100)
    works = rows("E2/two-rounds/extract/works.csv")
    high = [float(w["second_highest_ng_L"] or 0) for w in works]
    for k, (limit, year) in enumerate(((40, "first year"), (10, "ten years later"), (4, "twenty years later"))):
        x, y = 2.3 + 4.43 * k, 3.5
        c.polygon([(x + 1.95 * q * math.cos(t), y + 2.35 * q * math.sin(t)) for t, q in zip(a, r, strict=True)], fill="#F5F1EB", color="#A8A29E", width=1.2, layer=BACK)
        n = round(100 * sum(v >= limit for v in high) / len(works))
        for j, (u, v) in enumerate(places):
            dark = order[j] < n
            c.circle((x + u, y + v), 0.095, fill=STUFF if dark else "white", color=STUFF if dark else GREY, width=0.7)
        words(c, x, 6.95, rf"\textbf{{limit {limit} ng/L}}", LINE)
        words(c, x, 6.45, year, GREY, size=FINE)
    words(c, 6.73, 0.35, "each dot: a water works; dark: found", GREY, size=FINE)
