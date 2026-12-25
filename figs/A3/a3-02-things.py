"""A3, Chapter 2: what trembles besides the light: the boxes, the dark, the warm wire, slow noise, the mains."""

from _a3_02 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    KB,
    Plot,
    Q,
    card,
    figure,
    five,
    math,
    model,
    np,
    page,
    rain,
    slow,
    tint,
    unit,
    white,
    words,
)


@figure("a3-02-noise-in-each-box", size=(FULL, 2.0), kind="drawing",
        alt="The five boxes in a row: source, sample, selector, detector, number. Under each box stands what trembles there: the lamp flickers and warms up; bubbles, dust and warmth; vibration; shot noise, dark current and the warm wire; the mains and too few steps. In a last line stands what helps: a second beam, a clean and warm cup, a firm table, light and cold, whole waves.")
def boxes(c):
    page(c, FULL, 2.0)
    at = five(c, 0.1, 13.36, 4.3, names={"source": ["flickers,", "warms up"], "sample": ["bubbles, dust,", "warmth"], "selector": ["shakes with", "the table"],
                                         "detector": ["shot noise,", "dark, warm wire"], "number": ["mains,", "too few steps"]})
    c.segment((0.1, 2.35), (13.36, 2.35), color=GREY, width=0.6)
    words(c, 0.1, 1.95, r"\textbf{What helps}", pos="right")
    for part, (a, b) in {"source": ("a second", "beam"), "sample": ("a clean cup,", "one warmth"), "selector": ("a firm", "table"), "detector": ("more light,", "cold"), "number": ("whole waves,", "more bits")}.items():
        words(c, at[part][0], 1.35, a)
        words(c, at[part][0], 0.93, b)


@figure("a3-02-dark-current-with-heat", size=(FULL, 2.6), kind="graph",
        alt="Two groups of 60 dots, one reading each in the dark. At 20 degrees Celsius they lie around 900 electrons, from about 830 to 970. At minus 20 degrees they lie around 27 electrons, in a flat band just above zero.")
def dark(c):
    page(c, FULL, 2.6)
    cold = 900 * math.exp(-0.56 * Q / KB * (1 / 253.15 - 1 / 293.15))
    assert abs(cold - 27) < 1.5, cold
    p = Plot(c, (1.7, 0.95, 13.0, 5.8), (0, 126), (0, 1000))
    p.axes((), range(0, 1001, 250), "", "electrons in one reading, in the dark", grid=True)
    for x0, mean, seed, ink in ((1, 900, 61, WARM), (65, 27, 82, ANALYTE)):
        y = rain(seed, mean, 60)
        assert abs(y.mean() - mean) < 0.25 * mean**0.5 and abs(y.std() / mean**0.5 - 1) < 0.12, (y.mean(), y.std())
        p.dots(range(x0, x0 + 60), y, 1.7, ink)
    p.text(31, 660, r"\textbf{20 °C}", WARM)
    p.text(31, 560, "900, and it trembles by 30")
    p.text(95, 330, r"\textbf{$-$20 °C}", ANALYTE)
    p.text(95, 230, "27, and it trembles by 5")
    model(c, 13.2, 6.3)


WARM = DISTURB


@figure("a3-02-electrons-in-a-warm-wire", size=(FULL, 2.1), kind="particles",
        alt="The same bar twice, each divided by a thin line in its middle, with 24 small dots in it at places of chance. At the first moment 14 are in the left half and 10 in the right half, and the left end is marked minus and the right end plus. At the second moment 9 are left and 15 right, and the signs are the other way round.")
def wire(c):
    page(c, FULL, 2.1)
    rng = np.random.default_rng(8)
    for j, (left, right) in enumerate(((14, 10), (9, 15))):
        x0, y0, x1, y1 = 0.9 + 6.75 * j, 1.75, 5.9 + 6.75 * j, 3.75
        m = (x0 + x1) / 2
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=INK, width=1.2, fill=tint(GREY, 0.88))
        c.segment((m, y0), (m, y1), color=GREY, width=0.8, dash="dashed")
        for a, b, n in ((x0, m, left), (m, x1, right)):
            done = []
            while len(done) < n:
                q = (float(rng.uniform(a + 0.2, b - 0.2)), float(rng.uniform(y0 + 0.2, y1 - 0.2)))
                if all(math.hypot(q[0] - r[0], q[1] - r[1]) > 0.3 for r in done):
                    done.append(q)
                    c.circle(q, 0.11, fill=ANALYTE, color="white", width=0.4)
        c.segment((x0 - 0.45, 2.75), (x0, 2.75), color=INK, width=1.4)
        c.segment((x1, 2.75), (x1 + 0.45, 2.75), color=INK, width=1.4)
        for x, sign in ((x0 - 0.3, "$-$" if left > right else "$+$"), (x1 + 0.3, "$+$" if left > right else "$-$")):
            words(c, x, 3.15, sign, size="large")
        words(c, (x0 + m) / 2, 1.35, f"{left}")
        words(c, (x1 + m) / 2, 1.35, f"{right}")
        words(c, m, 4.35, ("at one moment", "a moment later")[j])
        words(c, m, 0.7, "left end negative" if left > right else "right end negative")


def three():
    """Three records with the mean 0 and the standard deviation 1: white, slow, and a drift with a little white noise."""
    n = 200
    y = [unit(white(11, n)), unit(slow(3, n, 0.96)), unit(np.linspace(-1, 1, n) * 1.6 + 0.28 * white(13, n))]
    assert all(abs(v.std() - 1) < 1e-9 and abs(v).max() < 3.3 for v in y), [abs(v).max() for v in y]
    return y


@figure("a3-02-three-records", size=(FULL, 3.0), kind="graph",
        alt="Three records under each other, over 200 readings. The top one is a dense fur around one level. The middle one swells and sinks slowly in large waves. The bottom one climbs steadily from low at the left to high at the right, with a little fur on it. A bar of equal length beside each shows that the standard deviation is the same.")
def records(c):
    page(c, FULL, 3.0)
    for j, (y, name) in enumerate(zip(three(), ("white noise", "slow noise", "drift"), strict=True)):
        y0 = 5.2 - 2.2 * j
        p = Plot(c, (0.5, y0, 10.3, y0 + 2.0), (0, 199), (-3.3, 3.3))
        p.level(0, dash="solid", color=tint(GREY, 0.7), width=0.6)
        p.points(range(200), y, (ANALYTE, BLANK, DISTURB)[j], 1.0)
        x, a, b = 10.65, p.v(-1), p.v(1)
        c.segment((x, a), (x, b), color=INK, width=1.0)
        for v in (a, b):
            c.segment((x - 0.09, v), (x + 0.09, v), color=INK, width=1.0)
        words(c, 10.9, p.v(0) + 0.24, rf"\textbf{{{name}}}", pos="right")
        words(c, 10.9, p.v(0) - 0.24, "$s$ is the same", pos="right", size=FINE)
    c.arrow((0.5, 0.55), (10.3, 0.55), color=INK, width=0.9)
    words(c, 5.4, 0.25, "time", size=FINE)


@figure("a3-02-mains-in-the-signal", size=(FULL, 2.5), kind="graph",
        alt="A wave over 40 milliseconds around a level broken line. It goes up and down once in 20 milliseconds. The first 10 milliseconds, the upper half of the wave, are shaded orange. Below, two brackets show 10 milliseconds, with the words too short, and 20 milliseconds, with the words one full wave: the mean is zero.")
def mains(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 2.55, 13.0, 5.6), (0, 40), (-1.15, 1.15))
    p.axes((), (), "", "what the cable adds", bottom=False)
    t = np.linspace(0, 10, 50)
    c.polygon([p.at(0, 0)] + [p.at(float(a), math.sin(math.pi * a / 10)) for a in t] + [p.at(10, 0)], fill=tint(DISTURB, 0.7), color=None)
    p.level(0)
    t = np.linspace(0, 40, 300)
    p.points(t, np.sin(np.pi * t / 10), DISTURB, 2.0)
    for v, b, said, ink in ((2.1, 10, "10 ms: the upper half is left over", DISTURB), (1.25, 20, "20 ms: one full wave, and its mean is zero", ANALYTE)):
        c.arrow((p.u(b) / 2 + p.u(0) / 2, v), (p.u(b), v), color=ink, width=1.3)
        c.arrow((p.u(b) / 2 + p.u(0) / 2, v), (p.u(0), v), color=ink, width=1.3)
        words(c, p.u(b) + 0.25, v, said, ink, pos="right")
    words(c, 13.0, 0.4, "time, 40 ms in all", GREY, pos="left", size=FINE)
    model(c, 13.2, 5.95)


@figure("a3-02-noise-by-frequency", size=(FULL, 2.6), kind="spectrum",
        alt="The noise against the frequency from 0.01 to 10,000 hertz, both axes in powers of ten. At the left a slope falls from high to low until about 10 hertz. From there on lies a level floor. A thin needle stands on it at 50 hertz. The slope is called slow noise, the floor white noise, the needle the mains, and a bracket at the right says: a quiet place to measure.")
def frequency(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.0, 1.25, 13.0, 5.7), (0.01, 1e4), (0.3, 1e4), logx=True, logy=True)
    said = {0.01: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100"}
    p.axes((0.01, 0.1, 1, 10, 100, 1e3, 1e4), (), "frequency, Hz", "noise", fx=lambda v: said.get(round(v, 2)) or f"$10^{{{round(math.log10(v))}}}$")
    f = np.geomspace(0.01, 1e4, 300)
    p.points(f, 1 + 10 / f, INK, 2.0)
    c.segment(p.at(50, 1.2), p.at(50, 700), color=DISTURB, width=2.4)
    p.text(0.13, 700, "slow noise", BLANK, pos="right")
    p.text(65, 420, "the mains, 50 Hz", DISTURB, pos="right")
    p.text(1500, 0.52, "white noise", ANALYTE)
    u, w, v = p.u(200), p.u(9000), p.v(3.2)
    c.arrow(((u + w) / 2, v), (u, v), color=INK, width=1.0)
    c.arrow(((u + w) / 2, v), (w, v), color=INK, width=1.0)
    p.text(1350, 6.5, "a quiet place to measure")
    model(c, 13.2, 6.2)


@figure("a3-02-check-which-noise", size=(FULL, 2.9), kind="graph",
        alt="Four records, A to D. A is a regular wave with eight equal hills. B falls steadily from high to low. C is a dense fur around one level. D swells and sinks slowly without a rule.")
def which(c):
    page(c, FULL, 2.9)
    n, k = 160, np.arange(160)
    y = {"A": unit(np.sin(2 * np.pi * k / 20) + 0.05 * white(31, n)), "B": unit(-np.linspace(-1, 1, n) * 1.7 + 0.12 * white(32, n)), "C": unit(rain(33, 25, n)), "D": unit(slow(41, n, 0.97))}
    for j, (name, v) in enumerate(y.items()):
        x0, y0 = 0.4 + 6.6 * (j % 2), 3.85 - 3.5 * (j // 2)
        card(c, x0, y0, x0 + 6.2, y0 + 3.2, GREY, width=0.7)
        p = Plot(c, (x0 + 0.8, y0 + 0.2, x0 + 6.0, y0 + 3.0), (0, n - 1), (-3.4, 3.4))
        p.points(k, v, INK, 1.0)
        words(c, x0 + 0.42, y0 + 2.75, rf"\textbf{{{name}}}")



