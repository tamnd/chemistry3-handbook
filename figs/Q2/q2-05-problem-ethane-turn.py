"""Q2, Chapter 5, for exr:sad-ethane-turn. The energy of ethane while one end turns, and nothing else moves."""
from _q2_05 import FULL, HYBRID, KJ, STRUT, ammonia, computed, figure, frame, math, page


@figure("q2-05-problem-ethane-turn", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph of the energy of ethane against the angle by which one end is turned, from 0 to 60 degrees. Five open circles climb from zero to a flat top at 60 degrees.")
def chart(c):
    page(c, FULL, 2.5)
    t = [(int(r["turned_deg"]), float(r["energy_Eh"])) for r in ammonia("ethane-turn")]
    v = [(a, (e - t[0][1]) * KJ) for a, e in t]
    assert v[0][0] == 0 and v[-1][0] == 60 and all(a[1] < b[1] for a, b in zip(v, v[1:], strict=False))
    x0, y0, x1, y1 = 1.1, 1.15, 13.0, 5.6
    top = 2 * math.ceil(v[-1][1] / 2 + 0.3)
    f = frame(c, (-1.5, 62), (0, top), (x0, y0, x1, y1))
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for a in range(0, 61, 15):
        c.segment(f(a, 0), f(a, top), color="light", width=0.5)
        c.text(f(a, 0) - (0, 0.28), f"{a}°", size="footnotesize")
    for b in range(0, top + 1, 2):
        c.segment(f(-1.5, b), f(62, b), color="light", width=0.5)
        c.text(f(-1.5, b) - (0.12, 0), str(b), pos="left", gap=0, size="footnotesize")
    for p in v:
        computed(c, f(*p), HYBRID, r=2.8)
    c.text(((x0 + x1) / 2, 0.35), STRUT + "angle by which one end is turned")
    c.text((x0 - 0.15, y1 + 0.35), STRUT + "energy, kJ/mol", pos="right", gap=0)
