"""P5, Chapter 10, fig:wid-by-line. The measured widths of fourteen lines at normal pressure, against the turning from which they start."""

from _p5_10 import FLY, FULL, LINES, MEET, PER_ATM, W, Graph, figure, page, say, says

H = 2.7


@figure("p5-10-measured-width-by-line", size=(FULL, H), kind="graph",
        alt="Fourteen measured widths between 0.11 and 0.17 waves per centimetre, each with a small bar, against J from 0 to 21. Dots are lines of R and triangles are lines of P. The widths fall from 0.17 at J = 0 and 1 to 0.11 at J = 19 and 21, first fast and then slowly. A ring marks the line of the opening at J = 7.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.35, 1.1, W - 0.35, 6.0), (-1, 23), (0.10, 0.18))
    g.frame([(v, f"{v:.2f}") for v in (0.10, 0.12, 0.14, 0.16, 0.18)], range(0, 21, 5))
    g.names("number $J$ of the turning before the light comes", "width at 101.325 kPa, cm⁻¹")
    for name in LINES:
        j, up = int(name[1:]), name[0] == "R"
        w = PER_ATM[name]
        e = w * float(LINES[name]["width_2sd"]) / float(LINES[name]["width_pm_per_kpa"])
        c.segment((g.x(j), g.y(w - e)), (g.x(j), g.y(w + e)), color=FLY if up else MEET, width=1.2)
        if up:
            g.dot(j, w, 0.1, FLY)
        else:
            x, y = g.x(j), g.y(w)
            c.polygon([(x - 0.11, y - 0.1), (x + 0.11, y - 0.1), (x, y + 0.13)], color=MEET, fill=MEET, width=0.8)
    g.dot(15, 0.170, 0.1, FLY)
    say(c, g.x(15) + 0.25, g.y(0.170), "R: turns faster afterwards", pos="right", color=FLY)
    x, y = g.x(15), g.y(0.163)
    c.polygon([(x - 0.11, y - 0.1), (x + 0.11, y - 0.1), (x, y + 0.13)], color=MEET, fill=MEET, width=0.8)
    say(c, x + 0.25, y, "P: turns more slowly", pos="right", color=MEET)
    c.circle((g.x(7), g.y(PER_ATM["R7"])), 0.2, n=24, color="ink", width=1.0)
    say(c, g.x(7) - 0.15, g.y(PER_ATM["R7"]) - 0.45, "the line of the opening", pos="left")
    says(c, W - 0.35, 6.35, "measured")
