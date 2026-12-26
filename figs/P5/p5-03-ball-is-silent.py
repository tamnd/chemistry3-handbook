"""P5, Chapter 3, fig:rgd-ball-is-silent. A dipole that turns swings up and down for an eye at the side; methane has no end that is more positive."""

from _p5_03 import FULL, GREY, TURN, WRONG, atom, figure, math, page, say
from _p5_03_shapes import show

H = 2.9
N = 7


@figure("p5-03-ball-is-silent", size=(FULL, H), kind="structure",
        alt="Above, a carbon monoxide molecule in seven moments of one turn. A curve goes through its oxygen end and makes a wave. Below, a methane molecule in seven moments of a turn. Its four hydrogen atoms change places, but the line for the balance of its charges stays flat.")
def draw(c):
    page(c, FULL, H)
    x0, dx, y = 3.35, 1.56, 5.35
    wave = [(x0 + dx * (N - 1) * t / 120 + 0.42 * math.cos(math.tau * t / 120), y + 0.42 * math.sin(math.tau * t / 120)) for t in range(121)]
    c.path(wave, color=TURN, width=1.4)
    for k in range(N):
        a = math.tau * k / (N - 1)
        x = x0 + dx * k
        ux, uy = math.cos(a), math.sin(a)
        c.segment((x - 0.42 * ux, y - 0.42 * uy), (x + 0.42 * ux, y + 0.42 * uy), color=GREY, width=2.4)
        atom(c, x - 0.42 * ux, y - 0.42 * uy, "C", r=0.22)
        atom(c, x + 0.42 * ux, y + 0.42 * uy, "O", r=0.22)
    say(c, 0.1, 5.75, "carbon monoxide:", color=TURN)
    say(c, 0.1, 5.3, "an end that goes", color="mutedtext")
    say(c, 0.1, 4.9, "up and down", color="mutedtext")
    y = 2.0
    c.segment((x0 - 0.6, y), (x0 + dx * (N - 1) + 0.6, y), color=WRONG, width=1.4)
    for k in range(N):
        show(c, "CH4", x0 + dx * k, y, turn=20 + 30 * k, tilt=18, pm=1 / 160, letters=False)
    say(c, 0.1, 2.4, "methane, CH₄:", color=WRONG)
    say(c, 0.1, 1.95, "no end is", color="mutedtext")
    say(c, 0.1, 1.55, "more positive", color="mutedtext")
    c.arrow((x0 - 0.4, 0.55), (x0 + dx * (N - 1) + 0.4, 0.55), width=0.9)
    say(c, x0 + dx * (N - 1) + 0.4, 0.22, "time", pos="left", color="mutedtext")
