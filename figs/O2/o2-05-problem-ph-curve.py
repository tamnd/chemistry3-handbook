"""O2, Chapter 5, fig:acy-problem-curve. log k against the pH for an ester whose name the problem does not give (vinyl acetate, Mabey and Mill 1978)."""

from _o2_05 import np, page, words

from chb.figlib import BACK, FULL, figure

H = 3.3
ACID, WATER, BASE = 1.4e-4, 1.1e-7, 10.0


@figure("o2-05-problem-ph-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of the logarithm of the constant of hydrolysis against the pH, with a fine grid. It starts near minus 3.9 at pH 0, goes through minus 4.9 at pH 1, is flat near "
            "minus 6.9 between pH 4 and pH 5, goes through minus 4 at pH 9 and reaches plus 1 at pH 14.")
def curve(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.5, 13.0, 1.1, 7.7

    def at(ph, v):
        return x0 + (x1 - x0) * ph / 14, y0 + (y1 - y0) * (v + 8) / 9
    for v in np.arange(-8, 1.01, 0.5):
        whole = abs(v - round(v)) < 1e-9
        c.segment(at(0, v), at(14, v), color="light", width=0.7 if whole else 0.3, layer=BACK)
        if whole:
            words(c, x0 - 0.15, at(0, v)[1], f"${round(v)}$", pos="left")
    for ph in range(15):
        c.segment(at(ph, -8), at(ph, 1), color="light", width=0.7 if ph % 2 == 0 else 0.3, layer=BACK)
        words(c, at(ph, 0)[0], y0 - 0.32, str(ph))
    c.path([(x0, y0), (x1 + 0.2, y0)], width=0.6, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.3)], width=0.6, arrow="->")
    words(c, x1, 0.27, "pH", pos="left")
    words(c, x0 + 0.2, y1 + 0.35, r"$\log_{10}(k_\mathrm{h} \cdot \mathrm{s})$", pos="right")
    c.curve([at(p, np.log10(ACID * 10.0 ** -p + WATER + BASE * 10.0 ** (p - 14))) for p in np.linspace(0, 14, 281)], color="accent", width=1.7)
