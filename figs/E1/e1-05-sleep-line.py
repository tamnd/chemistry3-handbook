"""E1, Chapter 5, fig:tea-sleep. What is left at 23 h of a cup of 90 mg at 12, 14, 16 and 18 h, half-life 5 h."""

from _e1_05 import CAFFEINE, COFFEE, left, mug, page, quad, say, tint

from chb.figlib import FULL, figure

HOURS = (12, 14, 16, 18)
LEFT = [left(23, [(h, 90)], 5) for h in HOURS]
assert [round(v, 1) for v in LEFT] == [19.6, 25.8, 34.1, 45.0]


@figure("e1-05-sleep-line", size=(FULL, 2.2), kind="graph",
        alt="Four pairs of bars. Each cup has 90 mg. Of the cup at 12 are 20 mg left at eleven at night, of the one at 14 are 26 mg, of the one at 16 are 34 mg and of the one at 18 are 45 mg.")
def sleep(c):
    page(c, FULL, 2.2)
    x0, k = 3.6, 0.092
    say(c, x0, 5.2, "of 90 mg in the cup, left at eleven at night:", "mutedtext", "right")
    for i, (h, v) in enumerate(zip(HOURS, LEFT, strict=True)):
        y = 4.3 - 1.1 * i
        mug(c, 0.7, y - 0.33, 0.7, 0.7, 0.8, COFFEE)
        say(c, 1.5, y, f"at {h} h", pos="right")
        quad(c, x0, y - 0.27, x0 + k * 90, y + 0.27, fill="white", colour="muted", width=0.7)
        quad(c, x0, y - 0.27, x0 + k * v, y + 0.27, fill=tint(CAFFEINE, 0.4), colour=CAFFEINE)
        say(c, x0 + k * v + 0.15, y, f"{v:.0f} mg", pos="right")
