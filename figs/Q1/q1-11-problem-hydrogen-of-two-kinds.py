"""Q1, Chapter 11, fig:pic-problem-kinds. The lowest states of turning of para and ortho hydrogen."""

from _q1_11 import FIRST, GREY, KINETIC, NARROW, SECOND, figure, frame, page, proton, text, upright

H = 2.9
STEP = 118.6                                                      # per cm, the step from J = 0 to J = 1; the others as J (J + 1)


@figure("q1-11-problem-hydrogen-of-two-kinds", size=(NARROW, H), kind="graph",
        alt="Levels of turning on a scale from 0 to 750 per centimetre. Left column, para hydrogen with opposite spins of the protons: J equal to 0 at zero and J equal to 2 near 356. Right column, ortho hydrogen with equal spins: J equal to 1 at 118.6 and J equal to 3 near 712. An arrow marks 118.6 per centimetre between the lowest states of the two columns.")
def kinds(c):
    page(c, NARROW, H)
    f = frame(c, (0, 10), (-40, 760), (1.6, 0.35, 12.4, 6.0))
    upright(c, f, (0, 200, 400, 600), name=r"\mathrm{energy}", unit=r"\mathrm{cm}^{-1}", over=0.2)
    for x0, x1, Js, name, col, spins in ((2.6, 4.9, (0, 2), "para", SECOND, (1, -1)), (6.6, 8.9, (1, 3), "ortho", FIRST, (1, 1))):
        for J in Js:
            e = STEP * J * (J + 1) / 2
            c.segment(f(x0, e), f(x1, e), color=col, width=2.4)
            text(c, *f(x1, e), f"$J = {J}$", col, "right", gap=5, size="small", halo=True)
        x, y = f((x0 + x1) / 2, 0)[0], 6.55
        text(c, x - 0.75, y, name, col, "left", gap=0, size="small")
        for t, s in zip((-1, 1), spins, strict=True):
            px = x + 0.1 + 0.34 * t
            c.arrow((px, y - 0.42 * s), (px, y + 0.42 * s), color=col, width=1.2)
            proton(c, px, y, 0.13)
    c.segment(f(5.9, 0), f(7.4, 0), color=GREY, width=0.7, dash="dashed")
    c.arrow(f(7.0, 0), f(7.0, STEP), color=KINETIC, width=1.1, both=True)
    text(c, *f(7.1, 52), r"118.6 $\mathrm{cm}^{-1}$", KINETIC, "right", gap=3)
