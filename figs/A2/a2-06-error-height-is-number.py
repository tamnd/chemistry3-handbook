"""A2, Chapter 6, fig:cnm-error-height. The three lines of 1,4-dimethylbenzene with the heights of record 834, shared out over eight atoms, and the true
numbers of atoms at the molecule."""

from _a2 import cross, hook, page
from _a2_06 import PARA, carbon_kinds, disc, draw, mark, rows, words
from _a2_spectra import carbon

from chb.figlib import FULL, figure

H = 2.7
HEIGHT = [float(q["height"]) for q in rows("bmrb-carbons/extract/lines.csv") if q["record"] == "bmse000834"]
SEEM = [f"{8 * h / sum(HEIGHT):.1f}" for h in HEIGHT]
assert SEEM == ["1.0", "5.3", "1.8"]


@figure("a2-06-error-height-is-number", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Left, with a cross: three lines of the measured heights with the numbers 1.0, 5.3 and 1.8 above them, together eight. Right, with a hook: 1,4-dimethylbenzene with the letters of its kinds and the true "
            "numbers, 2, 4 and 2 atoms.")
def error(c):
    page(c, FULL, H)
    s = carbon(c, (0.4, 6.4, 1.25, 4.6), [(v, h / max(HEIGHT)) for v, h in zip(PARA, HEIGHT, strict=True)], left=160, ticks=(150, 100, 50, 0), mark=False)
    for v, h, w, dx in zip(PARA, HEIGHT, SEEM, (-0.35, 0, 0), strict=True):
        s.name(v, h / max(HEIGHT), w, dx=dx)
    cross(c, 0.6, 6.1, 0.18)
    words(c, 1.0, 6.1, "one, five and two atoms?", pos="right", gap=0)
    c.segment((7.0, 0.3), (7.0, 6.3), color="light", width=0.8)
    hook(c, 7.6, 6.1)
    words(c, 8.0, 6.1, "two, four and two atoms", pos="right", gap=0)
    d = draw(c, "1-4-xylene", 10.2, 4.05, 0.95, 30)
    kinds = carbon_kinds(d.mol)
    mark(c, d, kinds)
    for k, (v, atoms) in enumerate(((PARA[2], kinds[0]), (PARA[0], kinds[1]), (PARA[1], kinds[2]))):
        x = 7.7 + 2.0 * k
        disc(c, x, 1.55, k)
        words(c, x + 0.35, 1.55, f"{v:.2f}", pos="right", gap=0)
        words(c, x + 0.35, 1.05, f"{len(atoms)} atoms", pos="right", gap=0)
