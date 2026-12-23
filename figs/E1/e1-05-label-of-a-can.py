"""E1, Chapter 5, fig:tea-can. An invented can with the line of the European Union, and how to read it."""

from _e1_05 import TEAL, lines, page, quad, say, tint

from chb.figlib import FILL, FULL, figure

PER100, VOLUME = 32, 500
assert PER100 * VOLUME / 100 == 160 and PER100 * 10 == 320


@figure("e1-05-label-of-a-can", size=(FULL, 2.7), kind="drawing",
        alt="An invented can of 500 mL with the words: High caffeine content. Not recommended for children or pregnant or breast-feeding women (32 mg/100 mL). A box beside it: "
            "32 mg in 100 mL, five times 100 mL in the can, 160 mg in the can, 320 mg in a litre, and the line is needed above 150 mg in a litre.")
def can(c):
    page(c, FULL, 2.7)
    quad(c, 0.5, 0.7, 6.1, 6.1, fill="#DDE8FB", colour="ink", width=1.4)
    c.path([(0.5, 6.1), (0.8, 6.5), (5.8, 6.5), (6.1, 6.1)], width=1.4)
    c.path([(0.5, 0.7), (0.8, 0.35), (5.8, 0.35), (6.1, 0.7)], width=1.4)
    say(c, 3.3, 5.6, r"\textbf{ENERGY DRINK}")
    say(c, 3.3, 5.1, "500 mL", "mutedtext")
    quad(c, 0.75, 1.1, 5.85, 4.6, fill="white", colour="muted", width=0.7)
    lines(c, 3.3, 4.2, ("High caffeine content.", "Not recommended for", "children or pregnant or", "breast-feeding women", "(32 mg/100 mL)"), step=0.62)
    c.rounded_rect(7.1, 0.9, 13.35, 5.9, 0.15, color=TEAL, width=0.9, fill=tint(TEAL, 0.93), layer=FILL)
    say(c, 7.4, 5.4, r"\textbf{How to read it}", pos="right")
    for y, a, b in ((4.65, "in 100 mL", "32 mg"), (4.0, "in this can, 5 times", "160 mg"), (3.35, "in a litre, 10 times", "320 mg")):
        say(c, 7.4, y, a, pos="right")
        say(c, 13.05, y, b, pos="left")
    lines(c, 7.4, 2.45, ("The line is needed above 150 mg", "in a litre. Coffee and tea", "do not need it."), pos="right", colour="mutedtext")
