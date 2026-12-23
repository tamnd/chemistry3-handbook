"""Q1, Chapter 9, fig:nud-all-others. The part of each state in the second order of the lowest level, for the tilt and for a narrow bump."""

from _q1_09 import E1, FULL, INK, PLUS, TILT, W, bar, frame, page, share, text, tilted

from chb.figlib import figure

H = 2.7
part = lambda h, j: 1000 * h * h / ((j * j - 1) * E1)              # meV
TILTED = [part(TILT * tilted(1, j), j) for j in range(2, 9)]
BUMP = [part(share(1, j, 0.45, 0.55), j) for j in range(2, 9)]
assert [round(TILTED[k], 4) for k in (0, 2)] == [1.1505, 0.0015] and [round(BUMP[k], 1) for k in (1, 3, 5)] == [12.2, 3.6, 1.4] and max(BUMP[0::2]) < 1e-9


@figure("q1-09-all-the-others", size=(FULL, H), kind="graph",
        alt="Two bar charts over the states 2 to 8, in meV downward. For the tilt only state 2 has a bar that one can see, 1.15. For the bump of 1 eV the states 3, 5 and 7 have the bars 12.2, 3.6 and 1.4, and the even states have none.")
def others(c):
    page(c, FULL, H)
    for x0, x1, vals, top, step, words, show in ((1.15, 6.0, TILTED, 1.4, 0.5, "the tilt of 0.2 eV", "{:.2f}"), (8.15, W - 0.3, BUMP, 14.0, 5, "the bump of 1 eV", "{:.1f}")):
        f = frame(c, (1.4, 8.6), (0, top), (x0, 1.35, x1, 5.6))
        f.axes("", r"-E^{(2)}", "", "meV", xticks=[], yticks=[step * k for k in range(int(top / step) + 1)], over=0.2)
        for j, v in zip(range(2, 9), vals):
            text(c, f(j, 0)[0], 1.05, str(j))
            if v > top / 300:
                bar(c, f(j, 0)[0], 1.35, f(j, v)[1], 0.42, PLUS)
                if v > top / 20:
                    text(c, *f(j, v), show.format(v), INK, "above", gap=2)
            elif v < 1e-9:
                c.circle(f(j, 0) + (0, 0.13), 0.06, n=16, color=INK, width=0.6, fill="#FFFFFF")
        text(c, (x0 + x1) / 2, 0.5, "state $j$")
        text(c, (x0 + x1) / 2 + 0.5, 4.9, words, INK)
