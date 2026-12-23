"""F5, Chapter 5, Section 1: what a logarithm does to an error, and a straight line through something that is no line."""

from _f5_05 import CHOSEN, FULL, GOOD, LOST, RAW, STRUT, bar, figure, frame, np, page, pluses, rings, sticks, zero

T = np.array([0.0, 1, 2, 3])
UP, DOWN = np.log((np.exp(-T) + 0.02) / np.exp(-T)), np.log((np.exp(-T) - 0.02) / np.exp(-T))
assert [f"{a:.2f}" for a in UP] == ["0.02", "0.05", "0.14", "0.34"] and [f"{a:.2f}" for a in DOWN] == ["-0.02", "-0.06", "-0.16", "-0.51"]


@figure("f5-05-line-of-logarithms", size=(FULL, 2.3), kind="graph",
        alt="Left the signal against time from 0 to 3 minutes, with four points and four equal bars of 0.02 up and down. Right the logarithm of the signal, a straight line "
            "from 0 to minus 3. The first bar is too small to see, and the last one goes 0.34 up and 0.51 down.")
def logarithms(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 3.2), (0, 1), (0.85, 0.85, 5.3, 4.9))
    f.axes("t", r"\text{signal}", "min", "", xticks=range(4), yticks=(0, 0.5, 1))
    f.curve(lambda t: np.exp(-t), 0, 3.2, color=CHOSEN, width=1.0)
    g = frame(c, (0, 3.2), (-3.6, 0.2), (8.2, 0.85, 12.3, 4.9))
    g.axes("t", r"\ln\text{ of the signal}", "min", "", xticks=range(4), yticks=(-3, -2, -1, 0))
    g.curve(lambda t: -t, 0, 3.2, color=CHOSEN, width=1.0)
    for i, t in enumerate(T):
        y = float(np.exp(-t))
        bar(c, tuple(f(t, y - 0.02)), tuple(f(t, y + 0.02)), color=RAW, cap=0.13)
        bar(c, tuple(g(t, -t + DOWN[i])), tuple(g(t, -t + UP[i])), color=LOST if i == 3 else RAW, cap=0.13)
    c.text(f(1.1, 0.72), STRUT + "four equal errors", pos="right", gap=0, color=RAW)
    c.text(f(1.1, 0.6), STRUT + "of 0.02", pos="right", gap=0, color=RAW)
    c.label(g(3.0, -3 + UP[3]), "+0.34", pos="above", gap=3, color=LOST)
    c.label(g(2.9, -3.42), "-0.51", pos="left", gap=3, color=LOST)


def straight(end):
    x = np.linspace(0, end, 11)
    b, a = np.polyfit(x, np.exp(-x), 1)
    rest = np.exp(-x) - a - b * x
    return x, a, b, rest, 1 - (rest ** 2).sum() / ((np.exp(-x) - np.exp(-x).mean()) ** 2).sum()


FITS = [straight(e) for e in (0.5, 1, 2)]
assert [f"{a:.3f} {b:.3f} {q:.3f}" for _, a, b, _, q in FITS] == ["0.985 -0.785 0.995", "0.950 -0.625 0.981", "0.859 -0.413 0.930"]


@figure("f5-05-line-through-a-curve", size=(FULL, 3.0), kind="graph",
        alt="Three columns for runs up to 0.5, 1 and 2 minutes. Above, the falling curve with eleven points and the best straight line: its slopes are minus 0.785, minus 0.625 and "
            "minus 0.413 in place of minus 1. Below, what is left over on one scale: each time a bow, plus at both ends and minus in the middle, larger from left to right.")
def three_lines(c):
    page(c, FULL, 3.0)
    for i, (x, a, b, rest, q) in enumerate(FITS):
        x0 = 1.05 + 4.35 * i
        f = frame(c, (0, 2), (0, 1.05), (x0, 3.55, x0 + 3.3, 6.6))
        f.axes("", r"\text{signal}" if i == 0 else "", "", "", xticks=(0, 1, 2), yticks=(0, 0.5, 1), over=0.2, xticklabels=("", "", ""),
               yticklabels=None if i == 0 else ("", "", ""))
        f.curve(lambda t: np.exp(-t), 0, 2, color=RAW, width=0.8, dash="dashed")
        f.curve(lambda t, a=a, b=b: a + b * t, 0, x[-1], color=LOST)
        pluses(c, f, x, np.exp(-x))
        c.text((x0 + 3.35, 6.25), STRUT + f"slope ${b:.3f}$", pos="left", gap=0, color=LOST)
        c.text((x0 + 3.35, 5.75), STRUT + f"$r^2 = {q:.3f}$", pos="left", gap=0)
        g = frame(c, (0, 2), (-0.1, 0.16), (x0, 0.85, x0 + 3.3, 2.85))
        g.axes("t" if i == 2 else "", r"\text{left over}" if i == 0 else "", "min" if i == 2 else "", "", xticks=(0, 1, 2), yticks=(-0.1, 0, 0.1), over=(0.1, 0.12),
               yticklabels=None if i == 0 else ("", "", ""), xat=-0.1)
        zero(c, g)
        g.curve((x, rest), color=LOST, width=0.9)
        pluses(c, g, x, rest)


BOW = [0.055, 0.025, -0.002, -0.02, -0.038, -0.035, -0.03, -0.006, 0.012, 0.045]
MESS = [0.012, -0.02, 0.006, 0.022, -0.016, -0.004, 0.018, -0.022, 0.01, -0.008]
FAN = [0.002, -0.004, 0.007, -0.009, -0.014, 0.02, -0.026, 0.03, -0.05, 0.058]


@figure("f5-05-check-line-fair", size=(FULL, 1.75), kind="graph",
        alt="Three plots of what is left over, A, B and C, ten invented points each. A: plus at both ends and minus in the middle. B: plus and minus in no order, about the same "
            "size everywhere. C: small at the left and larger and larger to the right, plus and minus in turn.")
def check(c):
    page(c, FULL, 1.75)
    for i, ys in enumerate((BOW, MESS, FAN)):
        x0 = 1.0 + 4.3 * i
        g = frame(c, (0, 11), (-0.065, 0.065), (x0, 0.75, x0 + 3.45, 3.65))
        c.path([g(0, -0.065), g(11, -0.065), g(11, 0.065), g(0, 0.065)], closed=True, color="muted", width=0.7)
        zero(c, g)
        xs = np.arange(1, 11)
        sticks(c, g, xs, ys)
        rings(c, g, xs, ys, color="ink")
        c.text((x0 + 0.05, 4.05), STRUT + r"\textbf{" + "ABC"[i] + "}", pos="right", gap=0)
        c.text((x0 + 1.72, 0.38), STRUT + "time", color=RAW)
        if i == 0:
            for v, w in ((0.05, "+0.05"), (0, "0"), (-0.05, "-0.05")):
                c.tick(g(0, v), (1, 0))
                c.label(g(0, v), w, pos="left", size="footnotesize", gap=2.6, tick=True)
    c.text((13.35, 4.05), STRUT + "invented", pos="left", gap=0, color=RAW)


assert GOOD
