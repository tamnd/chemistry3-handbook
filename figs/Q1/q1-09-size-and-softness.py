"""Q1, Chapter 9, fig:nud-softness. Ten atoms as cubes with the volume of their polarizability. Data: data/Q1/soft-atoms."""

from _q1_09 import FULL, INK, SQUARE, page, read, text, tint

from chb.figlib import figure

H = 1.95
ATOMS = sorted(((float(r["polarizability_A3"]), r["atom"]) for r in read("atoms")))
EDGE = {a: 100 * v ** (1 / 3) for v, a in ATOMS}                   # pm
assert [round(EDGE[a]) for a in ("He", "H", "Xe", "K")] == [59, 87, 159, 351] and 200 < dict((a, v) for v, a in ATOMS)["K"] / ATOMS[0][0] < 210


@figure("q1-09-size-and-softness", size=(FULL, H), kind="drawing",
        alt="Ten cubes in a row, from small to large: He 0.21, Ne 0.38, H 0.67, Ar 1.66, Kr 2.50, Xe 4.0, Zn 5.8, Na 24, Li 24 and K 43 cubic angstrom. The cube of helium is tiny, that of potassium has six times its edge.")
def soft(c):
    page(c, FULL, H)
    k, x, g = 0.0043, 0.3, 0.17
    for v, a in ATOMS:
        s = k * EDGE[a]
        d = 0.3 * s
        w = max(s + d, 0.72)
        q = x + (w - s - d) / 2
        y = 1.35
        for pts, t in (([(q, y), (q + s, y), (q + s, y + s), (q, y + s)], 0.62), ([(q, y + s), (q + s, y + s), (q + s + d, y + s + d), (q + d, y + s + d)], 0.8),
                       ([(q + s, y), (q + s + d, y + d), (q + s + d, y + s + d), (q + s, y + s)], 0.42)):
            c.path(pts, closed=True, color=SQUARE, width=0.6, fill=tint(SQUARE, t))
        text(c, x + w / 2, 0.95, a, INK, size="small")
        text(c, x + w / 2, 0.42, f"{v:.2f}" if v < 3 else f"{v:.1f}" if v < 10 else f"{v:.0f}", INK)
        x += w + g
    assert x - g < 13.4
    text(c, 0.35, 4.4, "polarizability in Å$^3$", INK, "right", gap=0)
