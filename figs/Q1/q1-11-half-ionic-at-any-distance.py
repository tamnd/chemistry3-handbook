"""Q1, Chapter 11, fig:pic-half-ionic. How often both electrons are in one half of space, against the distance."""

from _q1_11 import FIRST, GREY, H2, INK, NARROW, figure, frame, level_axis, page, text, upright

H = 2.9
POINTS = [(float(r["R_bohr"]), 100 * float(r["same_half"])) for r in H2.table("all-mixings")]
assert round(dict(POINTS)[1.4]) == 42 and dict(POINTS)[6.0] < 1.5
assert all(abs(float(r["orbitals"]) - 0.5) < 1e-9 for r in H2.table("halves"))


@figure("q1-11-half-ionic-at-any-distance", size=(NARROW, H), kind="graph",
        alt="The chance that both electrons are in the same half, in percent, against the distance from 0 to 6.5 bohr. The line of one orbital is flat at 50. The grey points of the best functions begin at 45 at 1 bohr, are at 42 at the bond length and fall to 1 at 6 bohr.")
def half(c):
    page(c, NARROW, H)
    f = frame(c, (0, 6.5), (0, 60), (1.3, 1.1, 12.1, 6.4))
    upright(c, f, (0, 10, 20, 30, 40, 50, 60), name=r"\text{both in the same half}", unit=r"\%")
    level_axis(c, f, range(6))
    c.segment(f(0, 50), f(6.5, 50), color=FIRST, width=2.0, dash="dashed")
    text(c, *f(4.6, 50), "one orbital for both", FIRST, "above", gap=4, size="small")
    c.segment(f(1.4, 0), f(1.4, 57), color=GREY, width=0.7, dash="dashed")
    text(c, *f(1.4, 4), "bond length", INK, "right", gap=3)
    c.path([f(*p) for p in POINTS], color=GREY, width=0.6)
    for p in POINTS:
        c.point(f(*p), color=GREY, r=2.8)
    text(c, *f(3.3, 24.5), "the best functions that we computed", "#4B5563", "right", gap=2, size="small")
