"""F5, Chapter 5: the figures of the problems, the answers and the summary."""

from _f5_05 import (CHOSEN, END26, FULL, LOST, P26, RAW, STRUT, T4, T26, Y4, card, dots, figure, fit, frame, np, page, rings, total)


def rise(t, a, k, end):
    return end - a * np.exp(-k * t)


@figure("f5-05-problem-free-end", size=(FULL, 2.8), kind="graph",
        alt="The pressure of run 26 against time, 16 measured dots that rise from 73 at 3 minutes to 320 mmHg at 38 minutes. Three curves with a free end: from the first 4 readings the curve rises far above the later points and ends at 414, "
            "from the first 8 at 341, from all 16 at 330. A thin line marks the end in the paper, 331.3.")
def free_end(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 60), (0, 430), (1.4, 0.9, 10.6, 6.4))
    f.axes("t", "p", "min", "mmHg", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 100, 200, 300, 400), over=0.2)
    c.segment(f(0, END26), f(60, END26), color="muted", width=0.9, dash="dashed")
    seen = []
    for n, colour, dash, words in ((4, LOST, "dashed", "first 4: 414"), (8, "#7C3AED", "solid", "first 8: 341"), (16, CHOSEN, "solid", "all 16: 330")):
        p = fit(rise, T26[:n], P26[:n], (331, 0.09, 331)).p
        seen.append(f"{p[1]:.4f} {p[2]:.0f}")
        f.curve(lambda t, p=p: rise(t, *p), 0, 60, color=colour, dash=dash, width=1.5)
        y = {4: rise(60, *p), 8: rise(60, *p) + 14, 16: rise(60, *p) - 16}[n]
        c.text(f(60.8, y), STRUT + words, pos="right", gap=0, color=colour)
    assert seen == ["0.0673 414", "0.0879 341", "0.0923 330"], seen
    dots(c, f, T26, P26, color="ink")
    c.text(f(24, 120), STRUT + "dashed grey: the end in the paper, 331.3", pos="right", gap=0, color=RAW)
    c.text(f(24, 70), STRUT + "dots: 16 pressures of 1921", pos="right", gap=0)


@figure("f5-05-problem-log-weights", size=(FULL, 2.5), kind="graph",
        alt="Four invented points on two kinds of paper. Left the signal with the curve for k 0.497, which passes a little below the third point and a little above the last. Right the logarithm of the signal with two lines: the line of the plain logarithms, slope 0.512, "
            "and the dashed line for 0.497, which misses the last point by more.")
def weights(c):
    page(c, FULL, 2.5)
    k = float(fit(lambda t, q: np.exp(-q * t), T4, Y4, (0.3,)).p[0])
    ell = -np.log(Y4)
    line = float((T4 * ell).sum() / (T4 ** 2).sum())
    assert f"{k:.3f} {line:.3f}" == "0.497 0.512"
    f = frame(c, (0, 3.3), (0, 1.05), (1.15, 0.9, 5.55, 5.5))
    f.axes("t", r"\text{signal}", "min", "", xticks=range(4), yticks=(0, 0.5, 1), over=0.1)
    f.curve(lambda t: np.exp(-k * t), 0, 3.3, color=CHOSEN)
    rings(c, f, T4, Y4, color="ink", r=2.4)
    c.text(f(1.1, 0.9), STRUT + f"curve: {k:.3f}", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.15, 0.1), STRUT + "invented", pos="right", gap=0, color=RAW)
    g = frame(c, (0, 3.3), (-1.75, 0.1), (8.0, 0.9, 12.4, 5.5))
    g.axes("t", r"\ln\text{ of the signal}", "min", "", xticks=range(4), yticks=(-1.5, -1, -0.5, 0), over=0.1, xat=-1.75)
    g.curve(lambda t: -line * t, 0, 3.3, color=LOST)
    g.curve(lambda t: -k * t, 0, 3.3, color=CHOSEN, dash="dashed", width=1.2)
    rings(c, g, T4, -ell, color="ink", r=2.4)
    c.text(g(1.25, -0.2), STRUT + f"line: {line:.3f}", pos="right", gap=0, color=LOST)
    c.text(g(0.1, -1.55), STRUT + "dashed: 0.497", pos="right", gap=0, color=CHOSEN)


T3, Y3 = np.array([1.0, 2, 3]), np.array([0.5, 0.3, 0.1])


@figure("f5-05-answer-valley", size=(FULL, 2.3), kind="graph",
        alt="S against k from 0.35 to 1 for three invented points. The walk begins at 0.5, where S is 0.031, and goes to 0.645 and 0.669, where the curve has its lowest place at about 0.003.")
def valley(c):
    page(c, FULL, 2.3)

    def s(k):
        return total(lambda t: np.exp(-k * t), T3, Y3)
    way = [0.5]
    for _ in range(2):
        e = np.exp(-way[-1] * T3)
        way.append(way[-1] + float((-T3 * e * (Y3 - e)).sum() / ((T3 * e) ** 2).sum()))
    assert [f"{k:.3f}" for k in way] == ["0.500", "0.645", "0.669"] and f"{s(0.5):.3f} {s(way[1]):.4f}" == "0.031 0.0032"
    f = frame(c, (0.35, 1.02), (0, 0.052), (1.4, 0.85, 11.6, 5.0))
    f.axes("k", "S", "1/min", "", xticks=(0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1), yticks=(0, 0.01, 0.02, 0.03, 0.04, 0.05), over=0.1)
    a = next(k for k in np.linspace(0.35, 0.6, 600) if s(k) < 0.052)
    f.curve(s, a, 1.02, color="ink", width=1.6)
    c.arrow((f(way[0], 0)[0] + 0.12, f(0, s(way[0]))[1] - 0.1), (f(way[1], 0)[0] - 0.12, f(0, s(way[1]))[1] + 0.14), color=CHOSEN, width=1.3)
    for k in way:
        f.point(k, s(k), color=CHOSEN, r=2.6)
    c.text(f(0.515, 0.0325), STRUT + "start, 0.500", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.70, 0.0175), STRUT + "then 0.645 and 0.669", pos="center", color=CHOSEN)
    c.text(f(0.56, 0.0455), STRUT + "three invented points", pos="right", gap=0, color=RAW)


QUESTIONS = (("Which model, how many free numbers?", "5.1, 5.4"), ("Where did the walk start?", "5.2, 5.3"), ("What is left over: a mess or a shape?", "5.1, 5.4"),
             ("How large is the typical miss?", "5.4"), ("Which numbers are held or tied?", "5.2"), ("What does the ± contain?", "5.5"))


@figure("f5-05-summary-fitting", size=(FULL, 2.7), kind="drawing",
        alt="A card with six questions to a fit, each with the section it comes from. Which model, how many free numbers: 5.1 and 5.4. Where did the walk start: 5.2 and 5.3. What is left over, a mess or a shape: 5.1 and 5.4. "
            "How large is the typical miss: 5.4. Which numbers are held or tied: 5.2. What does the uncertainty contain: 5.5.")
def summary(c):
    page(c, FULL, 2.7)
    card(c, 0.1, 0.15, 13.36, 6.7, fill="#FBFCFD")
    for k, (words, where) in enumerate(QUESTIONS):
        y = 6.15 - 1.07 * k
        c.circle((0.75, y), 0.31, fill="white", color=CHOSEN, width=1.3)
        c.text((0.75, y), STRUT + str(k + 1), color=CHOSEN)
        c.text((1.35, y), STRUT + words.replace("±", r"$\pm$"), pos="right", gap=0)
        c.text((9.85, y), STRUT + where, pos="left", gap=0, color=RAW)
        if k < 5:
            c.segment((0.4, y - 0.535), (9.9, y - 0.535), color="light", width=0.7)
        x0, sign = 10.5, k
        f = frame(c, (0, 1), (-1, 1), (x0, y - 0.36, x0 + 2.4, y + 0.36))
        if sign == 0:
            f.curve(lambda t: 1.8 * np.exp(-3 * t) - 0.9, 0, 1, color=CHOSEN, width=1.4)
        elif sign == 1:
            f.curve(lambda t: 6 * (t - 0.55) ** 2 - 0.85, 0.05, 1, color="ink", width=1.2)
            f.point(0.15, 6 * 0.16 - 0.85, color=CHOSEN, r=2.2)
        elif sign == 2:
            c.segment(f(0, 0), f(1, 0), color="muted", width=0.8)
            f.curve(lambda t: 0.75 * np.cos(2 * np.pi * t), 0, 1, color=LOST, width=1.4)
        elif sign == 3:
            c.segment(f(0, 0), f(1, 0), color="muted", width=0.8)
            for t, v in zip(np.linspace(0.05, 0.95, 9), (0.5, -0.6, 0.2, 0.7, -0.5, 0.35, -0.7, 0.55, -0.25), strict=True):
                c.segment(f(t, 0), f(t, v), color=RAW, width=1.1)
                f.point(t, v, color="ink", r=1.4)
        elif sign == 4:
            a = np.linspace(0, 2 * np.pi, 60)
            c.path([f(0.5 + 0.42 * np.cos(q), 0.62 * np.cos(q) + 0.3 * np.sin(q)) for q in a], closed=True, color="ink", width=1.2)
        else:
            for y0, w in ((0.5, 0.09), (-0.45, 0.42)):
                c.segment(f(0.5 - w, y0), f(0.5 + w, y0), color=LOST if w < 0.2 else CHOSEN, width=1.8)
                f.point(0.5, y0, color=LOST if w < 0.2 else CHOSEN, r=2.0)
