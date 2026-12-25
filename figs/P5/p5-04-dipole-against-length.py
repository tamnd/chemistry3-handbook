"""P5, Chapter 4, fig:shk-dipole-length. The dipoles of hydrogen chloride and of carbon monoxide near their rest length:
points from the turning lines of four shaking states, straight lines with the slopes from the areas of the bands."""

from _p5_04 import (
    FULL,
    GREY,
    MARK,
    SHAKE,
    TURN,
    Frame,
    across,
    atom,
    figure,
    page,
    say,
    says,
    upright,
)

H = 2.75
HCL = ((128.96, 1.109), (131.97, 1.139), (134.97, 1.168), (137.97, 1.196))
CO = ((113.23, 0.110), (114.03, 0.085), (114.83, 0.059), (115.63, 0.033))


@figure("p5-04-dipole-against-length", size=(FULL, H), kind="graph",
        alt="Two graphs of a dipole against the length of the bond. For hydrogen chloride four points rise from 1.11 to 1.20 debye along a rising line. For carbon monoxide four points fall from 0.11 to 0.03 debye along a falling line that reaches zero near 116.7 picometres.")
def draw(c):
    page(c, FULL, H)
    for x0, name, pts, slope, xr, yr, xt, yt, colour, form in (
            (1.35, "hydrogen chloride", HCL, 0.0723 / 7.7, (126, 140), (1.05, 1.22), (130, 135, 140), (1.05, 1.1, 1.15, 1.2), TURN, "{:.2f}"),
            (8.35, "carbon monoxide", CO, -0.1076 / 3.39, (112, 118), (-0.04, 0.13), (112, 114, 116, 118), (0, 0.05, 0.1), SHAKE, "{:.2f}")):
        f = Frame(c, xr, yr, (x0, 1.35, x0 + 4.9, 4.9))
        across(c, f, xt, "length, pm")
        upright(c, f, yt, "dipole, D", form=form)
        if yr[0] < 0:
            c.segment(f(xr[0], 0), f(xr[1], 0), color=GREY, width=0.8, dash="dashed")
        a, b = pts[0]
        ends = (xr[0] + 0.3 if slope > 0 else 112.7, xr[1] - 0.2)
        c.segment(*(f(r, b + slope * (r - a)) for r in ends), color=colour, width=1.4, dash="solid" if colour == TURN else "dashed")
        for p in pts:
            c.circle(f(*p), 0.09, color=colour, width=0.5, fill=colour, layer=MARK)
        for v in (0, 3):
            up = v == 0 and slope > 0 or v == 3 and slope < 0
            q = f(*pts[v]) + ((0.12, 0.34) if not up else (0.1, 0.42))
            say(c, *(q if slope < 0 else f(*pts[v]) + (0.1, -0.35)), f"$v = {v}$")
        say(c, x0 + 2.6, 6.55, name, pos="center", size="normalsize")
    for x, a, b in ((2.9, "Cl", "H"), (9.9, "C", "O")):
        c.segment((x, 5.85), (x + 1.3, 5.85), color=GREY, width=2.0)
        atom(c, x, 5.85, a, 0.27)
        atom(c, x + 1.3, 5.85, b, 0.27 if b == "O" else 0.21)
        say(c, x - 0.35, 5.85, "$-$", pos="left")
        say(c, x + 1.65, 5.85, "$+$")
        c.arrow((x + 0.15, 5.42), (x + 1.15, 5.42), width=1.4)
    says(c, 13.3, 0.2, "calculated from the lists of ExoMol")
