"""F5, Chapter 7, Section 1: eight readings, the questions that are put to them, and the numbers that answer."""

from _f5_07 import BACK, CHOSEN, FINE, FULL, INK, LOST, RAW, Plot, figure, lines, np, page, tint, words

EIGHT = np.array([1.5, 0.354, 0, -0.354, -1.5, -0.354, 0, 0.354])
N8 = np.arange(8)
WHOLE = np.linspace(0, 8, 161)
ANSWERS = np.fft.fft(EIGHT)
assert np.allclose(ANSWERS.real, [0, 4, 0, 2, 0, 2, 0, 4], atol=2e-3) and np.allclose(ANSWERS.imag, 0, atol=1e-9)


def cosine(turns, n):
    return np.cos(2 * np.pi * turns * np.asarray(n, float) / 8)


def rows(c, turns, places, width=9.6):
    """Three rows: the readings, the wave, the products, with their numbers. `places` holds the lower and the upper edge of each row."""
    three = (("readings", EIGHT, 1.7), ("wave", cosine(turns, N8), 1.2), ("products", EIGHT * cosine(turns, N8), 1.7))
    for k, ((name, values, top), (low, high)) in enumerate(zip(three, places, strict=True)):
        p = Plot(c, (2.0, low, 2.0 + width, high), (-0.5, 7.5), (-0.45 if k == 2 else -top, top))
        p.axes(left=False, bottom=False, zero=True)
        words(c, 0.1, p.at(0, 0)[1] + (0.12 if k == 2 else 0), name, pos="right")
        if k == 1:
            keep = WHOLE <= 7.5
            p.points(WHOLE[keep], cosine(turns, WHOLE[keep]), color=CHOSEN, width=0.9)
        ink = CHOSEN if k == 1 else INK
        if k == 2:
            for sign, col in ((1, INK), (-1, LOST)):
                at = [n for n in N8 if values[n] * sign > 1e-9]
                p.stems(at, values[at], color=col, width=6)
            p.dots([n for n in N8 if abs(values[n]) < 1e-9], [0] * sum(abs(values) < 1e-9), r=1.6)
        else:
            p.stems(N8, values, color=ink, width=1.0)
            p.dots(N8, values, r=2.4, color=ink)
    return float((EIGHT * cosine(turns, N8)).sum())


@figure("f5-07-multiply-and-add", size=(FULL, 2.35), kind="graph",
        alt="Three rows of eight values. The readings 1.5, 0.354, 0, minus 0.354, minus 1.5, minus 0.354, 0, 0.354. A wave with one turn, blue. The products, all at zero or above: 1.5, 0.25, 0, 0.25, 1.5, 0.25, 0, 0.25. Sum 4.")
def multiply(c):
    page(c, FULL, 2.35)
    total = rows(c, 1, ((3.75, 5.75), (1.75, 3.35), (0.2, 1.4)))
    assert abs(total - 4) < 2e-3
    words(c, 1.35, 3.1, r"$\times$", CHOSEN)
    words(c, 1.35, 1.0, r"$=$")
    lines(c, 12.05, 1.05, ["sum", r"\textbf{4}"])


@figure("f5-07-ask-each-frequency", size=(FULL, 2.35), kind="graph",
        alt="The same three rows for a wave with three turns. The products are 1.5, minus 0.25, 0, minus 0.25, 1.5, minus 0.25, 0, minus 0.25. Four of them lie below zero. Sum 2.")
def ask_each(c):
    page(c, FULL, 2.35)
    total = rows(c, 3, ((3.75, 5.75), (1.75, 3.35), (0.2, 1.4)))
    assert abs(total - 2) < 2e-3
    words(c, 1.35, 3.1, r"$\times$", CHOSEN)
    words(c, 1.35, 1.0, r"$=$")
    lines(c, 12.05, 1.05, ["sum", r"\textbf{2}"])


def machine(c, x0, x1, y0, y1, text, below=""):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=CHOSEN, width=1.2, fill=tint(CHOSEN, 0.88))
    words(c, (x0 + x1) / 2, (y0 + y1) / 2 + (0.23 if below else 0), text)
    if below:
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 - 0.27, below)


@figure("f5-07-eight-readings", size=(FULL, 2.2), kind="drawing",
        alt="Eight readings enter a box with the word transform on the left. On the right eight numbers come out, one for each question from 0 to 7 turns: 0, 4, 0, 2, 0, 2, 0, 4. The last three are pale, because they repeat the numbers for 3, 2 and 1.")
def eight(c):
    page(c, FULL, 2.2)
    p = Plot(c, (0.2, 0.9, 5.0, 4.6), (-0.5, 7.5), (-1.7, 1.7))
    p.axes(left=False, bottom=False, zero=True)
    p.stems(N8, EIGHT, width=1.0)
    p.dots(N8, EIGHT, r=2.4)
    words(c, 2.6, 5.15, "readings")
    c.arrow((5.1, 2.75), (5.65, 2.75), width=1.4)
    machine(c, 5.7, 8.1, 2.1, 3.4, "multiply", "and add")
    c.arrow((8.15, 2.75), (8.7, 2.75), width=1.4)
    q = Plot(c, (8.8, 1.25, 13.4, 4.4), (-0.5, 7.5), (0, 4.4))
    for j in N8:
        pale = j > 4
        value = round(ANSWERS[j].real)
        if value:
            q.stems([j], [value], color="#C4C9D1" if pale else CHOSEN, width=8)
        x, y = q.at(j, value)
        words(c, x, y + 0.3, str(value), color=RAW if pale else INK)
        words(c, x, 0.93, str(j), size=FINE)
    q.axes(left=False)
    words(c, 11.1, 5.15, "one number for each question")
    words(c, 11.1, 0.42, "turns in the record")


@figure("f5-07-clock-hands", size=(FULL, 2.3), kind="drawing",
        alt="Left: eight arrows end to end for the question one turn. They go to the right with small steps up and down and reach 4. Right: the arrows for two turns make a flat rectangle and lead back to the start.")
def clock(c):
    page(c, FULL, 2.3)
    for x0, y0, turns, scale, title in ((0.75, 2.6, 1, 1.5, "one turn?"), (9.3, 3.15, 2, 1.8, "two turns?")):
        steps = EIGHT * np.exp(-2j * np.pi * turns * N8 / 8)
        at = np.concatenate([[0], np.cumsum(steps)])
        assert abs(at[-1] - (4 if turns == 1 else 0)) < 2e-3
        c.segment((x0 - 0.4, y0), (x0 + scale * (4.3 if turns == 1 else 1.8), y0), color=RAW, width=0.5, layer=BACK)
        for n in N8:
            if abs(steps[n]) < 1e-9:
                continue
            a, b = (x0 + scale * at[n].real, y0 + scale * at[n].imag), (x0 + scale * at[n + 1].real, y0 + scale * at[n + 1].imag)
            c.arrow(a, b, color=CHOSEN if EIGHT[n] > 0 else LOST, width=1.6)
            mid = at[n] + steps[n] / 2
            side = steps[n] / abs(steps[n]) * 1j * 0.3
            if turns == 1 and n in (1, 3, 5, 7):
                side = (-0.33j if mid.imag < 0 else 0.33j) + (-0.1 if n in (1, 5) else 0.1)
            words(c, x0 + scale * mid.real + side.real, y0 + scale * mid.imag + side.imag, str(n), size=FINE)
        c.point((x0, y0), color=INK, r=3)
        words(c, x0 + (3.0 if turns == 1 else 1.35), 5.3, title)
        if turns == 1:
            c.point((x0 + 4 * scale, y0), color=INK, r=3)
            words(c, x0 + 4 * scale, y0 + 0.45, r"\textbf{4}")
            words(c, x0, y0 + 0.45, "start")
        else:
            words(c, x0 - 0.2, y0 + 0.45, "start and end")
    c.arrow((0.75, 0.55), (1.45, 0.55), color=CHOSEN, width=1.6)
    words(c, 1.6, 0.55, "reading above zero", pos="right")
    c.arrow((6.2, 0.55), (5.5, 0.55), color=LOST, width=1.6)
    words(c, 6.35, 0.55, "reading below zero, points backwards", pos="right")


@figure("f5-07-there-and-back", size=(FULL, 1.75), kind="drawing",
        alt="Three small graphs in a row. Eight readings, an arrow with the word Forward, eight numbers, an arrow with the word Back, and the same eight readings again.")
def there(c):
    page(c, FULL, 1.75)
    for x0, values, low, top, name in ((0.2, EIGHT, -1.7, 1.7, "eight readings"), (5.25, ANSWERS.real, -0.6, 4.4, "eight numbers"), (10.3, np.fft.ifft(ANSWERS).real, -1.7, 1.7, "eight readings")):
        p = Plot(c, (x0, 1.0, x0 + 3.0, 4.2), (-0.5, 7.5), (low, top))
        p.axes(left=False, bottom=False, zero=True)
        p.stems(N8, values, color=CHOSEN if low > -1 else INK, width=4 if low > -1 else 1.0)
        p.dots(N8, values, r=1.4 if low > -1 else 2.2, color=CHOSEN if low > -1 else INK)
        words(c, x0 + 1.5, 0.45, name)
    for x, name in ((4.2, "Forward"), (9.27, "Back")):
        c.arrow((x - 0.75, 2.6), (x + 0.75, 2.6), color=CHOSEN, width=1.6)
        words(c, x, 3.0, r"\texttt{" + name + "}")


@figure("f5-07-mirror-half", size=(4.8, 1.9), kind="graph",
        alt="The lengths of the 32 numbers of an invented record. Two bars stand at 3 turns with 16 and at 8 turns with 8. The same two stand at 24 and 29 turns, pale, as in a mirror at 16.")
def mirror(c):
    page(c, 4.8, 1.9)
    n = np.arange(32)
    size = np.abs(np.fft.fft(np.cos(2 * np.pi * 3 * n / 32) + 0.5 * np.cos(2 * np.pi * 8 * n / 32 + 1)))
    p = Plot(c, (1.0, 1.15, 12.0, 4.3), (-0.7, 31.7), (0, 20))
    left = n <= 16
    p.stems(n[left], size[left], color=CHOSEN, width=5)
    p.stems(n[~left], size[~left], color="#C4C9D1", width=5)
    p.upright(16, 0, 19, color=RAW)
    for j in (3, 8, 24, 29):
        p.text(j, size[j] + 1.7, str(j), color=INK if j < 16 else RAW)
    p.axes((0, 4, 8, 12, 16, 20, 24, 28), (0, 8, 16), "turns in the record")
    words(c, 1.0, 4.55, r"length $|Y_j|$", pos="right")
    p.text(12.2, 13.5, "what programs", CHOSEN)
    p.text(12.2, 11, "show", CHOSEN)
    p.text(20.2, 13, "the mirror", RAW)


@figure("f5-07-check-eight", size=(FULL, 1.75), kind="graph",
        alt="Eight dots, joined by a thin line: 2, 0, minus 2, 0, 2, 0, minus 2, 0.")
def check(c):
    page(c, FULL, 1.75)
    values = np.array([2.0, 0, -2, 0, 2, 0, -2, 0])
    assert np.allclose(np.fft.fft(values), [0, 0, 8, 0, 0, 0, 8, 0], atol=1e-9)
    p = Plot(c, (1.2, 1.2, 12.8, 4.1), (-0.3, 7.3), (-2.2, 2.2))
    p.axes(range(8), (-2, 0, 2), "place of the reading", zero=True, bottom=False)
    p.points(N8, values, color=RAW, width=0.7)
    p.dots(N8, values, r=3)
