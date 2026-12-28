"""P10, Chapter 12, section 4 and a problem: the channel, the time on a wall, where atoms stop, two letters, a place as an energy, two channels."""

from _p10_12 import (
    ALPHA,
    BACK,
    COLD,
    EVENTS,
    FLEROVIUM,
    FULL,
    GOLD,
    GREY,
    ICE,
    INK,
    QUARTZ,
    SIGN,
    WRONG,
    Plot,
    R,
    bold,
    celsius,
    figure,
    in_gas,
    lines,
    math,
    np,
    numbers,
    on_wall,
    page,
    rect,
    sign,
    step,
    stops,
    tint,
    words,
)


def wall(k):
    """The colour of the wall at counter k: gold, then colder gold, then ice."""
    t = celsius(k)
    return tint(GOLD, 0.15) if t > 15 else tint(ICE, 0.15) if t < -80 else tint(GOLD, 0.7)


@figure("p10-12-channel-warm-to-cold", size=(FULL, 2.9), aspect="auto", kind="apparatus",
        alt="A flat channel seen from the side, 64 counters in a row above and below. The first half is gold at 21 degrees Celsius. The second half gets paler as it gets colder, and near the end it is blue for ice. Under it the temperature: flat at 21 degrees for the first half, then falling to about -160. An arrow for the gas goes from the warm end to the cold one.")
def channel(c):
    """fig:edg-channel."""
    page(c, 2.9)
    x0, x1 = 1.6, 12.9
    s = (x1 - x0) / 64
    for k in range(1, 65):
        u = x0 + (k - 1) * s
        for y in (6.15, 5.05):
            rect(c, u, y, u + s, y + 0.32, wall(k), GREY, 0.35)
    step(c, (0.3, 5.76), (12.9, 5.76), color=GREY, width=1.3)
    words(c, 0.75, 6.05, "gas", color=GREY)
    words(c, 4.4, 6.85, "gold, as warm as a room", color=ALPHA)
    words(c, 9.4, 6.85, "colder and colder gold", color=INK)
    words(c, 12.45, 6.85, "ice", color=COLD)
    f = Plot(c, (x0, 1.1, x1, 4.35), (0.5, 64.5), (-170, 40))
    f.axes(numbers((1, 16, 32, 48, 64)), numbers((0, -50, -100, -150)), "number of the counter")
    ks = np.linspace(1, 64, 253)
    f.curve(ks, [celsius(k) for k in ks], COLD, 2.0)
    words(c, x0 + 0.2, 1.4, "temperature in °C", "right", color=COLD)
    ice = next(k for k in ks if celsius(k) < -80)
    c.segment(f.at(ice, -170), f.at(ice, -80), color=GREY, width=0.8, dash="dotted")
    f.text(ice, -145, "below $-$80 °C: ice", "left", dx=-0.15, color=GREY)
    assert 55 < ice < 59


@figure("p10-12-time-on-a-wall", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The time on one place on a scale of powers of ten against the hold from 20 to 90 kilojoules per mole. Two straight lines rise: the one for -100 degrees Celsius is steeper and lies higher. A narrow band marks 0.64 to 2.4 seconds. The line for 21 degrees crosses it near 74, the line for -100 near 44.")
def sit(c):
    """fig:edg-time-on-wall."""
    page(c, 3.2)
    f = Plot(c, (1.9, 1.1, 12.9, 7.4), (20, 90), (1e-12, 1e6), (False, True))
    f.axes(numbers(range(20, 91, 10)), [(10.0**k, f"10$^{{{k}}}$") for k in range(-12, 7, 3)], "hold in kJ/mol", "time on one place in s (model)")
    (_, a), (_, b) = f.at(20, 0.64), f.at(20, 2.4)
    rect(c, 1.9, a, 12.9, b, tint(FLEROVIUM, 0.6), None, layer=BACK)
    for t, color, e1 in ((21, ALPHA, 90), (-100, COLD, 62)):
        f.curve([20, e1], [on_wall(20, t), on_wall(e1, t)], color, 2.0)
    f.text(83, on_wall(83, 21), "21 °C", "left", dx=-0.25, dy=0.2, color=ALPHA)
    f.text(37, on_wall(37, -100), "$-$100 °C", "left", dx=-0.25, dy=0.1, color=COLD)
    f.text(20, 1.24, "half-lives of the two isotopes", "right", dx=0.2, dy=0.42, color=FLEROVIUM)
    cut = [R * (t + 273.15) * math.log(1.24e13) for t in (21, -100)]
    assert 73 < cut[0] < 75 and 43 < cut[1] < 44


def scale(c, x0, x1, y, h=0.3):
    """The channel as a strip from x0 to x1 with its lower edge at y. Gives the place of a counter."""
    s = (x1 - x0) / 64
    for k in range(1, 65):
        rect(c, x0 + (k - 1) * s, y, x0 + k * s, y + h, wall(k), GREY, 0.3)
    return lambda k: x0 + (k - 0.5) * s


@figure("p10-12-where-they-stop", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="The channel as a strip, warm at the left and cold at the right. Above it the places of lead at the entrance, mercury on warm gold and radon at the cold end. Below it three rows of bars. Hold 60: all atoms at the first counters. Hold 53: a slope over the warm half. Hold 30: a low flat part and then a hill at the cold end.")
def where(c):
    """fig:edg-where-they-stop. The moving form is interactive/where-they-stop."""
    page(c, 3.5)
    at = scale(c, 1.9, 12.9, 7.0)
    for name, k, side in (("lead", 1.5, 1), ("mercury", 14, 1), ("radon", 62, -1)):
        sign(c, name, at(k), 7.75)
        words(c, at(k) + side * 0.25, 7.75, name, "right" if side > 0 else "left", color=SIGN[name][0])
    words(c, 0.1, 7.75, "found", "right", color=GREY)
    words(c, 0.1, 7.15, "channel", "right", color=GREY)
    words(c, 0.1, 6.35, "computed: where atoms with one hold decay (model)", "right")
    for hold, y, color in ((60, 4.55, WRONG), (53, 2.7, FLEROVIUM), (30, 0.85, COLD)):
        out, away = stops(hold)
        assert abs(sum(out) + away - 1) < 1e-9
        high = 1.3 / max(out)
        for k, v in enumerate(out, 1):
            if v * high > 0.003:
                rect(c, at(k) - 0.08, y, at(k) + 0.08, y + v * high, tint(color, 0.45), color, 0.5)
        c.segment((1.9, y), (12.9, y), color=INK, width=0.9)
        words(c, 0.1, y + 0.75, f"{hold} kJ/mol", "right", color=color)
        warm = 100 * sum(out[:32])
        words(c, 0.1, y + 0.3, f"warm: {warm:.0f}" + r"\,\%", "right", color=GREY, size="footnotesize")
    for k in (1, 16, 32, 48, 64):
        words(c, at(k), 0.5, str(k), size="footnotesize")
    words(c, 7.4, 0.12, "number of the counter")
    c.segment((at(32.5), 0.85), (at(32.5), 6.95), color=GREY, width=0.8, dash="dotted")
    mid = stops(53)[0]
    assert 0.85 < sum(mid[:32]) < 0.95 and sum(stops(60)[0][:32]) > 0.999 and max(range(64), key=stops(30)[0].__getitem__) + 1 > 52


@figure("p10-12-decay-tells-the-place", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Two rows. Above, event 1: at counter 9 on gold at 21 degrees Celsius flerovium-288 sends out an alpha particle, and 0.65 seconds later at the same counter its daughter breaks in two. Below, event 2: at counter 9 flerovium-289 sends out an alpha particle, the daughter travels on and decays 11.6 seconds later at counter 52, at -32 degrees.")
def letter(c):
    """fig:edg-decay-tells."""
    page(c, 3.0)
    one, two = EVENTS[0], EVENTS[1]
    assert (one["counter"], one["daughter_counter"], one["next_step_s"], one["next_step"]) == ("9", "9", "0.65", "split")
    assert (two["counter"], two["daughter_counter"], two["next_step_s"], two["daughter_temperature_C"]) == ("9", "52", "11.6", "-32")
    for y, e, name in ((4.45, one, "event 1"), (0.75, two, "event 2")):
        at = scale(c, 1.9, 12.9, y, 0.28)
        words(c, 0.1, y + 0.14, bold(name), "right")
        a, b = at(int(e["counter"])), at(int(e["daughter_counter"]))
        c.circle((a, y + 0.55), 0.2, fill=FLEROVIUM, color=FLEROVIUM, width=1.0)
        c.path([(a - 0.12, y + 0.8), (a - 0.55, y + 1.65)], color=ALPHA, width=1.8, arrow="->")
        words(c, a - 0.75, y + 1.75, r"$\alpha$", color=ALPHA)
        words(c, a - 0.75, y + 2.2, f"{e['alpha_MeV']} MeV", color=ALPHA)
        words(c, a, y - 0.35, f"counter {e['counter']}, 21 °C", size="footnotesize")
        if e is one:
            step(c, (a + 0.35, y + 0.55), (a + 2.0, y + 0.55), color=GREY, dash="dashed")
            words(c, a + 1.15, y + 0.9, "0.65 s later", color=GREY)
            for s in (-1, 1):
                c.circle((a + 3.05 + 0.2 * s, y + 0.55 + 0.08 * s), 0.15, fill="white", color=FLEROVIUM, width=1.5)
                step(c, (a + 3.05 + 0.4 * s, y + 0.6 + 0.12 * s), (a + 3.05 + 0.85 * s, y + 0.75 + 0.3 * s), color=WRONG, width=1.2)
            lines(c, a + 4.3, y + 1.15, ["the daughter breaks in two,", "still at counter 9"], pos="right")
        else:
            step(c, (a + 0.35, y + 0.75), (b - 0.35, y + 0.75), color=GREY, dash="dashed")
            words(c, (a + b) / 2, y + 1.1, "the daughter travels on, 11.6 s", color=GREY)
            c.circle((b, y + 0.55), 0.2, fill="white", color=FLEROVIUM, width=1.5)
            c.path([(b + 0.12, y + 0.8), (b + 0.55, y + 1.65)], color=ALPHA, width=1.8, arrow="->")
            words(c, b + 0.75, y + 1.75, r"$\alpha$", color=ALPHA)
            words(c, b, y - 0.35, "counter 52, $-$32 °C", size="footnotesize")


@figure("p10-12-check-place-to-energy", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The temperature at which an atom stops, from -170 to 20 degrees Celsius, against its hold from 15 to 55 kilojoules per mole. Nearly a straight line that rises: -150 degrees at 22, -100 at 31 and -50 at 39.")
def place(c):
    """fig:edg-check-place."""
    page(c, 3.0)
    f = Plot(c, (1.9, 1.1, 12.9, 6.9), (15, 55), (-175, 25))

    def hold(t):
        return R * (t + 273.15) * math.log(10 * in_gas(t) / 1e-13)
    f.axes(numbers(range(15, 56, 5)), numbers((-150, -125, -100, -75, -50, -25, 0)), "hold in kJ/mol", "temperature of the place where the atom stops, in °C (model)")
    for e in range(15, 56, 5):
        c.segment(f.at(e, -175), f.at(e, 25), color="#E5E7EB", width=0.5, layer=BACK)
    ts = np.linspace(-172, 21, 80)
    f.curve([hold(t) for t in ts], ts, COLD, 2.0)
    assert [round(hold(t), 1) for t in (-50, -75, -100, -125, -150)] == [39.3, 35.0, 30.7, 26.3, 22.0]


@figure("p10-12-problem-two-channels", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Two channels. The upper one begins with quartz, goes on with gold and ends cold: grey discs on the first counters of the quartz, blue squares where the gold begins, teal stars in the warm gold and in the cold part, red triangles at the cold end. "
            "The lower one is gold from the start: discs and squares both at the entrance, stars in the warm gold and the cold part, triangles at the cold end.")
def two(c):
    """fig:edg-problem-channels."""
    page(c, 2.7)
    parts = ((4.55, "1", ((0.9, 4.4, QUARTZ, "quartz"), (4.4, 8.9, tint(GOLD, 0.15), "gold, 21 °C"), (8.9, 13.2, ICE, "gold, colder and colder"))),
             (1.35, "2", ((0.9, 8.9, tint(GOLD, 0.15), "gold, 21 °C"), (8.9, 13.2, ICE, "gold, colder and colder"))))
    for y, name, strips in parts:
        words(c, 0.4, y + 0.6, bold(name))
        for a, b, color, what in strips:
            for v in (y, y + 1.0):
                rect(c, a, v, b, v + 0.2, color, GREY, 0.6)
            words(c, (a + b) / 2, y - 0.35, what)
    marks = {"lead": ((1.15, 1.45, 1.75), (1.15, 1.6, 2.0)), "mercury": ((4.6, 4.95, 5.5), (1.35, 1.85, 2.4)),
             "flerovium": ((6.1, 7.4, 11.9), (3.1, 4.6, 11.9)), "radon": ((12.4, 12.7, 12.95), (12.5, 12.75, 13.0))}
    for name, both in marks.items():
        for (y, _, _), xs in zip(parts, both, strict=True):
            for x in xs:
                sign(c, name, x, y + 0.45 + (0.28 if name in ("mercury", "flerovium") else 0.0), 0.11, full=False)
    words(c, 6.7, 0.25, "Four elements, four signs. Invented places.", color=GREY)
