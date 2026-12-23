"""F5, Chapter 7: the paper wheel, the figures of two problems and one answer, and the four choices of the summary."""

from _f5_07 import CHOSEN, FINE, FULL, INK, LOST, PAPER, RAW, Plot, card, figure, letter, mean_of, np, page, tint, words

RED = "#BE123C"


def spoke(c, x, y, r, place, width=1.6):
    a = np.pi / 2 - 2 * np.pi * place / 8
    c.segment((x, y), (x + r * np.cos(a), y + r * np.sin(a)), color=RED, width=width)


@figure("f5-07-lab-wheel-strips", size=(FULL, 2.0), kind="drawing",
        alt="Left, a paper wheel with one red spoke lies on its road. Eight places are marked round it, 0 at the top and then with the clock to 7. The spoke points to 3. Right, strip A with eight small circles, numbered 0 to 7. In 0 to 3 the spoke is drawn, each time one place further on. The other four are empty.")
def wheel(c):
    page(c, FULL, 2.0)
    x, y = 2.4, 2.55
    c.circle((x, y), 1.45, color=RAW, width=0.9, fill=PAPER)
    c.circle((x, y), 1.2, color=INK, width=1.1, fill="white")
    spoke(c, x, y, 1.2, 3, 2.4)
    c.point((x, y), color=INK, r=2)
    for n in range(8):
        a = np.pi / 2 - 2 * np.pi * n / 8
        c.segment((x + 1.45 * np.cos(a), y + 1.45 * np.sin(a)), (x + 1.58 * np.cos(a), y + 1.58 * np.sin(a)), color=INK, width=1.0)
        words(c, x + 1.88 * np.cos(a), y + 1.88 * np.sin(a), str(n))
    c.polygon([(5.2, 1.7), (13.2, 1.7), (13.2, 3.3), (5.2, 3.3)], fill=PAPER, color=RAW, width=0.9)
    for n in range(8):
        u = 5.72 + 0.995 * n
        c.circle((u, 2.65), 0.4, color=INK, width=0.9, fill="white")
        if n < 4:
            spoke(c, u, 2.65, 0.4, n)
        words(c, u, 1.98, str(n), size=FINE)
    words(c, 5.2, 3.75, "strip A, half filled", pos="right")
    words(c, 5.2, 1.2, "The letter stands on the back.", RAW, pos="right")


T = np.arange(2000) / 1000
PEAK = np.exp(-((T - 0.9) / 0.16) ** 2 / 2)
HUM = PEAK + 0.12 * np.sin(2 * np.pi * 50 * T)


@figure("f5-07-problem-hum-of-the-mains", size=(FULL, 2.2), kind="graph",
        alt="Left, a record of 2 seconds with one broad peak at 0.9 seconds and a fine wobble all along it. Right, a piece from 1.6 to 1.7 seconds, drawn wide: five even swings.")
def hum(c):
    page(c, FULL, 2.2)
    p = Plot(c, (0.5, 1.15, 7.2, 4.8), (0, 2), (-0.25, 1.25))
    p.points(T, HUM, width=0.6)
    p.axes((0, 0.5, 1, 1.5, 2), xlabel="time in s", left=False)
    p.room(1.6, 1.7, k=0.7)
    q = Plot(c, (8.6, 1.15, 13.0, 4.0), (1.6, 1.7), (-0.2, 0.2))
    c.polygon([(8.6, 1.15), (13.0, 1.15), (13.0, 4.0), (8.6, 4.0)], fill=tint(CHOSEN, 0.93), color=None)
    part = (T >= 1.5995) & (T <= 1.7005)
    q.points(T[part], HUM[part], width=1.0)
    q.dots(T[part], HUM[part], r=1.2)
    q.axes((1.6, 1.65, 1.7), xlabel="time in s", left=False, fx="{:.2f}")
    c.segment(p.at(1.7, 0.2), (8.6, 4.0), color=RAW, width=0.6, dash="dashed")
    c.segment(p.at(1.7, -0.25), (8.6, 1.15), color=RAW, width=0.6, dash="dashed")
    words(c, 10.8, 4.5, "0.1 s of it")


@figure("f5-07-answer-hum", size=(4.8, 1.9), kind="graph",
        alt="The transform of the record against turns per second from 0 to 80. A high hill stands at 0 to 4, and one thin line at 50. Between them the curve is flat.")
def answer(c):
    page(c, 4.8, 1.9)
    size = np.abs(np.fft.rfft(HUM)) / 1000
    f = np.arange(len(size)) / 2
    assert f[20 + int(np.argmax(size[20:]))] == 50 and abs(size[100] - 0.12) < 1e-3
    p = Plot(c, (0.9, 1.15, 11.8, 4.5), (0, 80), (0, 0.44))
    keep = f <= 80
    p.points(f[keep], size[keep], color=CHOSEN, width=1.4)
    p.axes((0, 10, 20, 30, 40, 50, 60, 70, 80), xlabel="turns per second", left=True)
    p.text(5, 0.33, "the peak", pos="right")
    p.text(50, 0.17, "the hum")


J, CENTRE, TAU, STEP, ALL = 7.1, -422.1, 0.5, 1 / 4807.6923, 16384          # the model of F1, Chapter 10
GROUP = [(CENTRE + J * k, 2 * w / 8) for k, w in ((-1.5, 1), (-0.5, 3), (0.5, 3), (1.5, 1))]


@figure("f5-07-problem-ethanol-hum", size=(FULL, 2.4), kind="graph",
        alt="Sizes of the transform between minus 450 and minus 395 turns per second. Dots, close together, make four lines about 7 apart, the two in the middle three times as high as the outer ones. Five open rings, 12 apart, lie on one broad low hill.")
def ethanol(c):
    page(c, FULL, 2.4)
    p = Plot(c, (0.9, 1.15, 13.0, 5.4), (-450, -395), (0, 0.42))
    for n, hollow in ((ALL, False), (400, True)):
        t = np.arange(n) * STEP
        y = sum(a * np.exp(2j * np.pi * f * t) for f, a in GROUP) * np.exp(-t / TAU)
        size = np.abs(np.fft.fft(y)) * STEP
        f = np.fft.fftfreq(n, STEP)
        order = np.argsort(f)
        f, size = f[order], size[order]
        keep = (f > -450) & (f < -395)
        p.points(f[keep], size[keep], color="#C4C9D1" if not hollow else LOST, width=0.7, dash="dashed" if hollow else "solid")
        p.dots(f[keep], size[keep], r=3.4 if hollow else 1.5, color=LOST if hollow else INK, hollow=hollow)
    p.axes((-450, -440, -430, -420, -410, -400), xlabel="turns per second")
    p.text(-408, 0.34, "all 16,384 readings", pos="right")
    c.point(p.at(-409.3, 0.34), color=INK, r=1.5)
    p.text(-408, 0.28, "the first 400", LOST, pos="right")
    c.point(p.at(-409.3, 0.28), color=LOST, r=3.4, hollow=True)


@figure("f5-07-summary-spectra", size=(FULL, 2.9), kind="drawing",
        alt="Four cards in a row, joined by arrows. How long: a record cut at both ends; buys narrow lines, costs time. How often: a wave with dots on it; buys a longer axis, costs readings. How soft: a record that fades; buys small feet, costs width. How smooth: a noisy curve with a smooth one; buys less noise, costs lower and wider peaks.")
def summary(c):
    page(c, FULL, 2.9)
    x = np.linspace(-1, 1, 241)
    wavy = np.cos(2 * np.pi * 5 * x)
    k = np.arange(-24, 25)
    rough = np.exp(-(k / 6) ** 2 / 2) + 0.13 * noise_of(49)
    texts = (("1", "how long", "narrow lines", "time"), ("2", "how often", "a longer axis", "more readings"), ("3", "how soft", "small feet", "wider lines"), ("4", "how smooth", "less noise", "lower, wider peaks"))
    for n, (num, title, buys, costs) in enumerate(texts):
        x0 = 0.05 + 3.4 * n
        card(c, x0, 0.1, x0 + 3.1, 7.2, fill="#FBFCFD")
        letter(c, x0 + 0.4, 6.75, num, CHOSEN)
        words(c, x0 + 0.7, 6.75, title, pos="right")
        p = Plot(c, (x0 + 0.25, 4.1, x0 + 2.85, 6.2), (-1.25, 1.25), (-1.2, 1.2))
        if n == 0:
            p.points(x, wavy, width=1.0)
            for v in (-1, 1):
                p.upright(v, color=CHOSEN, width=1.3)
        elif n == 1:
            p.points(x, np.cos(2 * np.pi * 1.5 * x), width=0.8)
            m = np.linspace(-1, 1, 11)
            p.dots(m, np.cos(2 * np.pi * 1.5 * m), r=2.4, color=CHOSEN)
        elif n == 2:
            soft = 0.5 + 0.5 * np.cos(np.pi * x)
            p.points(x, wavy * soft, width=1.0)
            for s in (-1, 1):
                p.points(x, s * soft, color=CHOSEN, width=1.0, dash="dashed")
        else:
            p.dots(k / 20, 1.6 * rough - 0.9, r=1.2)
            p.points(k[3:-3] / 20, 1.6 * mean_of(rough, 3) - 0.9, color=CHOSEN, width=1.5)
        words(c, x0 + 0.25, 3.45, "buys", RAW, pos="right")
        words(c, x0 + 0.25, 2.95, buys, CHOSEN, pos="right")
        words(c, x0 + 0.25, 2.15, "costs", RAW, pos="right")
        words(c, x0 + 0.25, 1.65, costs, LOST, pos="right")
        words(c, x0 + 0.25, 0.75, (r"$L$", r"$\Delta x$", "the window", "how many points")[n], pos="right")
        if n:
            c.arrow((x0 - 0.3, 5.1), (x0, 5.1), color=CHOSEN, width=1.5)


def noise_of(n):
    return np.random.default_rng(3).normal(size=n)
