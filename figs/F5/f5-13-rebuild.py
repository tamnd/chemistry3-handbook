"""F5, Chapter 13, Section 4: the figure of a paper, one dot and its way back, six steps, one command, and what came out."""

from _f5_13 import (BAD, CHOSEN, FILL, FULL, GOOD, LOST, PAPER, RAW, arrow, card, curve_a, dots_of, dye_left, figure, line_c, mid, np, page, ph, row, runs,
                    say, sheet, tick, tint, tt)

K18, V18 = 30.2, 33.0                                       # all readings of all runs, from the table of the Go program


def dots(c, f, xs, ys, color=RAW, r=2.0):
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, r=r)


def bar(c, a, b, color="ink", cap=0.11, width=1.7):
    """A bar with two caps between two points beside each other."""
    c.segment(a, b, color=color, width=width)
    for x, y in (a, b):
        c.segment((x, y - cap), (x, y + cap), color=color, width=width)


@figure("f5-13-figure-of-the-paper", size=(FULL, 2.25), kind="graph",
        alt="Three plots with 18 dots each. A: the mean rate, from 7 to 22 micromole per litre per minute, against the dye at the start, from 11 to 67 micromole per litre, with a bent curve. B: the start divided by the rate, from 1.5 to 3.1 minutes, against the "
            "start, with a rising straight line. C: the mean rate against the logarithm of start over left divided by the time, from 0.38 to 0.93 per minute, with a falling straight line.")
def paper(c):
    page(c, FULL, 2.25)
    s, v, x = dots_of()
    k, big = curve_a()
    kc, vc = line_c()
    a = ph.Frame(c, (0, 75), (0, 25), (0.75, 1.15, 4.15, 4.75))
    b = ph.Frame(c, (0, 75), (0, 3.5), (5.35, 1.15, 8.75, 4.75))
    d = ph.Frame(c, (0, 1), (0, 25), (9.95, 1.15, 13.2, 4.75))
    a.axes("", "", xticks=(0, 20, 40, 60), yticks=(0, 5, 10, 15, 20, 25), over=0.12)
    b.axes("", "", xticks=(0, 20, 40, 60), yticks=(0, 1, 2, 3), over=0.12)
    d.axes("", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 5, 10, 15, 20, 25), over=0.12)
    a.curve(lambda t: big * t / (k + t), 0, 72, color=CHOSEN, width=1.3)
    b.curve(lambda t: (k + t) / big, 0, 72, color=CHOSEN, width=1.3)
    d.curve(lambda t: vc - kc * t, 0.3, 1, color=CHOSEN, width=1.3)
    dots(c, a, s, v)
    dots(c, b, s, s / v)
    dots(c, d, x, v)
    for f, name, top, below in ((a, "A", "mean rate", "dye at the start"), (b, "B", "start / rate, min", "dye at the start"), (d, "C", "mean rate", "ln(start/left) / time")):
        x0, x1 = f.box[0], f.box[2]
        say(c, x0 - 0.55, 5.4, r"\textbf{" + name + "}")
        say(c, x0 - 0.1, 5.4, top, 3.7)
        mid(c, (x0 + x1) / 2, 0.36, below, 3.9)


@figure("f5-13-eighteen-runs", size=(FULL, 3.1), kind="graph",
        alt="The dye that is left, in micromole per litre, against the time from 0 to 78 seconds, for 18 runs. The dots lie in five groups that begin near 11, 22, 35, 53 and 65. Each run falls along its own curve, and the curves lie on the dots.")
def eighteen(c):
    page(c, FULL, 3.1)
    q = runs()
    last = max(r.t[-1] for r in q.values())
    f = ph.Frame(c, (0, 80), (0, 70), (1.35, 1.0, 11.3, 7.2))
    f.axes("t", r"\text{dye left}", "s", "µmol/L", xticks=(0, 10, 20, 30, 40, 50, 60, 70, 80), yticks=(0, 10, 20, 30, 40, 50, 60, 70), over=0.2)
    n = 0
    for r in q.values():
        f.curve(lambda t, r=r: float(dye_left(r.s0, K18, V18 / 60, t)), 0, r.t[-1], color=CHOSEN, width=0.9)
        dots(c, f, r.t[::2], r.s[::2], r=1.1)
        n += len(r.t)
    assert n == 405 and last == 78
    for first, words in (("2", "11.1"), ("4", "22.1"), ("6", "35"), ("8", "52.2"), ("1", "64")):
        ends = [(r.t[-1], r.s[-1]) for name, r in q.items() if name[0] == first]
        assert len({r.plan for name, r in q.items() if name[0] == first}) == 1
        y = float(np.mean([e[1] for e in ends]))
        say(c, f(80, y)[0] + 0.35, f(0, y)[1], words, color=RAW)
    say(c, 11.65, 7.0, "planned", 1.7, color=RAW)
    say(c, 11.65, 6.55, "start", 1.7, color=RAW)


@figure("f5-13-follow-one-point", size=(FULL, 3.0), kind="drawing",
        alt="On the left plot A with its 18 dots, and one of them has a ring: start 22.00, rate 11.77. An arrow leads to a line of the table rates.csv: 403,179,22.00,11.77,0.703. The 179 has a box. From there an arrow leads to the file readings.csv, where line 179 is "
            "403,48.0,0.2387, between the lines 178 and 180.")
def follow(c):
    page(c, FULL, 3.0)
    s, v, _ = dots_of()
    k, big = curve_a()
    r = runs()["403"]
    f = ph.Frame(c, (0, 75), (0, 25), (0.8, 1.3, 5.2, 6.1))
    f.axes("", "", xticks=(0, 20, 40, 60), yticks=(0, 5, 10, 15, 20, 25), over=0.12)
    f.curve(lambda t: big * t / (k + t), 0, 72, color=RAW, width=0.9)
    dots(c, f, s, v)
    p = f(r.s0, r.rate)
    c.point(p, color=LOST, r=3.0)
    c.circle(p, 0.25, color=LOST, width=1.6)
    say(c, 0.3, 6.75, "mean rate", color=RAW)
    mid(c, 3.0, 0.5, "dye at the start, µmol/L", 5, color=RAW)
    # the table
    card(c, 6.5, 4.75, 13.35, 6.95, fill="white")
    say(c, 6.75, 6.55, tt("rates.csv"), color=RAW)
    row(c, 6.75, 5.95, "402,157,22.67,12.32,0.718", color=RAW, pitch=0.2)
    c.polygon([(6.65, 5.02), (11.85, 5.02), (11.85, 5.52), (6.65, 5.52)], fill=tint(LOST, 0.82), color=None, layer=FILL)
    row(c, 6.75, 5.27, "403,179,22.00,11.77,0.703", pitch=0.2)
    c.polygon([(6.75 + 4 * 0.2, 5.0), (6.75 + 7 * 0.2, 5.0), (6.75 + 7 * 0.2, 5.54), (6.75 + 4 * 0.2, 5.54)], color=LOST, width=1.3)
    arrow(c, (p[0] + 0.3, p[1] + 0.13), (6.4, 5.2), color=LOST)
    # the readings
    card(c, 6.5, 0.35, 13.35, 3.7, fill="#F3F4F6", color=RAW)
    say(c, 10.6, 3.3, tt("readings.csv"), 2.6, color=RAW)
    for j, y in ((-1, 2.65), (0, 2.05), (1, 1.45), (2, 0.85)):
        line, i = r.line + j, r.near + j
        words = f"403,{r.t[i]:.1f},{r.a[i]}"
        if j == 0:
            c.polygon([(6.65, y - 0.25), (11.85, y - 0.25), (11.85, y + 0.25), (6.65, y + 0.25)], fill=tint(LOST, 0.82), color=None, layer=FILL)
            assert (line, words) == (179, "403,48.0,0.2387")
        row(c, 6.75, y, str(line), color=LOST if j == 0 else RAW, pitch=0.2)
        row(c, 7.95, y, words, color="ink" if j == 0 else RAW, pitch=0.2)
    arrow(c, (7.85, 4.9), (7.5, 2.2), color=LOST)
    say(c, 8.3, 4.22, "the line in the file", 5, color=LOST)


@figure("f5-13-chain-of-programs", size=(FULL, 3.0), kind="drawing",
        alt="Six steps from left to right in two rows. A grey sheet with the readings and a list of checksums go into step 1, compare. Then come 2 clear, 3 read, 4 compute with a seed, 5 write. Five sheets with a broken edge come out, and step 6 "
            "compares them with a second list. A blue frame round all six has the words: one command.")
def chain(c):
    page(c, FULL, 3.0)
    c.rounded_rect(2.45, 0.35, 13.35, 7.1, 0.25, color=CHOSEN, width=1.6)
    say(c, 2.75, 6.7, "one command", color=CHOSEN)
    names = (("1", "compare", 4.95, 5.1), ("2", "clear", 8.05, 5.1), ("3", "read", 11.15, 5.1), ("4", "compute", 11.15, 2.55), ("5", "write", 8.05, 2.55), ("6", "compare", 3.9, 2.55))
    at = {}
    for n, words, x, y in names:
        w = 1.05
        card(c, x - w, y - 0.42, x + w, y + 0.42, color=CHOSEN, fill=tint(CHOSEN, 0.88), width=1.2)
        mid(c, x, y, f"{n} {words}", 2.05)
        at[n] = (x, y, w)
    arrow(c, (6.05, 5.1), (6.95, 5.1), color=CHOSEN)
    arrow(c, (9.15, 5.1), (10.05, 5.1), color=CHOSEN)
    arrow(c, (11.15, 4.6), (11.15, 3.05), color=CHOSEN)
    arrow(c, (10.05, 2.55), (9.15, 2.55), color=CHOSEN)
    # what was measured, at the left outside
    sheet(c, 0.55, 5.2, w=0.75, h=0.95, kind="raw")
    mid(c, 0.95, 6.45, "readings", 1.9, color=RAW)
    sheet(c, 0.55, 3.75, w=0.75, h=0.95, kind="written", rows=2)
    mid(c, 0.95, 3.4, "checksums", 2.0, color=CHOSEN)
    arrow(c, (1.45, 5.6), (3.8, 5.25), color=RAW)
    arrow(c, (1.45, 4.3), (3.8, 4.9), color=RAW)
    # the seed
    mid(c, 12.35, 3.85, "seed", 1.5, color=CHOSEN)
    # what is made
    for j in range(5):
        sheet(c, 5.35 + 0.09 * j, 2.42 - 0.16 * j, w=0.62, h=0.75, kind="made", rows=2 if j == 4 else 0)
    mid(c, 5.85, 1.35, "5 files", 1.8)
    arrow(c, (6.95, 2.55), (6.5, 2.55), color=CHOSEN)
    arrow(c, (5.3, 2.55), (5.0, 2.55), color=CHOSEN)
    # how it ends
    mid(c, 3.9, 1.35, "the same?", 2.2)
    sheet(c, 0.55, 1.85, w=0.75, h=0.95, kind="written", rows=2)
    mid(c, 0.95, 1.5, "checksums", 2.0, color=CHOSEN)
    arrow(c, (1.45, 2.4), (2.75, 2.5), color=RAW)
    say(c, 7.1, 0.8, "one sentence: how it went", 6, color=GOOD)
    tick(c, 6.7, 0.8)


STEPS = (("compare", "readings, list", "yes or no", "a file is another one"), ("clear", "five names", "an empty place", "a file cannot be deleted"),
         ("read", "two files", "18 runs", "a line is no number"), ("rates", "18 runs, 48.9 s", "18 dots", "a run is too short"),
         ("bags", "runs, seed, 300", "two \u00b1", "a fit finds no end"), ("constants", "runs and dots", "the table", "a fit finds no end"),
         ("write", "dots and table", "five files", "the disk is full"), ("compare", "five files, list", "yes or no", "a file is another one"))


@figure("f5-13-the-one-command", size=(FULL, 2.75), kind="drawing",
        alt="A table with eight rows, one for each step. Compare: the readings and the list go in, yes or no comes out, it stops if a file is another one. Clear, read, rates, bags, constants and write follow, each with what goes in, what comes out and why it stops. "
            "The last row is compare again, with the five files.")
def command(c):
    page(c, FULL, 2.75)
    for x, words, color in ((0.75, "step", CHOSEN), (2.75, "goes in", RAW), (6.45, "comes out", "ink"), (9.5, "it stops if", BAD)):
        say(c, x, 6.6, words, color=color)
    c.segment((0.05, 6.27), (13.4, 6.27), color="muted", width=0.9)
    for k, (name, into, out, end) in enumerate(STEPS):
        y = 5.9 - 0.74 * k
        if k % 2 == 0:
            c.polygon([(0.05, y - 0.37), (13.4, y - 0.37), (13.4, y + 0.37), (0.05, y + 0.37)], fill=PAPER, color=None, layer=FILL)
        say(c, 0.15, y, str(k + 1), color=RAW)
        say(c, 0.75, y, tt(name), 2.2, color=CHOSEN)
        say(c, 2.75, y, into, 3.0)
        arrow(c, (5.92, y), (6.33, y), color="muted", width=0.9)
        say(c, 6.45, y, out, 2.7)
        say(c, 9.5, y, end, 3.9, color=BAD)


@figure("f5-13-ours-and-theirs", size=(FULL, 3.1), kind="graph",
        alt="Three groups of bars for K_M: paper 49 plus or minus 2.7 and ours 48.7 plus or minus 3.6; paper 29 plus or minus 4 and ours 29.1 plus or minus 2.0; paper 31 plus or minus 3 and ours 30.2 plus or minus 2.3. Three groups for V: 37 and 37.7, 33 and 32.3, "
            "33.2 and 33.0. The bars of each pair cover each other.")
def ours(c):
    page(c, FULL, 3.1)
    rows = (("rate", "after 48.9 s", (49, 2.7), (48.7, 3.6), (37, 1.3), (37.7, 1.5)), ("law", "after 48.9 s", (29, 4), (29.1, 2.0), (33, 1.3), (32.3, 1.3)),
            ("law", "whole runs", (31, 3), (30.2, 2.3), (33.2, 1.4), (33.0, 1.4)))
    k, big = curve_a()
    kc, vc = line_c()
    assert f"{k:.1f} {big:.1f} {kc:.1f} {vc:.1f}" == "48.7 37.7 29.1 32.3"
    a = ph.Frame(c, (22, 56), (0, 3), (2.65, 1.15, 8.0, 6.2))
    b = ph.Frame(c, (30, 41), (0, 3), (8.75, 1.15, 12.9, 6.2))
    a.axes("", "", xticks=(25, 30, 35, 40, 45, 50, 55), yticks=(), over=0.12)
    b.axes("", "", xticks=(30, 32, 34, 36, 38, 40), yticks=(), over=0.12)
    for f in (a, b):
        c.segment(f(f.xr[0], 0) + (0, 0.02), f(f.xr[0], 3) + (0, 0.2), color="white", width=4)
    for j, (one, two, pk, ok, pv, ov) in enumerate(rows):
        y = 2.5 - j
        yy = a(0, y)[1]
        if j:
            c.segment((0.05, a(0, y + 0.5)[1]), (13.2, a(0, y + 0.5)[1]), color="light", width=0.8)
        say(c, 0.05, yy + 0.24, one)
        say(c, 0.05, yy - 0.24, two, 2.4)
        for f, p, o in ((a, pk, ok), (b, pv, ov)):
            for (m, u), color, d in ((p, RAW, 0.19), (o, CHOSEN, -0.19)):
                bar(c, f(m - u, y + d), f(m + u, y + d), color=color)
                c.point(f(m, y + d), color=color, r=2.5)
    say(c, 2.75, 6.95, "grey, above: the paper", 5, color=RAW)
    say(c, 7.45, 6.95, "blue, below: ours", 5, color=CHOSEN)
    mid(c, 5.3, 0.28, r"$K_\mathrm{M}$ (µmol/L)", 4)
    mid(c, 10.8, 0.28, "$V$ (µmol/L in a minute)", 4.6)


def bent(s, v):
    k, big = 40.0, 35.0
    for _ in range(80):
        j = np.stack([-big * s / (k + s) ** 2, s / (k + s)], axis=1)
        dk, dv = np.linalg.lstsq(j, v - big * s / (k + s), rcond=None)[0]
        k, big = k + dk, big + dv
    return float(k)


PLAN = {"2": 11.1, "4": 22.1, "6": 35.0, "8": 52.2, "1": 64.0}


@figure("f5-13-what-we-did-differently", size=(FULL, 2.9), kind="graph",
        alt="Three rows. First: five dots give a K_M of 47.7 and eighteen dots give 48.7. Second: the reading at 48 seconds gives 48.3, a line between the two gives 48.7, and the reading at 51 seconds gives 49.7. Third: the bar of the paper is 2.7 and "
            "ours is 3.6, and what stands behind the first one is not said.")
def differently(c):
    page(c, FULL, 2.9)
    q = runs()

    def k_at(at):
        out = [(r.s0, (r.s0 - float(np.interp(at, r.t, r.s))) / (at / 60)) for r in q.values()]
        return bent(*np.array(out).T)

    ks = [k_at(t) for t in (48.0, 48.9, 51.0)]
    assert [f"{k:.1f}" for k in ks] == ["48.3", "48.7", "49.7"], ks
    f = ph.Frame(c, (44, 54), (0, 3), (6.0, 1.15, 12.6, 6.6))
    f.axes(r"K_\mathrm{M}", "", "µmol/L", "", xticks=(44, 46, 48, 50, 52, 54), yticks=(), over=0.12)
    c.segment(f(44, 0) + (0, 0.02), f(44, 3) + (0, 0.2), color="white", width=4)
    rows = (("1 five dots or eighteen", ((47.7, "five", "above"), (48.7, "eighteen", "above"))),
            ("2 a reading or a line", ((48.3, "48 s", "left"), (48.7, "line", "above"), (49.7, "51 s", "right"))))
    for j, (head, points) in enumerate(rows):
        y = 2.5 - j
        yy = f(0, y)[1]
        say(c, 0.05, yy, head, 5.5)
        c.segment((0.05, f(0, y - 0.5)[1]), (13.2, f(0, y - 0.5)[1]), color="light", width=0.8)
        for m, words, pos in points:
            mine = m == 48.7
            p = f(m, y)
            c.point(p, color=CHOSEN if mine else LOST, r=3.0)
            if j == 0:
                say(c, p[0] + (0.2 if mine else -0.2), p[1], words + f" {m}", color=CHOSEN if mine else LOST) if mine else c.text(
                    (p[0] - 0.2, p[1]), r"\strut " + words + f" {m}", pos="left", gap=0, color=LOST)
            elif pos == "above":
                mid(c, p[0], p[1] + 0.45, f"{words} {m}", color=CHOSEN)
            else:
                c.text((p[0] + (0.2 if pos == "right" else -0.2), p[1]), r"\strut " + f"{words} {m}", pos=pos, gap=0, color=LOST)
    yy = f(0, 0.5)[1]
    say(c, 0.05, yy, "3 what stands behind the \u00b1", 5.6)
    for m, u, d, color in ((49, 2.7, 0.2, RAW), (48.7, 3.6, -0.2, CHOSEN)):
        bar(c, f(m - u, 0.5 + d), f(m + u, 0.5 + d), color=color)
        c.point(f(m, 0.5 + d), color=color, r=2.6)
    say(c, f(51.85, 0)[0], f(0, 0.7)[1], "not said", 1.6, color=RAW)
    say(c, f(52.45, 0)[0], f(0, 0.3)[1], "the scatter", 2, color=CHOSEN)


@figure("f5-13-check-chain", size=(FULL, 1.9), kind="drawing",
        alt="A chain of files. From readings.csv an arrow with the program baseline leads to flat.csv. From flat.csv an arrow with the program fit leads to table.txt. From flat.csv and from table.txt arrows with the program draw lead to plot.svg.")
def check(c):
    page(c, FULL, 1.9)
    for x, y, name, kind, top in ((0.8, 2.3, "readings.csv", "raw", False), (4.75, 2.3, "flat.csv", "made", False), (8.3, 3.55, "table.txt", "made", True), (12.0, 2.3, "plot.svg", "made", False)):
        sheet(c, x, y - 0.5, w=0.78, h=1.0, kind=kind)
        mid(c, x + 0.39, y + (0.8 if top else -0.85), tt(name), 2.5)
    arrow(c, (1.8, 2.3), (4.55, 2.3), color=CHOSEN)
    mid(c, 3.15, 2.68, "baseline", color=CHOSEN)
    arrow(c, (5.7, 2.55), (8.1, 3.4), color=CHOSEN)
    mid(c, 6.65, 3.4, "fit", color=CHOSEN)
    arrow(c, (9.25, 3.4), (11.8, 2.6), color=CHOSEN)
    arrow(c, (5.75, 2.1), (11.8, 2.1), color=CHOSEN)
    mid(c, 8.7, 1.72, "draw", color=CHOSEN)
    mid(c, 10.85, 3.4, "draw", color=CHOSEN)
    say(c, 0.05, 0.4, "grey: measured. Broken edge: made by a program.", 12, color=RAW)


