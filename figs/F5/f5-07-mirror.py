"""F5, Chapter 7, Section 2: the interferometer, the waves of single colours, their sum, and the red ruler."""

from _f5_07 import BACK, CHOSEN, FINE, FULL, INK, LOST, ONE, RAW, TWO, Plot, figure, letter, lines, np, page, tint, wave, words

RED = "#BE123C"


@figure("f5-07-two-mirrors", size=(FULL, 2.6), kind="apparatus",
        alt="The instrument from above. A lamp on the left sends a beam to a slanted plate in the middle. One half goes up to a mirror that stands still. The other half goes on to the right, to a mirror that is moved from its dashed place by the distance d. "
            "Both come back to the plate and go down together, through the sample, to the detector.")
def mirrors(c):
    page(c, FULL, 2.6)
    x, y = 5.2, 3.6
    c.circle((1.0, y), 0.42, color=INK, width=1.1, fill="#FDE68A")
    words(c, 1.0, y - 0.8, "lamp")
    beam = {"color": CHOSEN, "width": 1.5}
    c.arrow((1.5, y), (3.4, y), **beam)
    c.segment((3.3, y), (x, y), **beam)
    c.path([(x - 0.75, y - 0.75), (x - 0.65, y - 0.85), (x + 0.85, y + 0.65), (x + 0.75, y + 0.75)], closed=True, color=INK, width=0.9, fill="#DBEAFE")
    c.arrow((x - 0.1, y + 0.1), (x - 0.1, y + 1.3), **beam)
    c.segment((x - 0.1, y + 1.2), (x - 0.1, 5.75), **beam)
    c.arrow((x + 0.1, 5.75), (x + 0.1, y + 1.0), **beam)
    c.segment((x + 0.1, y + 1.1), (x + 0.1, y + 0.1), **beam)
    c.polygon([(x - 0.9, 5.75), (x + 0.9, 5.75), (x + 0.9, 6.0), (x - 0.9, 6.0)], fill="#94A3B8", color=INK, width=0.9)
    words(c, x + 1.1, 5.88, "this mirror stands still", pos="right")
    c.arrow((x + 0.1, y + 0.1), (x + 2.2, y + 0.1), **beam)
    c.segment((x + 2.1, y + 0.1), (9.6, y + 0.1), **beam)
    c.arrow((9.6, y - 0.1), (x + 1.7, y - 0.1), **beam)
    c.segment((x + 1.8, y - 0.1), (x + 0.1, y - 0.1), **beam)
    c.path([(8.4, y - 0.9), (8.65, y - 0.9), (8.65, y + 0.9), (8.4, y + 0.9)], closed=True, color=RAW, width=0.8, dash="dashed")
    c.polygon([(9.6, y - 0.9), (9.85, y - 0.9), (9.85, y + 0.9), (9.6, y + 0.9)], fill="#94A3B8", color=INK, width=0.9)
    c.arrow((8.4, y - 1.15), (9.6, y - 1.15), color=LOST, width=1.3, both=True)
    words(c, 9.0, y - 1.5, "$d$", LOST)
    lines(c, 10.1, y + 0.45, ["this mirror moves:", r"way longer by $2d$"])
    c.arrow((x, y - 0.1), (x, 2.15), **beam)
    c.arrow((x, 2.2), (x, 1.0), **beam)
    c.polygon([(x - 0.5, 1.75), (x + 0.5, 1.75), (x + 0.5, 2.15), (x - 0.5, 2.15)], fill=tint(TWO, 0.75), color=INK, width=0.8)
    c.rounded_rect(x - 0.6, 0.5, x + 0.6, 1.0, 0.1, color=INK, width=1.0, fill="#E5E7EB")
    words(c, x + 0.8, 1.95, "sample", pos="right")
    words(c, x + 0.8, 0.75, "detector", pos="right")
    words(c, x - 0.95, y - 0.95, "beam splitter", pos="left")


@figure("f5-07-one-colour-one-wave", size=(FULL, 2.1), kind="graph",
        alt="Two records, one above the other, against the path difference from 0 to 40 micrometres. A lamp of 10 micrometres gives a wave with four swings, a lamp of 5 micrometres gives one with eight.")
def one_colour(c):
    page(c, FULL, 2.1)
    for y, length, col, dash in ((3.3, 10, ONE, "solid"), (1.1, 5, TWO, "solid")):
        p = Plot(c, (3.2, y, 13.0, y + 1.6), (0, 40), (-1.1, 1.1))
        p.curve(lambda x, length=length: np.cos(2 * np.pi * x / length), color=col, width=1.6, dash=dash)
        p.axes((0, 10, 20, 30, 40) if length == 5 else (), xlabel=r"path difference in $\mu$m" if length == 5 else "", left=False, zero=True)
        c.circle((0.55, y + 0.8), 0.3, color=INK, width=1.0, fill=tint(col, 0.5))
        words(c, 1.05, y + 0.8, rf"{length} $\mu$m", pos="right")
        c.arrow((2.35, y + 0.8), (3.0, y + 0.8), color=RAW, width=1.0)
        a, b = p.at(10, 1)[0], p.at(10 + length, 1)[0]
        c.arrow((a, y + 1.75), (b, y + 1.75), color=RAW, width=0.8, both=True)
        words(c, b + 0.15, y + 1.85, r"one swing", RAW, pos="right", size=FINE)


@figure("f5-07-two-colours-beats", size=(FULL, 2.1), kind="graph",
        alt="The sum of two waves with 1000 and 1100 swings per centimetre, from 0 to 0.025 centimetres. The swings die away at 0.005, are full again at 0.01, die away at 0.015 and are full at 0.02. A dashed line follows their size.")
def beats(c):
    page(c, FULL, 2.1)
    p = Plot(c, (0.5, 1.15, 13.0, 4.5), (0, 0.025), (-2.1, 2.1))
    p.curve(wave(((1000, 1), (1100, 1))), width=1.0, n=1200)
    for s in (-1, 1):
        p.curve(lambda x, s=s: 2 * s * np.abs(np.cos(np.pi * 100 * x)), color=CHOSEN, width=0.9, dash="dashed")
    p.axes((0, 0.005, 0.01, 0.015, 0.02, 0.025), xlabel="path difference in cm", left=False, zero=True)
    p.text(0.005, 1.5, "out of step")
    p.text(0.01, 2.45, "in step again")
    p.text(0.015, 1.5, "out of step")


SEVEN = [(place, 1.0) for place in (620, 910, 1270, 1490, 1880, 2130, 2450)]
TINTS = ["#7F1D1D", "#B45309", "#4D7C0F", "#0F766E", "#0E7490", "#1D4ED8", "#6D28D9"]


@figure("f5-07-burst-in-the-middle", size=(FULL, 2.9), kind="graph",
        alt="Seven waves with 620 to 2450 swings per centimetre, one above the other, from minus 30 to 30 micrometres of path difference. All have a crest at zero, marked with a dashed line. Below them their sum: a high burst at zero and small swings elsewhere.")
def burst(c):
    page(c, FULL, 2.9)
    for k, (place, _) in enumerate(SEVEN):
        p = Plot(c, (3.2, 3.55 + 0.52 * k, 13.0, 3.95 + 0.52 * k), (-32, 32), (-1, 1))
        p.curve(lambda x, place=place: np.cos(2 * np.pi * place * x * 1e-4), color=TINTS[k], width=1.0)
        words(c, 2.95, 3.75 + 0.52 * k, str(place), pos="left", size=FINE)
    lines(c, 0.1, 5.6, ["waves per", "centimetre"])
    p = Plot(c, (3.2, 1.1, 13.0, 3.3), (-32, 32), (-3.6, 7.1))
    p.curve(lambda x: wave(SEVEN)(x * 1e-4), width=1.4)
    p.axes((-30, -20, -10, 0, 10, 20, 30), xlabel=r"path difference in $\mu$m", left=False, zero=True)
    words(c, 0.1, 1.9, "their sum", pos="right")
    x = p.at(0, 0)[0]
    c.segment((x, 1.1), (x, 7.15), color=RAW, width=0.7, dash="dashed", layer=BACK)


MANY = [(500 + 50 * k, float(np.exp(-((500 + 50 * k - 1500) / 600) ** 2 / 2))) for k in range(61)]


@figure("f5-07-walk-the-mirror", size=(FULL, 1.95), kind="graph",
        alt="The record of a lamp with many colours, drawn from minus 30 to 30 micrometres of path difference: a high burst at zero and a flat line on both sides. Beyond that the axis goes on empty to 60 micrometres.")
def walk(c):
    page(c, FULL, 1.95)
    p = Plot(c, (0.5, 1.1, 13.0, 3.95), (-60, 60), (-0.75, 1.05))
    total = sum(h for _, h in MANY)
    p.curve(lambda x: wave(MANY)(x * 1e-4) / total, -30, 30, width=1.4, n=600)
    p.axes((-60, -30, 0, 30, 60), xlabel=r"path difference in $\mu$m", left=False, zero=True)
    for x in (-30, 30):
        p.upright(x, color=CHOSEN)
    p.text(45, 0.45, "not yet recorded", RAW)
    p.text(-45, 0.45, "not yet recorded", RAW)
    words(c, 0.5, 4.45, r"the mirror has moved 15 $\mu$m, so the path difference is 30 $\mu$m", pos="right")


@figure("f5-07-laser-as-a-ruler", size=(FULL, 2.5), kind="graph",
        alt="Two records against time. Above, a red wave whose swings get longer in the middle, because the mirror goes slower there. At each upward passage through zero stands a mark. Below, the infrared record, read with a dot at each mark. The marks are unevenly spaced in time.")
def ruler(c):
    page(c, FULL, 2.5)
    t = np.linspace(0, 1, 1601)
    speed = 1 - 0.55 * np.exp(-((t - 0.55) / 0.13) ** 2)
    way = np.concatenate([[0], np.cumsum((speed[1:] + speed[:-1]) / 2 * np.diff(t))])
    way *= 14.6 / way[-1]                                   # in wavelengths of the red light
    red, infra = np.sin(2 * np.pi * way), np.cos(2 * np.pi * (way - 7) * 0.17) + 0.6 * np.cos(2 * np.pi * (way - 7) * 0.29)
    p = Plot(c, (2.7, 4.2, 13.0, 5.6), (0, 1), (-1.1, 1.1))
    q = Plot(c, (2.7, 0.95, 13.0, 3.6), (0, 1), (-1.3, 1.75))
    p.points(t, red, color=RED, width=1.1)
    q.points(t, infra, color=INK, width=0.9)
    marks = np.interp(np.arange(15), way, t)
    for m in marks:
        c.segment(p.at(m, 0), q.at(m, -1.3), color=RAW, width=0.5, dash="dashed", layer=BACK)
    p.dots(marks, np.zeros(15), r=2.0, color=RED)
    q.dots(marks, np.interp(marks, t, infra), r=2.6, color=CHOSEN)
    p.axes(left=False, bottom=False, zero=True)
    q.axes(xlabel="time", left=False)
    lines(c, 0.1, 5.1, ["red light"])
    lines(c, 0.1, 2.7, ["infrared", "light, read", "at the marks"])
    p.text(0.55, 1.75, "here the mirror goes slower")


LAMPS = (((1000, 1.0),), ((1000, 1.0), (1150, 1.0)), [(700 + 40 * k, float(np.exp(-((700 + 40 * k - 1400) / 280) ** 2 / 2))) for k in range(36)])


@figure("f5-07-check-record", size=(FULL, 2.9), kind="graph",
        alt="Three records on the left. a: an even wave. b: a wave that dies away and comes back twice. c: a burst in the middle, flat elsewhere. Three spectra on the right. 1: a broad hill. 2: two lines side by side. 3: one line.")
def check(c):
    page(c, FULL, 2.9)
    for k, (lamp, name) in enumerate(zip(LAMPS, "abc", strict=True)):
        y = 5.3 - 2.05 * k
        p = Plot(c, (0.8, y, 7.6, y + 1.75), (-0.0105, 0.0105), (-1.05, 1.05))
        total = sum(h for _, h in lamp)
        p.curve(lambda x, lamp=lamp, total=total: wave(lamp)(x) / total, width=1.0, n=900)
        p.axes(left=False, zero=True, bottom=False)
        letter(c, 0.35, y + 0.88, f"({name})")
    for k, (lamp, name) in enumerate(((LAMPS[2], "1"), (LAMPS[1], "2"), (LAMPS[0], "3"))):
        y = 5.3 - 2.05 * k
        q = Plot(c, (9.0, y + 0.1, 13.2, y + 1.7), (500, 2300), (0, 1.05))
        q.axes(left=False)
        if len(lamp) > 2:
            q.points([v for v, _ in lamp], [h for _, h in lamp], color=CHOSEN, width=1.5)
        else:
            q.stems([v for v, _ in lamp], [h for _, h in lamp], color=CHOSEN, width=2.4)
        letter(c, 8.55, y + 0.9, name)
    words(c, 4.2, 0.55, "path difference")
    words(c, 11.1, 0.55, "waves per centimetre")
