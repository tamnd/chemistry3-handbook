"""A2, Chapter 9, fig:exh-hiding. Five ways in which a signal hides, each with the test that opens it."""

from _a2_09 import FULL, GREY, PROTON, RIGHT, STRUT, WRONG, Signal, figure, frame, np, page, spectra

WAYS = (("under another line", "another solvent"), ("outside the window", "a wider sheet"), ("too broad", "raise the scale"),
        ("too weak", "look at the others"), ("too equal", "ask for the area"))
RIPPLE = np.random.default_rng(9).normal(0, 0.05, 130)


def tooth(x, at, high, w=0.03):
    return high / (1 + ((x - at) / w) ** 2)


@figure("a2-09-five-hiding-places", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Five small boxes with a piece of a spectrum. Under another line: a small red comb lies under a tall grey line. Outside the window: a red hill stands "
            "left of the edge of the sheet. Too broad: a low red hill. Too weak: only a wavy line. Too equal: one line with the area 6. Under each box stands its test.")
def hiding(c):
    page(c, FULL, 2.6)
    w, h, y1 = 4.0, 1.75, (4.1, 0.75)
    for i, (name, test) in enumerate(WAYS):
        row, col = (0, i) if i < 3 else (1, i - 3)
        x0 = (0.2 + 4.53 * col) if row == 0 else (2.45 + 4.53 * col)
        y0 = y1[row]
        frame(c, x0, y0, x0 + w, y0 + h, name)
        c.text((x0 + w / 2, y0 - 0.32), STRUT + "Test: " + test, color=RIGHT)
        base = y0 + 0.25
        x = np.unique(np.concatenate([np.linspace(0, w - 0.4, 300), 1.8 + np.linspace(-0.2, 0.2, 80), 0.9 + np.linspace(-0.2, 0.2, 80)]))
        put = lambda u, v, ink, wd=1.0: c.path([(x0 + 0.2 + a, base + b) for a, b in zip(u, v, strict=True)], color=ink, width=wd)
        if i == 0:
            put(x, tooth(x, 1.8, 1.25, 0.05), GREY, 1.3)
            for d in (-0.12, 0, 0.12):
                c.segment((x0 + 2.0 + d, base), (x0 + 2.0 + d, base + (0.42 if d == 0 else 0.24)), color=WRONG, width=1.4)
        elif i == 1:
            u = x[x > 1.1]
            put(u, tooth(u, 2.2, 0.9) + tooth(u, 3.0, 1.1), PROTON)
            c.segment((x0 + 1.3, y0 + 0.08), (x0 + 1.3, y0 + h - 0.08), color="ink", width=1.4)
            u = np.linspace(0, 1.05, 60)
            c.path([(x0 + 0.2 + a, base + b) for a, b in zip(u, 0.55 * np.exp(-((u - 0.5) / 0.2) ** 2), strict=True)], color=WRONG, width=1.2, dash="dashed")
        elif i == 2:
            put(x, tooth(x, 2.9, 1.2), PROTON)
            u = np.linspace(0, 2.3, 80)
            put(u, 0.02 + 0.14 * np.exp(-((u - 1.15) / 0.5) ** 2), WRONG, 1.5)
        elif i == 3:
            u = np.linspace(0, w - 0.4, len(RIPPLE))
            put(u, 0.45 + 2 * RIPPLE, PROTON, 0.9)
        else:
            put(x, tooth(x, 1.8, 1.0, 0.03), PROTON, 1.2)
            c.text((x0 + 2.1, base + 0.85), STRUT + "area 6, not 3", pos="right", gap=0, color=WRONG)
