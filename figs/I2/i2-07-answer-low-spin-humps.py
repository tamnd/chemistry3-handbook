"""I2, Chapter 7, fig:hmp-answer-low-spin. One hump instead of two: the stabilization with low spin."""

from _i2_07 import HUE, frame, gains, page, say
from chb.figlib import FULL, figure


@figure("i2-07-answer-low-spin-humps", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The stabilization in gaps against the number of d electrons. High spin has two humps: 0, 0.4, 0.8, 1.2, 0.6, 0, 0.4, 0.8, 1.2, 0.6, 0. Low spin has one tall hump: 0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 1.8, 1.2, 0.6, 0, with its top at 6.")
def answer_low_spin(c):
    page(c, FULL, 2.5)
    g = frame(c, (-0.4, 10.4), (0, 2.7), (1.3, 1.0, 13.2, 5.9))
    for y in (0.5, 1, 1.5, 2, 2.5):
        c.segment(g(-0.4, y), g(10.4, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(0, 0.5, 1, 1.5, 2, 2.5), over=0.0, grid=False)
    for spin, hue, dash in (("low", HUE["Co"], None), ("high", HUE["Fe"], "dashed")):
        at = [g(n, gains(n, spin)) for n in range(11)]
        c.path(at, color=hue, width=1.7, **({"dash": dash} if dash else {}))
        for n, p in enumerate(at):
            c.circle(p, 0.1, fill=hue if spin == "low" else "white", color=hue, width=1.2)
            if spin == "low" and 3 < n < 8:
                say(c, p[0] + (0.0 if n == 6 else -0.42 if n < 6 else 0.42), p[1] + (0.33 if n == 6 else 0.12), f"{gains(n, spin):.1f}", bold=True, hue=hue)
    for n in range(11):
        say(c, g(n, 0)[0], 0.6, str(n))
    say(c, 0.1, 6.0, "gaps", pos="right", hue="muted")
    say(c, g(7.0, 0)[0], g(0, 2.35)[1], "low spin: one hump", pos="right", hue=HUE["Co"])
    say(c, g(7.75, 0)[0], g(0, 1.4)[1], "high spin: two humps", pos="right", hue=HUE["Fe"])
