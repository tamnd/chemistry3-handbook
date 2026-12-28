"""E2, Chapter 3: the gases as tubs with taps and drains, the plant that feeds both, three planets, one breath a year, the error and the summary."""

from _e2_03 import (
    AIR,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    air,
    card,
    ch,
    figure,
    flow,
    ground,
    hollow_way,
    leaf,
    math,
    mix,
    np,
    page,
    plant,
    rows,
    sun,
    tap,
    tint,
    tub,
    way,
    words,
)

COLOURS = "real"


@figure("e2-03-air-as-a-river", size=(FULL, 3.0), kind="story",
        alt="Four tubs with a tap and a drain. Water: 0.4 percent, nine days. Methane: 1.9 ppm, nine years. Oxygen: 21 percent, 3400 years, with wide arrows in and out. Argon: 0.93 percent, a small tap, no drain, it stays.")
def river(c):
    page(c, FULL, 3.0)
    data = (("water", "0.4 \\%", "9 days", 0.3, 0.16, WATER, True), ("methane", "1.9 ppm", "9 years", 0.22, 0.1, STUFF, True),
            ("oxygen", "21 \\%", "3400 years", 0.8, 0.42, "#B91C1C", True), ("argon", "0.93 \\%", "stays", 0.55, 0.05, GREY, False))
    for k, (name, share, stay, level, wide, ink, drain) in enumerate(data):
        x = 1.75 + 3.33 * k
        tub(c, x - 1.05, 2.5, x + 1.05, 4.9, level, hole=0.5 if drain else 0, water=mix(ink, 0.35), mark=False)
        words(c, x, 7.25, rf"\textbf{{{name}}}", ink)
        flow(c, (x, 6.85), (x, 5.05), wide, color=ink)
        y = 2.5 + 2.4 * level
        words(c, x, max(y - 0.33, 2.8), share, size=FINE)
        if drain:
            flow(c, (x, 2.4), (x, 1.25), wide, source=False, color=ink)
        words(c, x, 0.8, stay if drain else "it stays")
        words(c, x, 0.3, "in the air" if drain else "no drain", GREY, size=FINE)


@figure("e2-03-sources-of-oxygen-and-methane", size=(FULL, 3.3), kind="story",
        alt="A plant stands beside a wet place. The sun shines on it, and a molecule of oxygen leaves a leaf. Dead leaves lie in the mud under the water, and from there bubbles of methane rise. In the air an arrow from each leads to a place where they meet and become carbon dioxide and water, and an arrow leads from there back to the plant.")
def sources(c):
    page(c, FULL, 3.3)
    # the ground: dry at the left, a pool with mud at the right
    c.polygon([(0.2, 0.2), (13.2, 0.2), (13.2, 1.1), (7.0, 1.1), (6.3, 2.0), (0.2, 2.0)], fill=tint(SOIL, 0.62), color=None, layer=FILL)
    c.polygon([(6.3, 2.0), (13.2, 2.0), (13.2, 1.1), (7.0, 1.1)], fill="#BFDBFE", color=None, layer=FILL)
    c.segment((6.3, 2.0), (13.2, 2.0), color=WATER, width=1.3)
    c.path([(0.2, 2.0), (6.3, 2.0), (7.0, 1.1), (13.2, 1.1)], color=SOIL, width=1.3)
    plant(c, 3.2, 2.0, 1.45)
    sun(c, 1.0, 7.4, 0.42)
    for a in (0, 1, 2):
        c.segment((1.5 + 0.25 * a, 6.9 - 0.2 * a), (1.95 + 0.25 * a, 6.1 - 0.2 * a), color="#B45309", width=0.9, dash="dashed")
    for x, d in ((8.2, 10), (9.4, 170), (10.7, 15), (11.8, 160)):
        leaf(c, x, 0.84, 0.62, d, "#92600A")
    for x, y, r in ((9.9, 1.35, 0.07), (10.1, 1.65, 0.09), (9.8, 1.9, 0.11)):
        c.circle((x, y), r, color=WATER, fill="white", width=0.8)
    words(c, 7.4, 0.45, "dead leaves in the mud, no oxygen", "#6B3E07", pos="right", size=FINE)
    # the two gases and their meeting
    ch.molecule(c, (4.9, 4.1), "O2", r=0.26, turn=25, show="none")
    way(c, (5.25, 4.45), (7.0, 5.65), colour="#B91C1C")
    words(c, 5.4, 3.95, "oxygen", "#B91C1C", pos="right")
    ch.molecule(c, (10.0, 3.0), "CH4", r=0.26, turn=20, show="none")
    way(c, (9.8, 3.5), (8.7, 5.5), colour=STUFF)
    words(c, 10.5, 3.0, "methane", STUFF, pos="right")
    c.circle((7.9, 6.3), 0.95, color=INK, fill=tint(AIR, 0.88), width=1.2, layer=FILL)
    ch.molecule(c, (7.85, 6.65), "CO2", r=0.2, turn=10, show="none")
    ch.molecule(c, (7.95, 5.95), "H2O", r=0.2, turn=0, show="none")
    words(c, 9.05, 6.6, "carbon dioxide", pos="right")
    words(c, 9.05, 6.1, "and water", pos="right")
    c.path([(6.85, 6.7), (5.4, 6.95), (4.2, 6.4), (3.5, 5.4)], color=LIFE, width=1.8, arrow="->", smooth=True)
    words(c, 4.7, 7.45, "back into a leaf", LIFE)


@figure("e2-03-without-life", size=(FULL, 2.8), kind="graph",
        alt="A scale of time in powers of ten from one year to a thousand million years after the taps are closed. Water goes round the whole time. Methane ends at about 800 years. Oxygen would last 20 to 200 million years if only lightning took it, and less with the rocks. A tenth of the nitrogen goes along by lightning. Argon stays.")
def closed(c):
    page(c, FULL, 2.8)
    s = Ladder(c, 2.6, 12.9, 1.3, 0, 9)
    s.axis(1, "years after the taps are closed", 6.7)
    for k, (name, a, b, ink, said) in enumerate((("water", 1e9, None, WATER, "the sun lifts it, and it rains"), ("methane", 100, 800, STUFF, "gone"), ("oxygen", 2e7, 2e8, "#B91C1C", ""),
                                                 ("nitrogen", 2e7, 2e8, "#3B5B96", ""), ("argon", 1e9, None, GREY, "it has no drain"))):
        y = 6.15 - 0.95 * k
        words(c, 2.4, y, name, ink, pos="left")
        x0, x1 = s.x(1), s.x(a)
        c.polygon([(x0, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (x0, y + 0.24)], fill=tint(ink, 0.55), color=ink, width=0.9, layer=FILL)
        if b and name != "nitrogen":
            x2 = s.x(b)
            c.polygon([(x1, y - 0.24), (x2, y), (x1, y + 0.24)], fill="white", color=ink, width=0.9, layer=FILL)
        if name == "nitrogen":
            x2 = s.x(b)
            c.polygon([(x1, y - 0.24), (12.9, y - 0.24), (12.9, y + 0.19), (x2, y + 0.19), (x1, y + 0.24)], fill=tint(ink, 0.55), color=ink, width=0.9, layer=FILL)
            words(c, 7.2, y, "by lightning a tenth of it goes with the oxygen", size=FINE)
        if name == "oxygen":
            words(c, 6.6, y, "by lightning 20 to 200 million years, with the rocks less", size=FINE)
        if name == "methane":
            words(c, s.x(b) + 0.15, y, "gone after 800 years", ink, pos="right", size=FINE)
        if name in ("water", "argon"):
            words(c, 7.7, y, said, size=FINE)


PLANETS = (("Venus", "92 bar", "#D9A441", (("CO$_2$", 0.965, 1), ("N$_2$", 0.035, 1), ("SO$_2$", 150e-6, 1), ("Ar", 70e-6, 1), ("H$_2$O", 20e-6, 1))),
           ("Earth", "1 bar", "#3B82C4", (("N$_2$", 0.7808, 1), ("O$_2$", 0.2095, 1), ("Ar", 9340e-6, 1), ("CO$_2$", 420e-6, 1), ("CH$_4$", 1.94e-6, 1))),
           ("Mars", "0.006 bar", "#C2562B", (("CO$_2$", 0.951, 1), ("N$_2$", 0.0259, 1), ("Ar", 0.0194, -1), ("O$_2$", 0.0016, 1), ("CO", 0.0006, 1))))


@figure("e2-03-three-planets", size=(FULL, 3.0), kind="graph",
        alt="Shares of gases on a scale of powers of ten from one millionth to one, for three planets. Venus: carbon dioxide 0.965, nitrogen 0.035, sulfur dioxide, argon and water below 0.0002. Earth: nitrogen 0.78, oxygen 0.21, argon 0.0093, carbon dioxide 0.00042, methane 0.0000019. Mars: carbon dioxide 0.951, nitrogen 0.026, argon 0.019, oxygen 0.0016, carbon monoxide 0.0006.")
def planets(c):
    page(c, FULL, 3.0)
    s = Ladder(c, 3.0, 12.9, 1.3, -6, 0)
    s.axis(1, "share of all the molecules", 7.4)
    for k, (name, bar, ink, gases) in enumerate(PLANETS):
        y = 6.35 - 1.95 * k
        c.circle((0.75, y), (0.44, 0.46, 0.26)[k], color=INK, fill=ink, width=0.9)
        words(c, 1.35, y + 0.2, rf"\textbf{{{name}}}", pos="right")
        words(c, 1.35, y - 0.25, bar, GREY, pos="right", size=FINE)
        c.segment((3.0, y), (12.9, y), color=tint(GREY, 0.35), width=0.8)
        for gas, share, side in gases:
            x = s.x(share)
            life = gas in ("O$_2$", "CH$_4$") and name == "Earth"
            c.point((x, y), color=STUFF if life else INK, r=3.4)
            words(c, x, y + 0.48 * side, gas, STUFF if life else INK)


@figure("e2-03-check-source", size=(FULL, 2.8), kind="story",
        alt="Five tubs. Water vapour has a full arrow in from the sea and an open arrow out with the rain. Methane has one in from mud and cows, and one out to OH. Oxygen has one in from leaves and one out to breath, fire and rocks. Nitrogen has one in from soil and one out to living things and lightning. Argon has one in from the rocks and none out.")
def check(c):
    page(c, FULL, 2.8)
    data = (("water", "the sea", "rain", 0.3), ("methane", "mud, cows", "OH", 0.2), ("oxygen", "leaves", "breath, fire, rocks", 0.7), ("nitrogen", "the soil", "living things", 0.8), ("argon", "the rocks", "", 0.5))
    for k, (name, a, b, level) in enumerate(data):
        x = 1.4 + 2.67 * k
        tub(c, x - 0.95, 2.3, x + 0.95, 4.2, level, hole=0.4 if b else 0, water=mix(AIR, 0.4), mark=False)
        words(c, x, 6.85, rf"\textbf{{{name}}}")
        words(c, x, 6.3, a, SOIL, size=FINE)
        way(c, (x, 5.95), (x, 4.45), colour=SOIL, width=2.0)
        if b:
            hollow_way(c, (x, 2.15), (x, 0.95), WATER, 2.0)
            words(c, x, 0.5, b, WATER, size=FINE)
        else:
            words(c, x, 1.7, "?", WATER)


@figure("e2-03-one-breath-a-year", size=(FULL, 3.3), kind="graph",
        alt="Eighteen months from January to June of the next year. Carbon dioxide rises to plus 3.3 ppm in May and falls to minus 3.6 in September. Oxygen falls to minus 4.6 ppm in April and rises to plus 5.3 in September. The two waves are mirror images.")
def breath(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.4, 1.2, 12.9, 7.5), (0.5, 18.5), (-6, 6.6))
    months = ["J", "F", "M", "A", "M{}", "J{}", "J{}{}", "A{}", "S", "O", "N", "D"]      # the empty braces tell equal letters apart for the translations
    months += months[:6]
    p.axes(range(1, 19), range(-6, 7, 2), "", "difference from the mean of the year, ppm", fx=lambda v: months[round(v) - 1], zero=True)
    p.room(12.5, 18.5, GREY, 0.88)
    words(c, p.at(15.5, 0)[0], 0.42, "the same months again", GREY, size=FINE)
    words(c, p.at(6.5, 0)[0], 0.42, "months of the average year")
    data = {"co2": [], "o2": []}
    for r in rows("P2/scripps-o2-mlo/extract/monthly.csv"):
        for g, a, b, k in (("co2", "co2_ppm", "co2_seasonal_removed_ppm", 1), ("o2", "o2_per_meg", "o2_seasonal_removed_per_meg", 0.2095)):
            if r[a] != "nan":
                data[g].append((int(r["month"]), (float(r[a]) - float(r[b])) * k))
    for g, ink, said, at in (("co2", INK, "carbon dioxide", (2.6, 3.9)), ("o2", "#B91C1C", "oxygen", (9.0, 6.0))):
        mean = [np.mean([v for m, v in data[g] if m == k]) for k in range(1, 13)]
        y = mean + mean[:6]
        p.points(range(1, 19), y, ink, 1.2)
        p.dots(range(1, 19), y, 2.6, ink)
        p.text(*at, said, ink)


@figure("e2-03-error-air-is-finished", size=(FULL, 2.8), kind="story",
        alt="Left a closed jar, struck out with a cross, with three layers named nitrogen, oxygen and argon. Right a tub with the same three layers, a tap that runs and a drain that runs.")
def error(c):
    page(c, FULL, 2.8)
    parts = ((0.78, "nitrogen", "#C7D5EE"), (0.17, "oxygen", "#F3C1C1"), (0.05, "", "#E5E7EB"))
    x0, x1, y0, high = 1.7, 4.9, 1.3, 3.9
    y = y0
    for share, name, fill in parts:
        h = share * high
        c.polygon([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], fill=fill, color=None, layer=FILL)
        if name:
            words(c, (x0 + x1) / 2, y + h / 2 - (0.9 if name == "nitrogen" else 0), name, size=FINE)
        y += h
    c.path([(x0, y0 + high + 0.25), (x0, y0), (x1, y0), (x1, y0 + high + 0.25)], color=INK, width=1.8)
    c.rounded_rect(x0 - 0.15, y0 + high + 0.25, x1 + 0.15, y0 + high + 0.75, 0.08, color=INK, fill="#6B7280", width=1.0)
    for a, b in (((1.1, 0.95), (5.5, 6.3)), ((1.1, 6.3), (5.5, 0.95))):
        c.segment(a, b, color=STUFF, width=3.0)
    words(c, 3.3, 0.4, "filled once and closed", STUFF)
    x0, x1 = 8.1, 11.7
    y = y0
    for share, name, fill in parts:
        h = share * high * 0.9
        c.polygon([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], fill=fill, color=None, layer=FILL)
        if name:
            words(c, (x0 + x1) / 2, y + h / 2 - (0.4 if name == "nitrogen" else 0), name, size=FINE)
        y += h
    tub(c, x0, y0, x1, y0 + high + 0.1, 0, hole=0.5)
    tap(c, 9.3, 6.0)
    way(c, (9.3, 5.95), (9.3, 5.0), colour=WATER, width=2.4)
    hollow_way(c, (9.9, 1.2), (9.9, 0.35), WATER, 2.4)
    words(c, 9.7, 6.3, "leaves, mud, rocks", LIFE, pos="right")
    words(c, 10.2, 0.6, "breath, fire, OH", WATER, pos="right")


@figure("e2-03-summary-air", size=(FULL, 3.4), kind="story",
        alt="Four panels. Weight: a column of air on a square metre, ten tonnes. Layers: a troposphere that mixes below a stratosphere that lies still, half of the air is below 5.2 kilometres. Taps: a tub with a tap and a drain, methane stays nine years. The cleaner: OH, one in twenty trillion molecules.")
def summary(c):
    page(c, FULL, 3.4)
    boxes = ((0.1, 4.45, "The weight", "10 tonnes on 1 m$^2$"), (6.8, 4.45, "Two layers", "half is below 5.2 km"), (0.1, 0.1, "Open taps", "methane stays 9 years"), (6.8, 0.1, "The cleaner", ""))
    for x, y, title, number in boxes:
        card(c, x, y, x + 6.55, y + 4.1)
        words(c, x + 2.6, y + 3.55, rf"\textbf{{{title}}}", pos="right")
        if number:
            words(c, x + 2.6, y + 0.6, number, STUFF, pos="right")
    air(c, 0.85, 1.75, 5.1, 8.3, 0.17, 7.5, 40, dark=0.85, layer=FILL)
    ground(c, 0.45, 2.15, 5.1)
    words(c, 2.7, 6.65, r"$\dfrac{m}{A} = \dfrac{p}{g}$", COMPUTED, pos="right")
    c.polygon([(7.1, 4.75), (9.0, 4.75), (9.0, 6.65), (7.1, 6.65)], fill="#CFE3F5", color=None, layer=FILL)
    c.polygon([(7.1, 6.65), (9.0, 6.65), (9.0, 8.25), (7.1, 8.25)], fill="#FCD9B6", color=None, layer=FILL)
    c.segment((7.1, 6.65), (9.0, 6.65), color=INK, width=1.0, dash="dashed")
    turn = [(8.05 + 0.55 * math.cos(math.radians(a)), 5.7 + 0.55 * math.sin(math.radians(a))) for a in range(100, 400, 10)]
    c.path(turn, color=AIR, width=1.8, arrow="->")
    for y in (7.15, 7.45, 7.75):
        c.segment((7.4, y), (8.7, y), color="#B45309", width=1.2)
    words(c, 9.4, 7.3, "stratosphere: lies still", "#B45309", pos="right", size=FINE)
    words(c, 9.4, 6.2, "troposphere: it mixes", AIR, pos="right", size=FINE)
    tub(c, 0.55, 1.15, 2.15, 2.5, 0.5, hole=0.3)
    way(c, (1.35, 3.7), (1.35, 2.7), colour=LIFE, width=2.0)
    hollow_way(c, (1.35, 1.05), (1.35, 0.3), WATER, 2.0)
    words(c, 2.7, 2.5, "far from equilibrium:", pos="right", size=FINE)
    words(c, 2.7, 2.05, "the level stands,", pos="right", size=FINE)
    words(c, 2.7, 1.6, "the gas flows", pos="right", size=FINE)
    ch.molecule(c, (7.95, 2.35), "OH", r=0.5, turn=20, show="none")
    c.point((7.45, 2.95), color=INK, r=2.4)
    words(c, 9.4, 2.6, "one OH among", STUFF, pos="right")
    words(c, 9.4, 2.1, r"$2\times10^{13}$ others", STUFF, pos="right")
    words(c, 9.4, 1.15, r"$\tau = 1/(k\,[\mathrm{OH}])$", COMPUTED, pos="right")


