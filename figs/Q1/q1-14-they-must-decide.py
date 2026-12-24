"""Q1, Chapter 14, fig:mis-they-must-decide. H2 at 6 bohr: one electron is at the left nucleus, and the question is where the other one is."""

from _q1_14 import BETTER, FULL, INK, ONE, electron, frame, nucleus, page, read, text

from chb.figlib import figure

H = 3.1


@figure("q1-14-they-must-decide", size=(FULL, H), kind="graph",
        alt="Two graphs one above the other, with two nuclei 6 bohr apart and one electron at the left one. Above, one determinant: the second electron has two equal peaks, one at each nucleus. Below, all configurations: only the peak at the right nucleus, three times as high.")
def decide(c):
    page(c, FULL, H)
    r = [q for q in read("decide") if q["R_bohr"] == 6]
    z = [q["z_bohr"] for q in r]
    top = max(q["all"] for q in r)
    for i, (k, col, dash, words) in enumerate((("one", ONE, "dashed", "one determinant"), ("all", BETTER, "solid", "all configurations"))):
        y = 4.75 - 3.55 * i
        f = frame(c, (-3, 9), (0, 1.05 * top), (0.5, y, 10.4, y + 2.7))
        v = [q[k] for q in r]
        f.curve(([a for a in z if -3 <= a <= 9], [b for a, b in zip(z, v) if -3 <= a <= 9]), color=col, width=2.0, dash=dash)
        c.segment(f(-3, 0), f(9, 0), color=INK, width=0.8)
        nucleus(c, *f(0, 0), 0.17)
        nucleus(c, *f(6, 0), 0.17)
        electron(c, f(0, 0)[0] - 0.42, y + 0.2, 0.15, INK)
        text(c, 10.6, y + 1.6, words, col, "right", gap=0)
        left, right = max(b for a, b in zip(z, v) if a < 3), max(b for a, b in zip(z, v) if a > 3)
        assert abs(left - right) < 1e-3 if k == "one" else left < 0.05 * right
    text(c, f(0, 0)[0], 0.55, "the first electron is here", INK)
    text(c, f(6, 0)[0], 0.55, "and the second one?", INK)
