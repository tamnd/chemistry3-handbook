"""P10, Chapter 5, Section 5.4: a hundred photons at four half layers, half layers of water and lead, a wall and a lottery, thick enough, narrow and broad, and a check."""

# names
from _p10_rys import ALPHA, BACK, COUNT, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, PAPER, RIGHT, WATER, WHO, WRONG, W, counter, cross, curve, dot, figure, half, hook, line, math, page, plot, powers, random, rect, says, share, slab, tint, wave, words
# end


@figure("p10-05-photons-in-layers", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A hundred thin lines enter from the left and meet four equal layers. In each layer about half of the lines that are left end at a dot. Behind the layers 51, 27, 11 and 5 lines are left.")
def hundred(c):
    page(c, FULL, 2.8)
    y0, y1, first, wide, gap = 0.7, 6.0, 2.1, 1.75, 0.75
    rng = random.Random(6)
    xs = [first + k * (wide + gap) for k in range(4)]
    for k, x in enumerate(xs):
        slab(c, x, y0, x + wide, y1, WATER, 0.82)
        words(c, x + wide / 2, 0.35, ("first", "second", "third", "fourth")[k])
    left = [100, 0, 0, 0, 0]
    for i in range(100):
        y = y0 + 0.05 + (y1 - y0 - 0.1) * i / 99
        deep = rng.expovariate(math.log(2))                       # in half layers
        k = int(deep)
        for j in range(4):
            left[j + 1] += deep >= j + 1
        end = xs[k] + (deep - k) * wide if k < 4 else 12.5
        c.segment((0.6, y), (end, y), color=GAMMA, width=0.55)
        if k < 4:
            c.circle((end, y), 0.035, fill=GAMMA, color=GAMMA, width=0.3, layer=MAIN)
    assert left == [100, 51, 27, 11, 5], left
    for n, x in zip(left, [1.35, *[x + wide + gap / 2 for x in xs[:3]], 12.1]):
        words(c, x, y1 + 0.4, str(n), colour=GAMMA)
    says(c, W - 0.05, 0.35, "model")


@figure("p10-05-half-layers-of-two-materials", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Bars on a scale in steps of ten, from 0.1 millimetres to one metre. For four energies the half layer of water is 45, 72, 81 and 119 millimetres. That of lead is 0.26, 3.9, 5.5 and 11.5 millimetres.")
def halves(c):
    page(c, FULL, 2.9)
    x0, x1, lo, hi = 3.9, 12.9, -1, 3

    def at(mm):
        return x0 + (x1 - x0) * (math.log10(mm) - lo) / (hi - lo)
    for p, t in ((-1, "0.1 mm"), (0, "1 mm"), (1, "1 cm"), (2, "10 cm"), (3, "1 m")):
        c.segment((at(10**p), 0.95), (at(10**p), 6.6), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), 0.62, t)
    shown = {("water", 140.5): "4.5 cm", ("water", 511.0): "7.2 cm", ("water", 661.7): "8.1 cm", ("water", 1461.0): "11.9 cm",
             ("lead", 140.5): "0.26 mm", ("lead", 511.0): "3.9 mm", ("lead", 661.7): "5.5 mm", ("lead", 1461.0): "11.5 mm"}
    for k, e in enumerate(WHO):
        y = 5.95 - 1.4 * k
        words(c, x0 - 0.15, y, [WHO[e], f"{e:g} keV" if e != 661.7 else "661.7 keV"], pos="left", gap=0)
        for m, d, colour in (("water", 0.24, WATER), ("lead", -0.24, LEAD)):
            mm = 10 * half(m, e)
            rect(c, x0, y + d - 0.2, at(mm), y + d + 0.2, colour=colour, width=0.9, fill=tint(colour, 0.6))
            number, unit = shown[m, e].split()
            assert abs(float(number) * (10 if unit == "cm" else 1) / mm - 1) < 0.011
            rect(c, at(mm) + 0.05, y + d - 0.19, at(mm) + 2.0, y + d + 0.19, colour=None, width=0, fill="#ffffff", layer=BACK)
            words(c, at(mm) + 0.12, y + d, ("water " if m == "water" else "lead ") + shown[m, e], pos="right", gap=0, colour=colour)
    c.segment((x0, 0.95), (x0, 6.6), width=0.9)
    words(c, (x0 + x1) / 2, 0.22, "half layer", colour="mutedtext")


@figure("p10-05-wall-or-lottery", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs of what is left in percent. Left, alpha particles in water over 0 to 80 micrometres: the line stays at 100 and falls steeply to zero at 43. Right, photons in water over 0 to 40 centimetres: the curve falls from the start, to 50 at 8.1 centimetres and to 3 at 40.")
def wall(c):
    page(c, FULL, 2.3)
    at = plot(c, (1.25, 1.2, 6.0, 4.85), (0, 80), (0, 105), (0, 20, 40, 60, 80), (0, 50, 100), "depth in water in µm", "alpha particles left, percent")
    c.path([at(0, 100), at(41.6, 100), at(42.4, 93), at(43.1, 50), at(43.8, 7), at(44.6, 0), at(80, 0)], color=ALPHA, width=2.4)
    words(c, *at(60, 32), "nothing")
    at = plot(c, (8.1, 1.2, 12.85, 4.85), (0, 40), (0, 105), (0, 10, 20, 30, 40), (0, 50, 100), "depth in water in cm", "photons left, percent")
    curve(c, at, lambda x: 100 * share("water", 661.7, x), 0, 40, GAMMA, 2.4)
    h = half("water", 661.7)
    c.path([at(0, 50), at(h, 50), at(h, 0)], color="mutedtext", width=0.8, dash="dashed")
    words(c, *at(30, 32), "never nothing")
    assert round(h, 1) == 8.1 and round(100 * share("water", 661.7, 40)) == 3


@figure("p10-05-error-thick-enough", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Photons go from the left into a thick grey wall with ten stripes. Behind it hang two notices. The upper one says that nothing comes through, and it has a red cross. The lower one says that one of 1,024 comes through, and it has a green hook. A single photon leaves the wall.")
def thick(c):
    page(c, FULL, 2.3)
    x0, y0, y1, w = 3.3, 0.6, 5.3, 0.36
    for k in range(10):
        slab(c, x0 + k * w, y0, x0 + (k + 1) * w, y1, LEAD, 0.72 if k % 2 else 0.6, 0.6)
    for k in range(9):
        y = y0 + 0.35 + k * 0.5
        wave(c, 0.5, y, x0 - 0.1, y, GAMMA, 0.07, 0.28, 1.2)
    x1 = x0 + 10 * w
    wave(c, x1, 1.05, 8.6, 1.05, GAMMA, 0.07, 0.28, 1.2)
    words(c, x0 + 5 * w, 0.28, "ten half layers")
    for y, rows, good in ((4.2, ["Nothing", "comes through."], False), (2.35, ["One of 1,024", "comes through."], True)):
        rect(c, 7.7, y - 0.65, 11.6, y + 0.65, colour=RIGHT if good else WRONG, width=1.3, fill="#ffffff")
        words(c, 9.65, y, rows)
        (hook if good else cross)(c, 12.3, y, 0.25)
    assert 2**10 == 1024


@figure("p10-05-narrow-and-broad", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, a narrow beam comes through a hole in a lead plate, crosses a slab of water and reaches a small counter. One photon is thrown aside in the slab and misses the counter. Right, a wide beam falls on the whole slab. One photon is thrown out of its way to the counter, and another one that would have missed is thrown towards it.")
def narrow(c):
    page(c, FULL, 2.7)
    h = 2.54 * 2.7
    for x0, title in ((0.1, "a narrow beam"), (6.75, "a broad beam")):
        words(c, x0 + 3.2, h - 0.3, title)
        slab(c, x0 + 2.4, 0.8, x0 + 4.0, 5.9, WATER, 0.82)
        counter(c, x0 + 4.75, 3.0, "12", 0.55)
    words(c, 3.3, 0.45, "water")
    words(c, 9.95, 0.45, "water")
    y = 3.35                                                        # the height of the window of the counter
    # narrow
    slab(c, 1.1, 0.8, 1.5, y - 0.22, LEAD, 0.6)
    slab(c, 1.1, y + 0.22, 1.5, 5.9, LEAD, 0.6)
    words(c, 1.3, 0.45, "lead")
    wave(c, 0.2, y + 0.1, 4.75, y + 0.1, GAMMA, 0.05, 0.26, 1.2)
    wave(c, 0.2, y - 0.1, 3.2, y - 0.1, GAMMA, 0.05, 0.26, 1.2, tip=False)
    dot(c, 3.2, y - 0.1, GAMMA, 0.09)
    wave(c, 3.25, y - 0.2, 5.4, 1.2, GAMMA, 0.05, 0.32, 1.2)
    words(c, 5.45, 0.82, "it misses")
    # broad
    x0 = 6.75
    for v in (5.5, 4.95, 4.4, 2.3, 1.75, 1.2):
        if v != 4.95:
            wave(c, x0 + 0.1, v, x0 + 4.7, v, GAMMA, 0.05, 0.26, 1.2)
    wave(c, x0 + 0.1, y + 0.1, x0 + 4.72, y + 0.1, GAMMA, 0.05, 0.26, 1.2)
    wave(c, x0 + 0.1, y - 0.12, x0 + 3.2, y - 0.12, GAMMA, 0.05, 0.26, 1.2, tip=False)
    dot(c, x0 + 3.2, y - 0.12, GAMMA, 0.09)
    wave(c, x0 + 3.27, y - 0.22, x0 + 5.0, 0.95, GAMMA, 0.05, 0.32, 1.2)
    wave(c, x0 + 0.1, 4.95, x0 + 2.95, 4.95, GAMMA, 0.05, 0.26, 1.2, tip=False)
    dot(c, x0 + 2.95, 4.95, LINE, 0.09)
    wave(c, x0 + 3.0, 4.86, x0 + 4.8, y + 0.24, LINE, 0.05, 0.32, 1.4)
    words(c, x0 + 4.85, 4.55, ["thrown", "into it"], pos="right", gap=0, colour=LINE)


@figure("p10-05-check-how-much-passes", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two straight lines on an upright scale in steps of ten, over a thickness from 0 to 20 centimetres. Both begin at 100 percent. Line A falls to 50 percent at 2 centimetres and to 0.1 percent at 20. Line B falls to 50 percent at 5 centimetres and to 6 percent at 20.")
def check(c):
    page(c, FULL, 2.6)
    box = (1.7, 1.15, 12.6, 5.7)

    def at(x, v):
        return box[0] + (box[2] - box[0]) * x / 20, box[1] + (box[3] - box[1]) * (math.log10(v) + 1) / 3
    for v in (0.1, 1, 10, 100):
        for k in range(1, 10):
            if v * k <= 100:
                c.segment(at(0, v * k), at(20, v * k), color="light", width=0.8 if k in (1, 5) else 0.35, layer=BACK)
        words(c, at(0, v)[0] - 0.12, at(0, v)[1], f"{v:g}", pos="left", gap=0)
        if v < 100:
            words(c, at(0, 5 * v)[0] - 0.12, at(0, 5 * v)[1], f"{5 * v:g}", pos="left", gap=0, colour="mutedtext")
    for x in range(0, 21, 1):
        c.segment(at(x, 0.1), at(x, 100), color="light", width=0.8 if x % 5 == 0 else 0.35, layer=BACK)
        if x % 5 == 0:
            words(c, at(x, 0.1)[0], box[1] - 0.32, str(x))
    c.path([(box[0], box[1]), (box[2] + 0.3, box[1])], arrow="->", width=1.0)
    c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
    words(c, box[0] - 0.25, box[3] + 0.58, "percent that passes", pos="right", colour="mutedtext")
    words(c, (box[0] + box[2]) / 2, 0.35, "thickness in cm", colour="mutedtext")
    for t, hl, colour, x in (("A", 2.0, COUNT, 11.5), ("B", 5.0, "#7C3AED", 13.0)):
        line(c, at, ((0, 100), (20, 100 * 0.5 ** (20 / hl))), colour, 2.2)
        p = at(x, 100 * 0.5 ** (x / hl))
        rect(c, p[0] + 0.2, p[1] + 0.06, p[0] + 0.55, p[1] + 0.44, colour=None, width=0, fill="#ffffff", layer=MAIN)
        words(c, p[0] + 0.37, p[1] + 0.25, t, colour=colour)
