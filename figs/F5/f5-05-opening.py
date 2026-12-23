"""F5, Chapter 5, the opening: one program, two starts, and the plot that shows which answer is lost."""

from _f5_05 import (BAD, CHOSEN, FINE, FULL, LOST, PAPER, RAW, STRUT, T21, Y21, card, cross, figure, frame, lines, np, page, pluses, row, tick, tint)

COLOURS = "real"                                           # the red of the dye
DYE = "#C2185B"
CODE = "#F6F4EE"
assert CODE == PAPER


@figure("f5-05-opening-two-outputs", size=(FULL, 1.75), kind="drawing",
        alt="The same 21 points go into the same program two times. With the start 0.3 it prints k 1.000. With the start 6 it prints k 67084.103. "
            "Both sheets look alike, and there is no message on either of them.")
def two_outputs(c):
    page(c, FULL, 1.75)
    card(c, 0.05, 1.45, 2.75, 3.1, fill="#FBFCFD")
    c.text((1.4, 2.55), STRUT + "21 readings")
    c.text((1.4, 2.0), STRUT + "one program")
    for y, start, out in ((3.3, "0.3", "k 1.000"), (1.25, "6", "k 67084.103")):
        c.arrow((2.85, 2.28 + 0.12 * (1 if y > 2 else -1)), (6.0, y), color=CHOSEN, width=1.3)
        c.text((4.35, y + (0.55 if y > 2 else -0.5)), STRUT + f"first guess {start}", color=CHOSEN)
        card(c, 6.15, y - 0.8, 13.38, y + 0.8, fill=PAPER, color="muted")
        row(c, 6.5, y + 0.3, f"start: {start}", color=RAW)
        row(c, 6.5, y - 0.3, "answer:")
        row(c, 8.2, y - 0.3, out)
        row(c, 11.4, y - 0.3, "per min", color=RAW)


@figure("f5-05-plot-shows-it", size=(FULL, 2.35), kind="graph",
        alt="The signal against time from 0 to 4 minutes, 21 points that fall from 1 to nearly zero. The curve for k 1.000 runs through all of them. The curve for k 67,084 "
            "falls straight down at the time zero and then lies on the floor, far below the points.")
def plot(c):
    page(c, FULL, 2.35)
    f = frame(c, (0, 4), (0, 1), (1.0, 0.85, 11.6, 5.1))
    f.axes("t", r"\text{signal}", "min", "", xticks=range(5), yticks=(0, 0.5, 1))
    f.curve(lambda t: np.exp(-t), 0, 4, color=CHOSEN)
    a, b = f(0.018, 1), f(0.018, 0.012)
    c.path([a, b, f(4, 0.012)], color=LOST, width=1.8, dash="dashed")
    pluses(c, f, T21, Y21)
    c.text(f(1.25, 0.42), STRUT + "$k$ = 1.000: through all the points", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.55, 0.13), STRUT + "$k$ = 67,084: on the floor", pos="right", gap=0, color=LOST)
    cross(c, *f(0.44, 0.13), r=0.13, color=LOST)
    c.text(f(2.35, 0.9), STRUT + "+  computed points", pos="right", gap=0, color=RAW)


@figure("f5-05-three-views-fit", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of a dye that fades. What you see: three glasses with a red liquid, dark, paler and nearly clear. What the particles do: "
            "sixteen molecules, of which ten are still red and six have changed. What the symbols say: points that fall, and a curve through them.")
def views(see, do, symbols):
    from chb.figlib import chem as ch
    ch.three_views(see, do, symbols, height=9)
    for k, (x, share) in enumerate(((1.9, 1.0), (5.0, 0.45), (8.1, 0.12))):
        see.polygon([(x - 1.05, 2.6), (x + 1.05, 2.6), (x + 1.2, 6.2), (x - 1.2, 6.2)], fill=tint(DYE, 1 - 0.75 * share), color=None)
        see.path([(x - 1.3, 7.2), (x - 1.05, 2.6), (x + 1.05, 2.6), (x + 1.3, 7.2)], color="ink", width=1.1)
        see.text((x, 1.8), STRUT + ("0", "1", "2 min")[k], size=FINE)
    see.text((5, 0.75), STRUT + "it gets paler", size=FINE)
    changed = {2, 5, 7, 8, 13, 15}
    for k in range(16):
        x, y = 1.9 + 2.05 * (k % 4) + 0.35 * ((k // 4) % 2), 2.6 + 1.6 * (k // 4)
        gone = k in changed
        do.circle((x, y), 0.55, fill="white" if gone else tint(DYE, 0.25), color=RAW if gone else DYE, width=1.1)
        if not gone:
            do.circle((x, y), 0.17, fill=DYE, color=DYE, width=0.5)
    do.text((5, 0.75), STRUT + "6 of 16 have changed", size=FINE)
    f = frame(symbols, (0, 4), (0, 1), (1.6, 2.5, 8.6, 7.4))
    symbols.arrow((1.6, 2.5), (9.2, 2.5), color="ink", width=1.0)
    symbols.arrow((1.6, 2.5), (1.6, 8.2), color="ink", width=1.0)
    f.curve(lambda t: np.exp(-t), 0, 4, color=CHOSEN)
    pluses(symbols, f, T21[::2], Y21[::2], r=0.19)
    symbols.text((5.6, 6.3), STRUT + r"$\mathrm{e}^{-kt}$", color=CHOSEN)
    symbols.text((5.1, 0.75), STRUT + "points and a curve", size=FINE)


assert BAD and tick and lines
