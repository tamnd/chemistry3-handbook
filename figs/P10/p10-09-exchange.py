"""P10, Chapter 9, Page 9.2 and the start of Page 9.3: things that keep their form, a pulse with exchange and with growth, a bone, two marks in a day."""

from _p10_fol import BELL, EARTH, FILL, FULL, GREY, INK, MARK, PALE, SILENT, WARM, WATER, Plot, atom, figure, marks, np, page, tint, way, words


@figure("p10-09-river-keeps-its-shape", size=(FULL, 2.2), aspect="auto", kind="drawing", alt="Three things that keep their form while atoms go in and out: a river between two banks, the flame of a candle, a bone. Below them stand the times: seconds, less than a second, years.")
def river(c):
    """P10, Chapter 9, fig:fol-river."""
    page(c, FULL, 2.2)
    x = np.linspace(0.3, 4.1, 60)
    low, high = 2.0 + 0.3 * np.sin(1.7 * x), 3.9 + 0.3 * np.sin(1.7 * x + 0.5)
    c.polygon([*zip(x, low, strict=True), *zip(x[::-1], high[::-1], strict=True)], fill=tint(WATER, 0.82), color=None, layer=FILL)
    for y in (low, high):
        c.path(list(zip(x, y, strict=True)), color=EARTH, width=2.2)
    for k, (u, s) in enumerate(((0.75, 0.3), (1.35, 0.72), (2.0, 0.35), (2.65, 0.65), (3.3, 0.3), (3.75, 0.75))):
        y = np.interp(u, x, low) * (1 - s) + np.interp(u, x, high) * s
        atom(c, u, y, 0.11, marked=k == 2)
    way(c, (0.5, 4.75), (1.7, 4.75), color=GREY)
    way(c, (2.7, 4.75), (3.9, 4.75), color=GREY)
    words(c, 2.2, 1.05, "a river")
    words(c, 2.2, 0.5, "seconds", color=GREY)

    c.polygon([(6.2, 1.55), (7.3, 1.55), (7.3, 2.6), (6.2, 2.6)], fill="#F3E8CF", color=EARTH, width=1.1, layer=FILL)
    s = np.linspace(0, 1, 40)
    half = 0.62 * np.sin(np.pi * s ** 0.62) * (1 - 0.25 * s)
    c.polygon([*zip(6.75 + half, 2.85 + 2.1 * s, strict=True), *zip(6.75 - half[::-1], 2.85 + 2.1 * s[::-1], strict=True)], fill="#FDE68A", color="#D97706", width=1.2, layer=FILL)
    c.segment((6.75, 2.6), (6.75, 3.15), color=INK, width=1.5)
    for k, (u, v) in enumerate(((6.75, 3.35), (6.55, 3.75), (6.95, 4.0), (6.75, 4.45))):
        atom(c, u, v, 0.1, marked=k == 1, color=BELL)
    way(c, (5.1, 3.1), (6.0, 3.3), color=GREY)
    way(c, (8.4, 3.1), (7.5, 3.3), color=GREY)
    way(c, (7.05, 4.9), (7.6, 5.4), color=GREY)
    words(c, 6.75, 1.05, "a flame")
    words(c, 6.75, 0.5, "less than a second", color=GREY)

    ends = [(9.75, 3.2, 0.36), (9.75, 2.75, 0.36), (12.75, 3.2, 0.36), (12.75, 2.75, 0.36)]
    for u, v, r in ends:
        c.circle((u, v), r, color=EARTH, fill="#F7F1E3", width=1.3, layer=FILL)
    for u, v, r in ends:
        c.circle((u, v), r - 0.02, color=None, fill="#F7F1E3", layer=FILL)
    c.polygon([(9.85, 2.68), (12.65, 2.68), (12.65, 3.27), (9.85, 3.27)], fill="#F7F1E3", color=None, layer=FILL)
    for v in (2.68, 3.27):
        c.segment((10.08, v), (12.42, v), color=EARTH, width=1.3)
    for k in range(5):
        atom(c, 10.3 + 0.47 * k, 2.86 + 0.24 * (k % 2), 0.1, marked=k == 3)
    way(c, (10.5, 4.6), (10.8, 3.55), color=GREY)
    way(c, (11.8, 3.55), (12.1, 4.6), color=GREY)
    words(c, 11.25, 1.05, "a bone")
    words(c, 11.25, 0.5, "years", color=GREY)


@figure("p10-09-exchange-or-growth", size=(FULL, 2.4), aspect="auto", kind="graph", alt="A graph of the mark in a piece of bone over 100 days, with a pulse of 20 days. Both curves rise together during the pulse. After it the broken curve, growth, stays at 100. The solid curve, exchange, falls to about a quarter at day 100.")
def exchange(c):
    """P10, Chapter 9, fig:fol-exchange-or-growth."""
    page(c, FULL, 2.4)
    p = Plot(c, (1.1, 1.05, 11.0, 5.3), (0, 100), (0, 118))
    p.room(0, 20, BELL, 0.9)
    p.axes(range(0, 101, 20), (0, 50, 100), "time, d", "mark, percent of the value after the pulse")
    t = np.linspace(0, 20, 60)
    p.points(t, 5 * t, color=WARM, width=1.6, dash="dashed")
    p.points(t, 100 * (1 - np.exp(-t / 60)) / (1 - np.exp(-1 / 3)), color=BELL, width=1.8)
    p.points([20, 100], [100, 100], color=WARM, width=1.6, dash="dashed")
    t = np.linspace(20, 100, 120)
    p.points(t, 100 * np.exp(-(t - 20) / 60), color=BELL, width=1.8)
    p.text(10, 109, "pulse")
    words(c, 11.15, p.at(0, 100)[1], "growth", pos="right", color=WARM)
    words(c, 11.15, p.at(0, 26)[1], "exchange", pos="right", color=BELL)
    p.text(66, 82, "food without a mark", color=GREY)
    p.text(98, 8, "model", color=GREY, pos="left")


def bone(t):
    """An invented bone: 60 percent of the mark in a quick part, 40 percent in a slow one."""
    return 60 * np.exp(-t / 22) + 40 * np.exp(-t / 180)


@figure("p10-09-check-bone-of-an-adult", size=(FULL, 2.3), aspect="auto", kind="graph", alt="A falling curve of the mark in a bone, from 100 percent at the day when the marked food was stopped to half after about 30 days and about 21 percent after 120 days. It gets flatter with the time.")
def check_bone(c):
    """P10, Chapter 9, fig:fol-check-bone."""
    page(c, FULL, 2.3)
    p = Plot(c, (1.2, 1.05, 12.9, 5.05), (0, 120), (0, 100))
    for y in (25, 50, 75, 100):
        p.level(y, color=PALE, width=0.6, dash="solid")
    for x in range(10, 121, 10):
        p.upright(x, color=PALE, width=0.6, dash="solid")
    p.axes(range(0, 121, 10), (0, 25, 50, 75, 100), "time after the marked food, d", "mark in the bone, percent")
    p.curve(bone, color=BELL, width=1.9)
    t = np.array([0, 5, 10, 20, 40, 60, 90, 120])
    p.dots(t, bone(t), r=2.0, color=BELL, hollow=True)


@figure("p10-09-twenty-minutes-or-five-thousand-years", size=(FULL, 2.1), aspect="auto", kind="graph", alt="Two curves over 24 hours. Carbon-14 stays at 100 percent. Carbon-11 falls from 100 percent to nearly zero within three hours.")
def twenty(c):
    """P10, Chapter 9, fig:fol-twenty-minutes."""
    page(c, FULL, 2.1)
    p = Plot(c, (1.2, 1.05, 12.9, 4.55), (0, 24), (0, 108))
    p.axes(range(0, 25, 3), (0, 50, 100), "time, h", "marked atoms that are left, percent")
    t = np.linspace(0, 24, 500)
    p.points(t, [100 * marks.left("C-11", 3600 * u) for u in t], color=WARM, width=1.9)
    p.points(t, [100 * marks.left("C-14", 3600 * u) for u in t], color=SILENT, width=1.9)
    p.text(12, 86, "carbon-14, half-life 5,700 years", color=SILENT)
    p.show("carbon-11, half-life 20 minutes", (3.4, 42), 0.62, 100 * marks.left("C-11", 3600 * 0.62), pos="right", color=WARM)
