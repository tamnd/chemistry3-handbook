"""P5, Chapter 3, fig:rgd-closes-slowly. The distance from each line of hydrogen chloride to the next one."""

from _p5_03 import FULL, HCL_PLACES, SHAKE, TURN, Frame, figure, page, say, says

H = 2.4


@figure("p5-03-comb-closes-slowly", size=(FULL, H), kind="graph",
        alt="Eleven points fall slowly, from 20.87 between lines 1 and 2 to 20.05 between lines 11 and 12. A dashed level line at 20.88 shows a stiff stick.")
def draw(c):
    page(c, FULL, H)
    gaps = [b - a for a, b in zip(HCL_PLACES, HCL_PLACES[1:])]
    f = Frame(c, (0, 12), (19.8, 21.0), (1.3, 1.25, 12.0, 5.1))
    f.axes("", "", xticks=range(1, 12), yticks=(20, 20.5, 21), over=(0.3, 0.25))
    c.segment(f(0, 20.878), f(12, 20.878), color=SHAKE, width=1.4, dash="dashed")
    say(c, *(f(12, 20.878) + (0, 0.28)), "a stiff stick", pos="left", color=SHAKE, size="normalsize")
    for k, g in enumerate(gaps):
        c.circle(f(k + 1, g), 0.1, fill=TURN, color=TURN)
    say(c, *(f(11, gaps[-1]) + (0, 0.38)), f"{gaps[-1]:.2f}", pos="center")
    say(c, *(f(1, gaps[0]) + (0, -0.38)), f"{gaps[0]:.2f}", pos="center")
    say(c, 0.1, 5.75, "distance to the next line, cm⁻¹", color="mutedtext")
    say(c, 12.3, 0.55, "number of the line", pos="left", color="mutedtext")
    says(c, 1.3, 0.55, "computed from measured lines", pos="right")
