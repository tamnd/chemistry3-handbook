"""F2, Chapter 13, fig:was-ask. Three questions before something goes into a waste bottle."""

from _f2_01 import HOT
from _f2_13 import GOOD, tint, words

from chb.figlib import FULL, figure

ASK = [["Do I know what is in my beaker,", "and what is in the bottle?"], ["Do the two bear each other?", "The two data sheets, section 10"], ["Is it quiet: no bubbles, not warm,", "and is there room up to the line?"]]


@figure("f2-13-ask-before-you-join", size=(0.95 * FULL, 2.5), kind="map",
        alt="Three questions from top to bottom. Do I know what is in my beaker and what is in the bottle? Do the two bear each other, by section 10 of their data sheets? Is it quiet, "
            "and is there room up to the line? Three times yes leads to: pour, close, write it on the list. Each no leads to one box at the right: it stays in the fume hood, with its name on it, "
            "and you tell the person in charge at once, who decides.")
def ask(c):
    c.view(0, 12.73, 0, 6.7)
    for i, lines in enumerate(ASK):
        y = 5.95 - 1.75 * i
        c.rounded_rect(0.2, y - 0.6, 6.6, y + 0.6, 0.15, fill=tint("ink", 0.92), width=0.9)
        words(c, 3.4, y + 0.21, lines, step=0.42)
        c.arrow((3.4, y - 0.63), (3.4, y - 1.12 if i < 2 else 0.84), color=GOOD, width=1.3)
        words(c, 3.95, y - 0.87, "yes", color=GOOD)
        c.arrow((6.65, y), (8.35, y if i == 1 else (4.95 if i == 0 else 3.45)), color=HOT, width=1.3)
        words(c, 7.35, y + 0.3 if i != 2 else y - 0.12, "no", color=HOT)
    c.rounded_rect(0.2, 0.1, 6.6, 0.8, 0.15, fill=tint(GOOD, 0.85), color=GOOD, width=1.0)
    words(c, 3.4, 0.45, "pour, close, write it on the list")
    c.rounded_rect(8.4, 2.95, 12.65, 5.45, 0.15, fill=tint(HOT, 0.88), color=HOT, width=1.0)
    words(c, 10.52, 5.04, ["It stays in the fume hood,", "with its name on it.", "Tell the person in charge", "at once: that person", "decides."], step=0.42)
