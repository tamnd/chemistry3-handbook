"""B2, Chapter 11, fig:mtc-why-38. Five numbers for one glucose, with their reasons."""

from _b2_11 import GREY, PHOSPHATE, TURN, Plot, page, rect, say, tint, yield_of_glucose
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-11-why-38", size=(FULL, H), kind="graph",
        alt="Five bars that lie on their sides. 38: whole ATP, three for NADH and two for FADH2. 34.5: count the hydrogen ions, with eight teeth. "
            "33.5: pay the small bills for GTP and malate. 32: take the measured ratios 2.5 and 1.5. 30: the outer trays go the short way.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (0.9, 0.9, 7.4, 6.6), (0, 40), (0, 5))
    p.axes(range(0, 41, 10), (), "", "")
    rows = ((38, "38", "whole ATP: 3 for NADH, 2 for FADH₂"), (yield_of_glucose(), "34.5", "count the H⁺, with eight teeth"),
            (yield_of_glucose(small_costs=True), "33.5", "pay for the GTP and the malate too"), (32, "32", "measured ratios: 2.5 and 1.5"),
            (30, "30", "the same, by the short way"))
    for k, (v, t, why) in enumerate(rows):
        y0, y1 = p.v(4.22 - k), p.v(4.82 - k)
        ink = GREY if k == 0 else TURN if k < 3 else PHOSPHATE
        rect(c, p.u(0), y0, p.u(v), y1, tint(ink, 0.6), ink, 1.1)
        say(c, p.u(v) - 0.12, (y0 + y1) / 2, r"\textbf{" + t + "}", "left")
        say(c, 7.55, (y0 + y1) / 2, why, "right")
    say(c, 0.8, 7.0, "ATP for one glucose", "right", "mutedtext")
