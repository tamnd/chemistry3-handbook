"""Q1, Chapter 11, fig:pic-exchange. Two unchanged atoms with and without the second product."""

from _q1_11 import FULL, GREY, H2, INK, KINETIC, PM, SECOND, ev, figure, frame, level_axis, line, page, row, text, upright, zero

H = 3.1
PLAIN, BOTH = (row("lowest", "function", n) for n in ("atoms, places fixed", "atoms"))
P, Q = ((float(r["R_pm"]), -float(r["depth_eV"])) for r in (PLAIN, BOTH))
assert (round(P[0]), round(P[1], 2), round(Q[0], 1), round(Q[1], 2), round(P[1] - Q[1], 1)) == (99, -0.53, 86.9, -3.16, 2.6)


@figure("q1-11-exchange-makes-the-depth", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance in picometres. The dashed curve, with the electrons kept at their atoms, has a shallow valley of 0.53 at 99 picometres. The full curve, with both products, has a valley of 3.16 at 87 picometres. An arrow between the two lowest places has the number 2.6 electronvolts.")
def exchange(c):
    page(c, FULL, H)
    f = frame(c, (40, 300), (-4, 3), (1.2, 1.1, 12.8, 6.9))
    upright(c, f, range(-4, 4), name="E")
    level_axis(c, f, range(50, 251, 50), unit="pm")
    zero(c, f, "two free atoms")
    line(c, f, lambda x: ev(H2.fixed(x / PM)), 40, 300, GREY, 1.7, "dashed", 220)
    line(c, f, lambda x: ev(H2.atoms(x / PM)), 40, 300, SECOND, 2.1, n=220)
    c.arrow(f(93, P[1]), f(93, Q[1]), color=KINETIC, width=1.2)
    text(c, *f(94, -1.75), "2.6 eV", KINETIC, "right", gap=4, size="small")
    c.point(f(*P), color=GREY, r=2.6)
    c.point(f(*Q), color=SECOND, r=2.6)
    c.path([f(110, 1.5), f(76, 0.0)], color=GREY, width=0.6)
    text(c, *f(110, 1.5), "electron 1 stays at A, electron 2 at B", "#4B5563", "right", gap=3, size="small")
    text(c, *f(143, -1.75), "both products", SECOND, "right", gap=2, size="small")
    text(c, *f(86.9, -3.16), "87 pm, 3.16 eV deep", INK, "below", gap=5)
