"""F5, Chapter 5, Section 5: what moves inside a run and between runs, slips in a bag, and two uncertainties."""

from _f5_05 import (CHOSEN, FILL, FINE, FULL, GOOD, LOST, PAPER, RAW, STRUT, bags, bar, card, cross, dots, dye_left, enzyme, figure, fit, frame, lines, np, page, row,
                    tick, tint, tt, whole)


def one_v(name):
    """V of one run with K_M held at 30.2."""
    t, y = enzyme()[name]
    return float(fit(lambda x, v: dye_left(y[0], 30.2, v, x), t, y, (0.5,)).p[0])


@figure("f5-05-within-a-run-between-runs", size=(FULL, 2.7), kind="graph",
        alt="The value of V for each of 18 runs, in five groups with 11, 22, 33, 55 and 66 micromole of dye per litre. The points lie between 0.497 and 0.585. A narrow band from 0.547 to 0.555, the uncertainty of the program, "
            "holds only a few of them.")
def between(c):
    page(c, FULL, 2.7)
    vs = {n: one_v(n) for n in enzyme()}
    v = np.array(list(vs.values()))
    assert f"{v.min():.3f} {v.max():.3f} {v.mean():.3f} {v.std(ddof=1):.3f}" == "0.497 0.585 0.550 0.025"
    f = frame(c, (0, 22.6), (0.48, 0.60), (1.5, 1.35, 12.9, 6.0))
    c.polygon([f(0, 0.547), f(22.6, 0.547), f(22.6, 0.555), f(0, 0.555)], fill=tint(LOST, 0.65), color=None, layer=FILL)
    f.axes("", "V", "", r"µmol/(L\,s)", xticks=(), yticks=(0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6), over=0.1, xat=0.48,
           yticklabels=("0.48", "0.50", "0.52", "0.54", "0.56", "0.58", "0.60"))
    x, start = 1.0, None
    for first, dye in (("2", 11), ("4", 22), ("6", 33), ("8", 55), ("1", 66)):
        names = [n for n in vs if n[0] == first]
        xs = [x + k for k in range(len(names))]
        dots(c, f, xs, [vs[n] for n in names], color=CHOSEN, r=2.4)
        mid = (xs[0] + xs[-1]) / 2
        c.segment((f(xs[0] - 0.35, 0.48)[0], 1.15), (f(xs[-1] + 0.35, 0.48)[0], 1.15), color="muted", width=1.0)
        c.text((f(mid, 0.48)[0], 0.8), STRUT + str(dye), size=FINE)
        x += len(names) + 1
        start = start or names
    c.text((7.2, 0.33), STRUT + "dye at the start, µmol/L", size=FINE, color=RAW)
    c.text(f(5.9, 0.593), STRUT + "one dot is one run", pos="right", gap=0, color=CHOSEN)
    c.text(f(7.6, 0.489), STRUT + "band: ± 0.004, the program", pos="right", gap=0, color=LOST)
    c.arrow(f(9.3, 0.494), f(9.3, 0.546), color=LOST, width=0.9)
    assert len(start) == 5


@figure("f5-05-draw-again", size=(FULL, 2.5), kind="drawing",
        alt="A bag with paper slips that have the numbers of runs on them. An arrow leads from the bag to a slip with 404 on it, and from there to a list where the number is written down. A second arrow leads from the slip back into the bag. "
            "After 18 draws an arrow leads from the list to a sheet with new constants, K 33.8 and V 0.601.")
def draw(c):
    page(c, FULL, 2.5)
    sack = [(0.55, 0.75), (3.35, 0.75), (3.75, 2.3), (2.95, 4.0), (3.2, 4.45), (0.7, 4.45), (0.95, 4.0), (0.15, 2.3)]
    c.polygon(sack, fill="#EFE7D6", color="ink", width=1.3)
    c.segment((0.95, 4.0), (2.95, 4.0), color="ink", width=1.3)
    for x, y, words in ((0.95, 1.2, "201"), (2.0, 1.05, "801"), (0.75, 2.05, "602"), (1.85, 1.95, "1003"), (1.35, 2.9, "404")):
        c.polygon([(x, y), (x + 1.02, y), (x + 1.02, y + 0.55), (x, y + 0.55)], fill="white", color=RAW, width=0.8)
        c.text((x + 0.51, y + 0.28), tt(words), size=FINE)
    c.text((1.95, 5.0), STRUT + "18 slips", color=RAW)
    c.polygon([(5.15, 3.5), (6.45, 3.5), (6.45, 4.2), (5.15, 4.2)], fill="white", color=CHOSEN, width=1.4)
    c.text((5.8, 3.85), tt("404"))
    c.arrow((3.35, 4.3), (5.0, 3.95), color=CHOSEN, width=1.4)
    c.text((4.35, 4.65), STRUT + "draw", color=CHOSEN)
    c.path([(5.8, 3.35), (5.8, 1.9)], color=GOOD, width=1.4)
    c.arrow((5.8, 1.9), (3.8, 1.9), color=GOOD, width=1.4)
    c.text((5.0, 1.5), STRUT + "put it back", color=GOOD)
    c.arrow((6.6, 3.85), (7.75, 3.85), color="ink", width=1.3)
    c.text((7.15, 4.3), STRUT + "note")
    card(c, 7.9, 1.0, 9.7, 5.5, fill="white")
    for k, words in enumerate(("403", "202", "201", "601", "202", "404", "...")):
        c.text((8.8, 5.1 - 0.56 * k), tt(words))
    c.text((8.8, 0.55), STRUT + "18 draws", color=RAW)
    c.arrow((9.85, 3.3), (10.7, 3.3), color="ink", width=1.3)
    c.text((10.25, 3.75), STRUT + "fit")
    card(c, 10.85, 2.35, 13.38, 4.3, fill=PAPER)
    row(c, 11.15, 3.75, "K 33.8")
    row(c, 11.15, 3.0, "V 0.601")
    c.text((12.1, 1.75), STRUT + "bag 1 of 300", color=RAW)
    k, v = bags()[0]
    assert f"{k:.1f} {v:.3f}" == "33.8 0.601"


@figure("f5-05-bag-of-runs", size=(FULL, 2.9), kind="graph",
        alt="A cloud of 300 small dots, K_M from 23 to 36 micromole per litre across and V from 0.48 to 0.62 upwards. The cloud is long and thin and goes from lower left to upper right. In its middle stands a small orange cross with arms of 0.45 and 0.004, "
            "which covers only a little of the cloud.")
def cloud(c):
    page(c, FULL, 2.9)
    b, w = bags(), whole()
    assert f"{b.std(axis=0, ddof=1)[0]:.1f} {b.std(axis=0, ddof=1)[1]:.3f} {w.u[0]:.2f} {w.u[1]:.3f}" == "2.3 0.024 0.45 0.004"
    f = frame(c, (22, 38), (0.47, 0.63), (1.3, 0.9, 11.0, 6.5))
    f.axes(r"K_\mathrm{M}", "V", "µmol/L", r"µmol/(L\,s)", xticks=(24, 28, 32, 36), yticks=(0.5, 0.55, 0.6), over=0.2, xat=0.47, yticklabels=("0.50", "0.55", "0.60"))
    for k, v in b:
        f.point(k, v, color=CHOSEN, r=1.1)
    k, v = w.p  # layer 4 is above the dots
    bar(c, f(k - w.u[0], v), f(k + w.u[0], v), color=LOST, cap=0.1, width=2.2, layer=4)
    bar(c, f(k, v - w.u[1]), f(k, v + w.u[1]), color=LOST, cap=0.1, width=2.2, layer=4)
    c.text(f(23.0, 0.606), STRUT + "one dot is one bag", pos="right", gap=0, color=CHOSEN)
    lines(c, *f(32.0, 0.507), ("what the program", "had promised"), color=LOST)
    c.arrow(f(32.4, 0.516), f(30.6, 0.545), color=LOST, width=0.9)


@figure("f5-05-two-uncertainties", size=(FULL, 1.75), kind="graph",
        alt="Three bars on a line for K_M from 26 to 36 micromole per litre. The program: 30.2 plus or minus 0.45, a short bar. Whole runs drawn again: 30.2 plus or minus 2.3, five times as long. The authors: 31 plus or minus 3.")
def bars(c):
    page(c, FULL, 1.75)
    f = frame(c, (26, 36), (0, 3), (4.6, 0.95, 11.9, 3.95))
    f.axes(r"K_\mathrm{M}", "", "µmol/L", "", xticks=(26, 28, 30, 32, 34, 36), yticks=(), over=0.1)
    c.segment(f(26, 0), f(26, 3.6), color="white", width=5)
    for y, words, k, u, colour in ((2.5, "the program", 30.2, 0.45, LOST), (1.5, "300 bags of runs", 30.2, 2.3, CHOSEN), (0.5, "the authors", 31, 3, "ink")):
        c.text((0.1, f(26, y)[1]), STRUT + words, pos="right", gap=0, color=colour)
        bar(c, f(k - u, y), f(k + u, y), color=colour, cap=0.13, width=1.8)
        f.point(k, y, color=colour, r=2.6)


@figure("f5-05-error-more-digits", size=(FULL, 1.6), kind="drawing",
        alt="Above, the number 30.219876543 as a program prints it. The first two digits are blue, and the nine others are grey and crossed out: noise of the arithmetic. Below, what the report says: 30 plus or minus 2 micromole per litre.")
def digits(c):
    page(c, FULL, 1.6)
    card(c, 0.1, 2.25, 13.36, 3.75, fill=PAPER)
    c.text((0.45, 3.0), STRUT + "on the screen", pos="right", gap=0, color=RAW)
    text, x0, w = "30.219876543", 4.6, 0.36
    for k, ch in enumerate(text):
        c.text((x0 + (k + 0.5) * w, 3.0), tt(ch), color=CHOSEN if k < 2 else RAW, size="Large")
    c.segment((x0 + 2.1 * w, 3.0), (x0 + 12.1 * w, 3.0), color=LOST, width=1.6)
    cross(c, 9.5, 3.0, r=0.15, color=LOST)
    c.text((9.85, 3.0), STRUT + "noise of the sums", pos="right", gap=0, color=LOST)
    card(c, 0.1, 0.25, 13.36, 1.75, fill="white")
    c.text((0.45, 1.0), STRUT + "in the report", pos="right", gap=0, color=RAW)
    c.text((x0, 1.0), STRUT + r"30 $\pm$ 2 µmol/L", pos="right", gap=0, size="Large", color=CHOSEN)
    tick(c, 9.5, 1.0, r=0.17, color=GOOD)
    c.text((9.85, 1.0), STRUT + "what 18 runs carry", pos="right", gap=0, color=GOOD)


@figure("f5-05-check-uncertainty", size=(FULL, 1.3), kind="drawing",
        alt="A strip torn from an invented report. It says: K_M of the enzyme is 42.70 plus or minus 0.31 micromole per litre, from a fit to all readings, r squared 0.9991.")
def report(c):
    page(c, FULL, 1.3)
    c.polygon([(0.2, 0.55), (1.6, 0.42), (3.4, 0.6), (5.6, 0.44), (7.9, 0.58), (10.1, 0.42), (12.0, 0.6), (13.2, 0.48), (13.2, 3.1), (0.2, 3.1)], fill=PAPER, color="ink",
              width=0.9)
    c.text((0.6, 2.45), STRUT + r"Result: $K_\mathrm{M}$ = 42.70 $\pm$ 0.31 µmol/L", pos="right", gap=0)
    c.text((0.6, 1.7), STRUT + "(fit of the whole law to all the readings, $r^2$ = 0.9991).", pos="right", gap=0)
    c.text((0.6, 1.0), STRUT + "The fit is excellent.", pos="right", gap=0)
    c.text((13.0, 2.75), STRUT + "invented", pos="left", gap=0, color=RAW, size=FINE)
