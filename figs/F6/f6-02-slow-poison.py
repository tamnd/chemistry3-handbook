"""F6, Chapter 2, fig:alc-slow-poison. A hot pan and a slow poison, as an idea and without numbers."""

from _f6_02 import FULL, GREY, INK, SLIP, SOURCE, W, curve, figure, math, page, say


@figure("f6-02-slow-poison", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two lines over time. Above: a hand touches a hot pan, and the pain rises at once. Below: a person takes a slow poison again and again, and for a long time nothing is felt. "
            "The harm rises late, after a meal, a journey, a cold and bad news.")
def slow(c):
    page(c, FULL, 2.6)
    for y, name, end in ((4.1, "a hot pan", "pain"), (0.9, "a slow poison", "harm")):
        c.segment((2.6, y), (W - 0.3, y), color=INK, width=1.0, arrow="->")
        c.segment((2.6, y), (2.6, y + 1.7), color=INK, width=1.0, arrow="->")
        say(c, 0.1, y + 0.9, r"\textbf{" + name + "}", pos="right")
        say(c, 2.45, y + 1.65, end, pos="left", color=SLIP)
        say(c, W - 0.3, y - 0.3, "time", pos="left", color=GREY)
    curve(c, [(2.6, 4.13), (3.9, 4.13)] + [(3.9 + 0.09 * k, 4.13 + 1.35 * (1 - math.exp(-0.9 * k)) * math.exp(-0.035 * k)) for k in range(1, 90)], SLIP, 2.0)
    c.segment((3.9, 3.75), (3.9, 4.05), color=SOURCE, width=1.4, arrow="->")
    say(c, 3.9, 3.5, "touched", color=SOURCE)
    say(c, 5.3, 5.75, "the cause is clear", pos="right", color=GREY)
    curve(c, [(2.6 + 0.1 * k, 0.93 + 1.35 / (1 + math.exp(-(0.1 * k - 8.1) / 0.55))) for k in range(100)], SLIP, 2.0)
    for k in range(8):
        c.segment((3.3 + 0.75 * k, 0.55), (3.3 + 0.75 * k, 0.85), color=SOURCE, width=1.2, arrow="->")
    say(c, 5.9, 0.28, "taken again and again", color=SOURCE)
    for x, words in ((4.1, "a meal"), (5.7, "a journey"), (7.2, "a cold"), (8.8, "bad news")):
        c.circle((x, 1.75), 0.05, color=GREY, fill=GREY, width=0.3)
        say(c, x, 2.05, words, color=GREY)
    say(c, 10.0, 2.65, "which one was it?", pos="right", color=GREY)
