"""P5, Chapter 1, fig:wlt-heat-of-a-room-as-a-stick. The factor of Boltzmann against the distance of two states."""

from _p5_01 import FULL, JUMP, MARK, SHAKE, TURN, Frame, base, factor, figure, math, page, say, says

H = 3.0
KINDS = ((100, TURN, "dotted", (1.35, 0.26)), (298, "ink", "solid", (1.89, 0.4)), (1000, SHAKE, "dashed", (2.93, 0.47)))
DOTS = ((3.845, "turning of CO", (0.1, 0.8), (0.4, 0.84)), (667.4, "bend of CO₂", (3.06, 0.31), (3.06, 0.29)), (2349.0, "stretch of CO₂", (3.44, 0.15), (3.44, 0.13)))


@figure("p5-01-heat-of-a-room-as-a-stick", size=(FULL, H), kind="graph",
        alt="The number of molecules in the upper state for each one in the lower, from 1 down to 0, against the distance of the states from 1 to 10,000 waves for each centimetre. Three curves fall from 1 to 0, near 70 for 100 kelvin, near 200 for 298 kelvin and near 700 for 1000 kelvin. Dots on the middle curve: 0.98 at 3.8, 0.04 at 667 and nearly zero at 2349.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 4), (0, 1.02), (0.95, 1.2, 12.9, 6.6))
    f.axes("", "", xticks=(), yticks=(0, 0.5, 1), over=(0.3, 0.2))
    base(c, f, "", range(5), labels=("1", "10", "100", "1000", "10,000"))
    say(c, 13.4, 0.35, r"distance of the two states, $\text{cm}^{-1}$", pos="left", color="mutedtext")
    say(c, 0.1, 7.15, "molecules in the upper state for each one in the lower", color="mutedtext")
    for T, colour, dash, at in KINDS:
        f.curve(lambda u, T=T: factor(10 ** u, float(T)), 0, 4, color=colour, width=1.6, dash=dash)
        say(c, *f(*at), f"{T} K", color=colour, size="normalsize")
    for place, name, at, end in DOTS:
        u = math.log10(place)
        c.circle(f(u, factor(place)), 0.09, color=JUMP, width=0.5, fill=JUMP, layer=MARK)
        c.segment(f(u, factor(place)), f(*end), color=JUMP, width=0.6)
        say(c, *f(*at), name, color=JUMP, gap=1)
    says(c, 12.9, 6.75, "computed")
