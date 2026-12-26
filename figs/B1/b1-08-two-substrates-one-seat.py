"""B1, Chapter 8, fig:mmk-two-in-one. Two substrates for one kind of pocket: the pockets at one moment, and what is left of each."""

import numpy as np
from _b1 import page
from _b1_08 import GLUCOSE, OTHER, enzyme, grid, guest, pane, say, scatter
from chb.figlib import FULL, figure

KA, KB, CA, CB = 1.0, 0.1, 1000.0, 1.0                    # mmol/L and 1/s; invented
E0 = 1e-4                                                 # mmol/L


def run(end=900.0, dt=0.05):
    """A and B in mmol/L, both 1 at the start, by small steps."""
    a, b, rows = 1.0, 1.0, []
    for k in range(int(end / dt) + 1):
        if k % 200 == 0:
            rows.append((k * dt, a, b))
        d = 1 + a / KA + b / KB
        a, b = a - dt * E0 * CA * a / KA / d, b - dt * E0 * CB * b / KB / d
    return rows


@figure("b1-08-two-substrates-one-seat", size=(FULL, 2.7), kind="particles",
        alt="Left, a box with twelve enzymes: ten hold a dark rod B, one holds a violet rod A, one is empty, and as many A as B swim around. Right, a graph of what is left: A falls to nearly nothing while "
            "B stays above 90 percent.")
def draw(c):
    page(c, FULL, 2.7)
    d = 1 + 1 / KA + 1 / KB
    assert [round(12 / d * v, 6) for v in (1, 1 / KA, 1 / KB)] == [1, 1, 10]
    rng = np.random.default_rng(8)
    x, y, w, h, r = 0.2, 1.2, 5.7, 4.7, 0.46
    pane(c, x, y, w, h)
    spots = grid(12, x + 0.05, y + 0.05, x + w - 0.05, y + h - 0.05, 4, 6, 0.09)
    kinds = [None, "A"] + ["B"] * 10
    for i, (p, q) in zip(rng.permutation(12), spots):
        enzyme(c, p, q, r, float(rng.uniform(0, 360)), kinds[i], k=0.82 if kinds[i] is None else 0.55)
    for i, (p, q) in enumerate(scatter(14, x + 0.25, y + 0.25, x + w - 0.25, y + h - 0.25, 0.4, 3, [(p, q, r + 0.22) for p, q in spots])):
        guest(c, p, q, r, "AB"[i % 2], float(rng.uniform(0, 360)))
    for i, kind in enumerate("AB"):
        guest(c, 1.7 + 2.3 * i, 0.6, 0.55, kind, 0)
        say(c, (2.0 + 2.3 * i, 0.6), kind, gap=5)
    rows = run()
    x0, y0, w, h = 7.7, 1.2, 4.9, 4.7

    def at(t, v):
        return x0 + w * t / 900, y0 + h * v
    for v in (0, 0.5, 1):
        c.segment(at(0, v), at(900, v), color="light", width=0.7)
        say(c, at(0, v), rf"{100 * v:.0f}\%", "left")
    c.path([(x0, y0 + h + 0.2), (x0, y0), (x0 + w, y0)], width=1.0)
    c.path([at(t, a) for t, a, _ in rows], color=GLUCOSE, width=2.2)
    c.path([at(t, b) for t, _, b in rows], color=OTHER, width=2.2, dash="dashed")
    gone = next(k for k, r in enumerate(rows) if r[1] < 0.05)
    assert rows[gone][2] > 0.96 and all(abs(b - a ** 0.01) < 0.002 for _, a, b in rows)
    say(c, at(250, next(a for t, a, _ in rows if t >= 250)), "A", 45, GLUCOSE, gap=5)
    say(c, at(620, rows[62][2]), "B", "below", OTHER, gap=5)
    say(c, (x0 + w / 2, 0.6), "time", "center", "mutedtext")
    say(c, (x0, y0 + h + 0.5), "what is left", "right", "mutedtext", gap=0)
