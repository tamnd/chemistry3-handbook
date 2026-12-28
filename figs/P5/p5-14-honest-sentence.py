"""P5, Chapter 14, fig:unk-honest. Four sentences about a gas that did not show, from the worst to the best."""

from _p5_14 import FULL, GREY, RIGHT, WRONG, cross, figure, hook, page, say

H = 2.5


@figure("p5-14-honest-sentence", size=(FULL, H), kind="drawing",
        alt="Four rows. It is not there, with a cross: nobody can know this. Not found, with a grey bar: how hard did you look. Not found, and less than 0.12 units, with a hook: now it is a number. The same with the line, the noise and the rule, with two hooks: somebody else can test it.")
def draw(c):
    page(c, FULL, H)
    rows = (("It is not there.", "", "nobody can know this", WRONG), ("Not found.", "", "how hard did you look?", GREY),
            ("Not found, and less than 0.12 units.", "", "now it is a number", RIGHT),
            ("Not found, and less than 0.12 units:", "the line at 2103, three times the noise.", "somebody else can test it", RIGHT))
    y = 5.75
    for k, (a, b, tells, colour) in enumerate(rows):
        if k == 0:
            cross(c, 0.45, y, 0.16)
        elif k == 1:
            c.segment((0.27, y), (0.63, y), color=GREY, width=1.8)
        else:
            hook(c, 0.45, y, 0.18)
            if k == 3:
                hook(c, 0.45, y - 0.48, 0.18)
        say(c, 1.1, y, a)
        if b:
            say(c, 1.1, y - 0.48, b)
        say(c, 8.7, y, tells, color=colour)
        c.segment((0.1, y - (0.95 if b else 0.62)), (13.3, y - (0.95 if b else 0.62)), color="light", width=0.5)
        y -= 1.3
