"""M3, Chapter 8: loops, their numbers, and the loops of the lab."""

import math

from _m3 import CERAMIC, GREY, LINE, METAL, mark, page, panel, rect, says, words
from _m3_08 import DOWN, FERRITE, IRON, NEO, UP, axes, draw_loop, loop, moment, slabs, ways

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

ND = r"Nd\textsubscript{2}Fe\textsubscript{14}B"
JS, HC, W, END = 1.25, 900.0, 150.0, 1500.0               # the magnet Q of the data set, in T and kA/m
RED = "#B91C1C"


@figure("m3-08-walk-round-the-loop", size=(FULL, 3.4), kind="graph",
        alt="The loop of a hard magnet with four stops. At a strong field to the right all blocks point up. At zero field they still do. At minus 900 kilôampere for each metre half of them have "
            "turned and the answer is zero. At a strong field to the left all point down.")
def walk(c):
    page(c, FULL, 3.4)
    at = axes(c, (3.6, 1.45, 10.1, 7.9), (-END, END), (-1.5, 1.5), "field in kA/m", r"answer $\mu_0M$ in tesla", (-1000, 0, 1000), (-1, 0, 1), tick=lambda v: f"${v}$", ytick=lambda v: f"${v}$")
    down, up = ways(JS, HC, W, END)
    draw_loop(c, at, down, up)
    for pts, k in ((down, 78), (up, 42)):
        (a, b), (u, v) = pts[k], pts[k + 1]
        if pts is down:
            (a, b), (u, v) = (u, v), (a, b)
        c.path([at(a, b), at(u, v)], arrow="->", color=NEO, width=2.4)
    stops = ((1400, "1", (10.6, 6.45), 1.0), (0, "2", (0.35, 6.45), 1.0), (-900, "3", (0.35, 3.6), 0.5), (-1400, "4", (0.35, 1.45), 0.0))
    for h, name, (x, y), share in stops:
        j = JS * math.tanh((h + HC) / W)
        assert (name != "3") or abs(j) < 1e-9
        p = at(h, j)
        c.circle(p, 0.2, fill="#FFFFFF", color=RED, width=1.6, layer=MARK)
        words(c, *p, rf"\textbf{{{name}}}", colour=RED)
        w = 2.2
        if share == 1.0:
            slabs(c, x, y, y + 1.3, [w], every=0.55, length=0.85)
        elif share == 0.0:
            slabs(c, x, y, y + 1.3, [w], first=-1, every=0.55, length=0.85)
        else:
            slabs(c, x, y, y + 1.3, [w * 0.3, w * 0.2, w * 0.2, w * 0.3], length=0.85)
        words(c, x + w / 2, y + 1.6, rf"stop \textbf{{{name}}}", colour=RED)
    for y, w in ((4.9, "On the way back"), (4.5, "all is mirrored.")):
        words(c, 10.5, y, w, pos="right", colour="mutedtext")
    says(c, 13.35, 0.3, "model, invented numbers")


@figure("m3-08-three-numbers-of-a-loop", size=(FULL, 2.9), kind="graph",
        alt="A loop with three marks. The height where the upper way crosses the line of zero field is the remanence. The distance from the middle to the place where it crosses zero is the "
            "coercivity. The coloured area inside the loop is the heat of one round.")
def three(c):
    page(c, FULL, 2.9)
    js, hc, w = 1.25, 620.0, 260.0
    at = axes(c, (3.0, 1.15, 10.2, 6.8), (-END, END), (-1.5, 1.5))
    down, up = ways(js, hc, w, END)
    draw_loop(c, at, down, up, share=0.8)
    br = js * math.tanh(hc / w)
    c.path([at(0, 0), at(0, br)], arrow="<->", color=UP, width=2.8, layer=MARK)
    c.path([at(0, 0), at(-hc, 0)], arrow="<->", color=CERAMIC, width=2.8, layer=MARK)
    words(c, at(0, 0)[0] + 0.15, at(0, br * 0.27)[1], r"$B_\mathrm{r}$", pos="right", colour=UP)
    words(c, at(-hc / 2, 0)[0], at(0, 0)[1] - 0.3, r"$H_\mathrm{c}$", colour=CERAMIC)
    words(c, at(430, 0)[0], at(0, 0.8)[1], ["area: heat", "of a round"], colour=NEO)
    words(c, 10.35, at(0, 0)[1], "field $H$", pos="right")
    words(c, at(0, 0)[0], 7.1, r"answer $\mu_0M$")
    words(c, 0.15, at(0, br)[1], ["what it gives:", "the remanence"], pos="right", colour=UP)
    c.segment((2.55, at(0, br)[1]), (at(0, br)[0] - 0.12, at(0, br)[1]), color=UP, width=0.8, dash="dashed", layer=MARK)
    words(c, 0.15, at(0, 0)[1] - 0.9, ["how hard", "to turn it: the", "coercivity"], pos="right", colour=CERAMIC)
    c.segment((2.35, at(0, 0)[1] - 0.55), (at(-hc, 0)[0] - 0.08, at(0, 0)[1] - 0.05), color=CERAMIC, width=0.8, dash="dashed", layer=MARK)
    says(c, 13.35, 0.4, "drawn")


@figure("m3-08-check-hard-or-soft", size=(FULL, 2.7), kind="graph",
        alt="Two loops with the same height and nearly the same width on the paper. The axis of loop a goes from minus 1500 to 1500 kilôampere for each metre, the axis of loop b from minus "
            "0.2 to 0.2.")
def check(c):
    page(c, FULL, 2.7)
    for x, name, hc, w, end, ticks in ((1.2, "a", 900, 150, 1500, (-1000, 0, 1000)), (8.0, "b", 0.11, 0.04, 0.2, (-0.1, 0, 0.1))):
        at = axes(c, (x, 1.35, x + 5.2, 5.9), (-end, end), (-1.5, 1.5), "field in kA/m", "", ticks, (-1, 0, 1), tick=lambda v: f"${v}$", ytick=lambda v: f"${v}$")
        draw_loop(c, at, *ways(1.25, hc, w, end), colour="#0F766E")
        words(c, x + 0.35, 5.6, rf"\textbf{{{name}}}")
    words(c, 1.2, 6.25, r"answer $\mu_0M$ in tesla", pos="right", colour="mutedtext", gap=0)
    says(c, 13.35, 0.25, "invented")


def net(c, at, x0, x1, dx, y0, y1, dy):
    """A net of squares behind a loop."""
    for i in range(round(x0 / dx), round(x1 / dx) + 1):
        c.segment(at(i * dx, y0), at(i * dx, y1), color="#C3C9D2", width=0.7, layer=MARK)
    for j in range(round(y0 / dy), round(y1 / dy) + 1):
        c.segment(at(x0, j * dy), at(x1, j * dy), color="#C3C9D2", width=0.7, layer=MARK)


def lab_loop(c, name, f, end, top, dx, dy, ticks, yt, word):
    """One loop of the lab on its net of squares."""
    page(c, FULL, 3.2)
    at = axes(c, (1.6, 1.3, 9.6, 7.1), (-end, end), (-top, top), word, rf"loop \textbf{{{name}}}, answer $\mu_0M$ in tesla", ticks, yt, tick=lambda v: f"${v}$", ytick=lambda v: f"${v}$")
    hs, down, up = loop(name)
    draw_loop(c, at, [(h / f, j) for h, j in zip(hs, down)], [(h / f, j) for h, j in zip(hs, up)], colour="#0F766E", share=0.82, width=1.9)
    net(c, at, -end, end, dx, -top, top, dy)
    words(c, 9.9, 4.2, ["one square:", f"{dx} {word[9:]} wide,", f"{dy} T high"], pos="right", colour="mutedtext", gap=0)
    says(c, 13.35, 0.3, "invented")


@figure("m3-08-lab-loop-p", size=(FULL, 3.2), kind="graph",
        alt="Loop P on a net of squares. It goes from minus 100 to 100 ampere for each metre and comes near to 1.7 tesla. A square is 10 ampere for each metre wide and half a tesla high.")
def lab_p(c):
    lab_loop(c, "P", 1, 100, 2.0, 10, 0.5, (-100, -50, 0, 50, 100), (-2, -1, 0, 1, 2), "field in A/m")


@figure("m3-08-lab-loop-q", size=(FULL, 3.2), kind="graph",
        alt="Loop Q on a net of squares. It goes from minus 1600 to 1600 kilôampere for each metre and comes near to 1.25 tesla. A square is 200 kilôampere for each metre wide and half a tesla high.")
def lab_q(c):
    lab_loop(c, "Q", 1e3, 1600, 1.5, 200, 0.5, (-1600, -800, 0, 800, 1600), (-1, 0, 1), "field in kA/m")


@figure("m3-08-lab-loop-r", size=(FULL, 3.2), kind="graph",
        alt="Loop R on a net of squares. It goes from minus 500 to 500 kilôampere for each metre and comes near to 0.42 tesla. A square is 100 kilôampere for each metre wide and 0.2 tesla high.")
def lab_r(c):
    lab_loop(c, "R", 1e3, 500, 0.6, 100, 0.2, (-400, -200, 0, 200, 400), (-0.4, 0, 0.4), "field in kA/m")


@figure("m3-08-error-more-iron-more-magnet", size=(FULL, 2.7), kind="graph",
        alt="Left the wrong idea: a high narrow loop of iron, because it gives the most. Right a better one: a lower and wide loop of neodymium iron boron, because it also holds.")
def error(c):
    page(c, FULL, 2.7)
    for x, js, hc, w, colour, name, says_, what in ((0.4, 1.35, 60, 70, IRON, "iron", "gives most, holds nothing", ("#BE123C", "the wrong idea")), (7.0, 1.0, 900, 130, NEO, ND, "gives less, holds it", ("#0F6868", "a better one"))):
        panel(c, x, 0.7, x + 6.1, 6.65, what[1], colour=what[0])
        at = axes(c, (x + 0.7, 1.75, x + 5.4, 5.75), (-1500, 1500), (-1.5, 1.5))
        draw_loop(c, at, *ways(js, hc, w, 1500, n=400), colour=colour)
        words(c, *at(850, -0.5 if colour == IRON else -1.25), name, colour=colour)
        words(c, x + 3.05, 1.25, says_)
        if colour == NEO:
            words(c, *at(430, 0.4), "holds")
    says(c, 13.35, 0.3, "drawn, the widths are not to scale")


@figure("m3-08-problem-heat-of-an-hour", size=(FULL, 3.2), kind="graph",
        alt="A loop on a net of squares. A square is 20 ampere for each metre wide and half a tesla high. The loop crosses zero at 50 ampere for each metre to both sides and comes near to 1.5 tesla.")
def hour(c):
    page(c, FULL, 3.2)
    at = axes(c, (2.4, 1.3, 11.2, 7.1), (-200, 200), (-2, 2), "field in A/m", r"answer $\mu_0M$ in tesla", (-200, -100, 0, 100, 200), (-2, -1, 0, 1, 2), tick=lambda v: f"${v}$", ytick=lambda v: f"${v}$")
    hs, down, up = loop("problem")
    draw_loop(c, at, list(zip(hs, down)), list(zip(hs, up)), colour="#0F766E", share=0.82)
    net(c, at, -200, 200, 20, -2, 2, 0.5)
    says(c, 13.35, 0.3, "invented")
