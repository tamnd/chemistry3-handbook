"""P4, Chapter 7, fig:hit-four-lines. The spread of the energies times the good part of the disc gives the good meetings."""

from _p4_07 import FULL, INK, ONE, READY, SHAPE, area, frame, label, math, np, page

from chb.figlib import figure

H = 2.35
Y0 = 2
def hump(y):
    return y * math.exp(-y)
def good(y):
    return max(0.0, 1 - Y0 / max(y, 1e-9))
assert round(sum(hump(y) * good(y) for y in np.arange(0.005, 40, 0.01)) * 0.01, 3) == round(math.exp(-Y0), 3) == 0.135


@figure("p4-07-from-section-to-exponential", size=(FULL, H), kind="graph",
        alt="Three graphs with the energy in units of kT. The first is the spread of the energies over the meetings, a hump. The second is the good part of "
            "the disc, zero up to 2 and then rising. The third is their product, a small hump that begins at 2, with an area of 0.14.")
def from_section_to_exponential(c):
    page(c, FULL, H)
    for i, (fn, col, top, head, foot) in enumerate(((hump, ONE, 0.45, "energies of the meetings", r"$y\,\mathrm{e}^{-y}$"),
                                                    (good, SHAPE, 1.125, "good part of the disc", r"$1-y_0/y$"),
                                                    (lambda y: hump(y) * good(y), READY, 0.45, "good meetings", r"area $=\mathrm{e}^{-y_0}=0.14$"))):
        x0 = 0.75 + 4.5 * i
        f = frame(c, (0, 8), (0, top), (x0, 1.25, x0 + 3.3, 4.5))
        ys = np.linspace(0, 8, 161)
        area(c, f, [(0, 0), *[(y, fn(y)) for y in ys], (8, 0)], col, 0.75)
        if i == 2:
            f.curve(hump, 0, 8, color=ONE, width=0.8, dash="dashed")
        f.curve((ys, [fn(y) for y in ys]), color=col, width=1.7)
        c.arrow(f(0, 0), (x0 + 3.6, 1.25), width=0.8)
        c.arrow(f(0, 0), (x0, 4.85), width=0.8)
        c.segment(f(Y0, 0), (f(Y0, 0)[0], 4.35), color="muted", width=0.7, dash="dashed")
        for v in (0, 2, 4, 6, 8):
            c.tick(f(v, 0), (0, -1))
            label(c, *f(v, 0), str(v), "ink", "below", 5)
        label(c, x0 + 1.65, 5.35, head, col, "center")
        label(c, x0 + 3.4, 3.7, foot, col, "left", size="")
        label(c, x0 + 1.65, 0.3, r"$y=\varepsilon/k_\mathrm{B}T$", "muted", "center")
    label(c, 4.55, 3.0, r"$\times$", INK, "center", size="Large")
    label(c, 9.05, 3.0, "=", INK, "center", size="Large")
