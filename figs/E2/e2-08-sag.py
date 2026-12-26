"""E2, Chapter 8: the river below a pipe. The first look, the two hands, the sag, the river, two towns, two rivers, the error."""

from _e2_08 import (
    AIR,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    FULL_AT,
    GREY,
    INK,
    KD,
    KR,
    S20,
    SOIL,
    STUFF,
    WASTE,
    Plot,
    cross,
    dotted,
    figure,
    flow,
    ground,
    house,
    lack,
    left,
    lowest,
    np,
    page,
    room,
    swimmer,
    tint,
    walk,
    waves,
    words,
)

KM = 43.2                                 # km that the river goes in a day at half a metre in a second


def grid(p, ys, color=GREY):
    for y in ys:
        p.level(y, color=tint(color, 0.78), width=0.4, dash="solid")


@figure("e2-08-look-here-first", size=(FULL, 2.6), kind="graph",
        alt="The oxygen in a river along its way, from 0 to 10 milligrams in a litre. Up to a brown arrow, the waste water of a town, the line is level at 8. Behind the arrow it falls slowly, is lowest at about 90 kilometres, and rises again far down the river.")
def look(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.3, 13.0, 5.9), (-80, 300), (0, 10))
    p.axes(range(0, 301, 100), range(0, 11, 2), "kilometres down the river", "oxygen, mg/L")
    grid(p, range(2, 11, 2))
    x = np.linspace(0, 300, 300)
    p.points([-80, 0], [S20 - 1, S20 - 1], STUFF, 2.2)
    p.points(x, S20 - lack(x / KM), STUFF, 2.2)
    u, v = p.at(0, S20 - 1)
    c.arrow((u, v + 1.3), (u, v + 0.12), color=WASTE, width=2.8)
    words(c, u + 0.25, v + 1.05, "the waste water of a town", WASTE, pos="right")
    p.text(200, 2.0, "Where is the danger?")


@figure("e2-08-two-hands-on-one-level", size=(FULL, 3.0), kind="drawing",
        alt="Two tubs with a tap above and a hole below, and a broken line for the saturation near the top of each. Left, just below the pipe: the level is high, a thin arrow comes in from the air and a wide arrow goes out to the microbes, so the level falls. Right, far down the river: the level is low, a wide arrow comes in and a thin one goes out, so the level rises.")
def hands(c):
    page(c, FULL, 3.0)
    for x, level, more, less, name, does in ((3.5, 0.74, 0.12, 0.55, "just below the pipe", "the level falls"), (10.2, 0.32, 0.5, 0.16, "far down the river", "the level rises")):
        x0, x1, y0, y1 = x - 1.8, x + 1.8, 2.5, 4.95
        top = y0 + level * (y1 - y0)
        c.polygon([(x0, y0), (x1, y0), (x1, top), (x0, top)], fill=tint(BLUE, 0.35), color=None, layer=FILL)
        c.segment((x0, top), (x1, top), color="#0369A1", width=1.3)
        hole = 0.42
        c.path([(x0, y1), (x0, y0), (x - hole, y0)], color=INK, width=2.0)
        c.path([(x + hole, y0), (x1, y0), (x1, y1)], color=INK, width=2.0)
        c.segment((x0 - 0.25, 4.72), (x1 + 0.25, 4.72), color=GREY, width=1.1, dash="dashed")
        flow(c, (x, 6.5), (x, 5.15), more, color=STUFF)
        flow(c, (x, 2.35), (x, 1.1), less, source=False, color=WASTE)
        words(c, x, 7.15, rf"\textbf{{{name}}}")
        words(c, x - 0.6, 5.95, "from the air", STUFF, pos="left")
        words(c, x - 0.6, 1.75, "to the microbes", WASTE, pos="left")
        down = level > 0.5
        c.arrow((x + 1.1, top - 0.1 if down else top + 0.1), (x + 1.1, top - 0.85 if down else top + 0.85), color=INK, width=1.8)
        words(c, x, 0.55, does)
    words(c, 6.85, 5.25, "full: the saturation", GREY, size=FINE, halo=True)


@figure("e2-08-sag", size=(FULL, 3.3), kind="graph",
        alt="Milligrams in a litre against days after the pipe, 0 to 10. The oxygen begins at 8.1, falls to 3.8 at 2.1 days and rises again toward a level dashed line at 9.1. A brown broken line, the demand that is left, falls from 20 toward zero. Eleven small rings of a walk in half days lie a little below the oxygen line around its lowest place.")
def sag(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.4, 1.25, 12.9, 7.6), (0, 10), (0, 20))
    p.axes(range(0, 11, 1), range(0, 21, 4), "days after the pipe", "mg/L")
    grid(p, range(4, 21, 4))
    t = np.linspace(0, 10, 400)
    dotted(p, S20, "saturation, 9.1", 9.9, GREY, pos="left")
    p.points(t, left(t), WASTE, 1.6, "dashed")
    p.points(t, S20 - lack(t), STUFF, 2.2)
    steps = walk()
    p.dots([a for a, _ in steps], [b for _, b in steps], 2.0, INK, hollow=True)
    day, d = lowest()
    p.show("lowest: 3.8 mg/L after 2.1 days", (3.05, 1.5), day + 0.03, S20 - d - 0.35, STUFF, pos="right")
    p.text(1.75, 14.3, "oxygen demand that is left", WASTE, pos="right")
    p.text(6.6, 5.6, "oxygen", STUFF, pos="right")
    p.dots([6.05], [15.95], 2.0, INK, hollow=True)
    p.text(6.25, 16.0, "the walk in half days", pos="right", size=FINE)


@figure("e2-08-river-with-the-curve", size=(FULL, 3.2), kind="drawing",
        alt="Above a curve of the oxygen along 260 kilometres. It falls from 8 to 3.8 milligrams in a litre at 92 kilometres and rises again. Below it the river from the side: a town with a pipe at the left, where two fish swim, and a second town at 92 kilometres, where three fish hang under the surface. Far to the right a fish swims again.")
def river(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.3, 3.75, 13.0, 7.35), (0, 260), (0, 10))
    p.axes((), (0, 5, 10), "", "oxygen, mg/L")
    x = np.linspace(0, 260, 300)
    p.points(x, S20 - lack(x / KM), STUFF, 2.2)
    day, d = lowest()
    far = day * KM
    assert round(far) == 92
    c.segment(p.at(far, S20 - d), (p.at(far, 0)[0], 2.45), color=GREY, width=0.9, dash="dashed")
    p.text(far, 6.9, "lowest at 92 km", STUFF)
    room(c, 1.3, 0.95, 13.0, 1.95, tint(BLUE, 0.35), None)
    waves(c, 1.3, 13.0, 1.95)
    ground(c, 1.3, 13.0, 0.95)
    for k in range(4):
        house(c, 1.75 + 0.55 * k, 2.35, 0.5, 0.38 + 0.08 * (k % 2), chimney=k == 1)
    c.polygon([(1.3, 1.95), (3.9, 1.95), (3.7, 2.35), (1.3, 2.35)], fill=tint(SOIL, 0.6), color=SOIL, width=0.9)
    c.polygon([(1.28, 1.98), (1.62, 1.98), (1.62, 2.24), (1.28, 2.24)], fill="#9CA3AF", color=INK, width=0.9)
    c.path([(1.62, 2.1), (1.95, 1.9), (2.1, 1.5)], color=WASTE, width=2.4)
    u = p.at(far, 0)[0]
    for k in range(3):
        house(c, u - 0.6 + 0.6 * k, 2.35, 0.5, 0.42, chimney=False)
    c.polygon([(u - 1.2, 1.95), (u + 1.2, 1.95), (u + 1.05, 2.35), (u - 1.05, 2.35)], fill=tint(SOIL, 0.6), color=SOIL, width=0.9)
    swimmer(c, 2.75, 1.3, 0.24, 0, right=True)
    swimmer(c, 3.7, 1.55, 0.2, 0, right=True)
    for a in (-0.7, 0.05, 0.75):
        swimmer(c, u + a, 1.72, 0.2, 60, right=True)
    swimmer(c, 11.4, 1.4, 0.24, 0, right=True)
    for v in range(0, 261, 50):
        a = p.at(v, 0)[0]
        c.segment((a, 0.73), (a, 0.62), color=INK, width=0.7)
        words(c, a, 0.36, f"{v}" + (" km" if v == 250 else ""), size=FINE)
    c.arrow((8.4, 2.45), (9.8, 2.45), color="#0369A1", width=1.4)
    words(c, 9.95, 2.45, "half a metre in a second", "#0369A1", pos="right", size=FINE)


@figure("e2-08-two-pipes", size=(FULL, 2.9), kind="graph",
        alt="Oxygen from 0 to 10 milligrams in a litre against days after the first pipe. Both lines fall together to 6.3 at two days. There a second arrow comes in. The full line falls on to 4.4 at 3.7 days and rises slowly. The broken line, with the first town only, rises from two days on.")
def pipes(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.25, 12.9, 6.6), (0, 10), (0, 10))
    p.axes(range(0, 11, 1), range(0, 11, 2), "days after the first pipe", "oxygen, mg/L")
    grid(p, (2, 4, 6, 8, 10))
    t = np.linspace(0, 10, 1000)
    one = lack(t, 10.0)
    both = one + np.where(t > 2, lack(np.clip(t - 2, 0, None), 10.0, 0.0), 0)
    k = int(np.argmax(both))
    assert abs(t[k] - 3.65) < 0.02 and abs(both[k] - 4.72) < 0.005
    dotted(p, S20, "saturation", 9.9, GREY, pos="left")
    p.points(t[t >= 2], S20 - one[t >= 2], STUFF, 1.6, "dashed")
    p.points(t, S20 - both, STUFF, 2.2)
    for x, y, said in ((0, S20 - 1, "the first town"), (2, S20 - float(lack(2, 10.0)), "the second town")):
        u, v = p.at(x, y)
        c.arrow((u + (0.12 if x == 0 else 0), v - 1.5), (u + (0.12 if x == 0 else 0), v - 0.15), color=WASTE, width=2.4)
        words(c, u + (0.0 if x else 0.25), v - (1.8 if x else 1.35), said, WASTE, pos="center" if x else "right", size=FINE)
    p.text(4.0, 3.6, "4.4 mg/L", STUFF, pos="center")
    p.text(5.0, 8.35, "the first town only", STUFF, pos="center", size=FINE)
    p.text(7.0, 5.6, "both", STUFF)


@figure("e2-08-four-rivers", size=(FULL, 2.9), kind="graph",
        alt="Oxygen from 0 to 10 milligrams in a litre against days after the pipe, for four rivers that start near 8 or 7. The river of the text falls to 3.8 at 2.1 days. With half of the waste the lowest is 6.3, with twice as much new air 5.8 at 1.4 days, and in a warm summer of 25 degrees 2.6 at 1.8 days.")
def four(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.25, 12.9, 6.6), (0, 10), (0, 10))
    p.axes(range(0, 11, 1), range(0, 11, 2), "days after the pipe", "oxygen, mg/L")
    grid(p, (2, 4, 6, 8, 10))
    t = np.linspace(0, 10, 600)
    warm = {"kd": KD * 1.047 ** 5, "kr": KR * 1.024 ** 5}
    for full, change, day, low, style, width, color in (
            (S20, {}, 2.1, 3.8, "solid", 2.4, STUFF), (S20, {"l0": 10.0}, 2.0, 6.3, "dashed", 1.8, STUFF),
            (S20, {"kr": 1.2}, 1.4, 5.8, "solid", 1.6, AIR), (FULL_AT[25], warm, 1.8, 2.6, "solid", 1.6, WASTE)):
        when, most = lowest(**change)
        assert abs(when - day) < 0.05 and abs(full - most - low) < 0.05, (when, full - most)
        p.points(t, full - lack(t, **change), color, width, style)
        p.dots([when], [full - most], 2.4, color)
    p.text(1.1, 7.35, "half of the waste", STUFF, pos="right", size=FINE)
    p.text(2.35, 5.45, "twice the new air", AIR, pos="right", size=FINE)
    p.text(1.75, 4.6, "as it was", STUFF, pos="right", size=FINE)
    p.text(3.4, 2.65, "a warm summer, 25 °C", WASTE, pos="right", size=FINE)


@figure("e2-08-check-sag", size=(FULL, 2.6), kind="graph",
        alt="Oxygen from 0 to 10 milligrams in a litre against 0 to 10 days after a pipe, on squared paper, for two rivers. Both start at 8. Line 1 falls to about 2.5 at two and a half days and rises slowly. Line 2 falls only to about 6.3 after one day and is soon near the saturation.")
def two(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.25, 12.9, 5.8), (0, 10), (0, 10))
    p.axes(range(0, 11, 1), range(0, 11, 2), "days after the pipe", "oxygen, mg/L")
    grid(p, range(1, 11))
    for x in range(1, 11):
        p.upright(x, color=tint(GREY, 0.78), width=0.4, dash="solid")
    t = np.linspace(0, 10, 400)
    dotted(p, S20, "saturation", 5.6, GREY, pos="center")
    for kr, dash in ((0.42, "solid"), (1.6, "solid")):
        p.points(t, S20 - lack(t, kr=kr), INK, 1.8, dash)
    p.text(4.6, 2.7, r"\textbf{1}", halo=True)
    p.text(2.3, 7.95, r"\textbf{2}", halo=True)


@figure("e2-08-error-worst-at-the-pipe", size=(FULL, 2.6), kind="graph",
        alt="Oxygen against the way down the river. A grey broken curve drops straight down at the pipe and then only rises; it is struck out. A red full curve falls slowly, has its lowest place far below the pipe, and rises.")
def error(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.1, 12.9, 5.8), (-1.6, 7), (0, 10))
    p.axes((), (0, 5, 10), "the way down the river", "oxygen, mg/L")
    t = np.linspace(0, 7, 300)
    day, d = lowest()
    wrong = S20 - d * np.exp(-0.45 * t)
    p.points([-1.6, 0, *t], [S20 - 1, S20 - 1, *wrong], GREY, 1.8, "dashed")
    p.points([-1.6, 0, *t], [S20 - 1, S20 - 1, *(S20 - lack(t))], STUFF, 2.2)
    cross(c, *p.at(0.5, 5.0), 0.3)
    u, v = p.at(0, 0)
    c.arrow((u, 6.35), (u, p.at(0, S20 - 0.8)[1]), color=WASTE, width=2.4)
    words(c, u + 0.2, 6.2, "the pipe", WASTE, pos="right", size=FINE)
    p.text(1.2, 8.9, "wrong: worst at the pipe", GREY, pos="right", size=FINE, halo=True)
    p.text(day, 2.6, "right: worst far below", STUFF)


