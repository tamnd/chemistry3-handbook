"""P5, Chapter 5, fig:hcl-build. Each arrow above gives the line below it."""

from _p5_05 import FULL, STATE0, STATE1, Frame, base, branches, figure, hcl, jump, ladder, line, page, say, says

H = 3.55
SHOWN = [("P", j) for j in (4, 3, 2, 1)] + [("R", j) for j in (0, 1, 2, 3)]


@figure("p5-05-build-the-band", size=(FULL, H), kind="energy-profile",
        alt="Above, two ladders of turning levels and eight arrows between them, P(4) to P(1) on the left and R(0) to R(3) on the right. Below, an axis from 2780 to 2985 waves in a centimetre with eight lines. Each line stands below its arrow. The highest are R(2) and R(3).")
def draw(c):
    page(c, FULL, H)
    names = {0: -0.09, 2: 0.0, 3: 0.0, 4: 0.0}                      # the name of J = 1 has no room
    f = Frame(c, (2780, 2985), (0, 1), (1.4, 1.25, 11.6, 3.0))
    lines = [line(hcl(), a, j) for a, j in SHOWN]
    low = ladder(c, 1.4, 11.7, 4.0, 0.075, range(5), STATE0, names="")
    up = ladder(c, 1.4, 11.7, 6.65, 0.073, range(5), STATE1, names="")
    for j, d in names.items():
        for y in (low, up):
            say(c, 11.8, y(j) + d, f"$J = {j}$", size="footnotesize")
    say(c, 1.25, low(2), "$v = 0$", pos="left", color=STATE0)
    say(c, 1.25, up(2), "$v = 1$", pos="left", color=STATE1)
    for a, j, p, s in lines:
        x = f(p, 0)[0]
        jump(c, x, low(j), up(j - 1 if a == "P" else j + 1), a)
        c.segment((x, low(j)), f(p, s) + (0, 0.42), color="light", width=0.7, dash="dotted")
        say(c, *(f(p, s) + (0, 0.21)), f"{a}({j})", pos="center", size="footnotesize")
    branches(c, lines, f, 2.4)
    base(c, f, "place, cm⁻¹", range(2800, 2981, 40))
    says(c, 0.2, 0.3, "calculated for 298 K", pos="right")
