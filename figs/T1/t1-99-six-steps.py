"""T1, The balance card, fig:t1-six-steps. The sentences, the six steps, and what to do with what you see."""

from _t1 import GREY, LINE, MASS, page, tint, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 3.6
STEPS = ("draw", "choose a line", "choose a basis", "write what you know", "count", "solve and check")
SENTENCES = (("whole mass", "stored = in $-$ out"), ("one substance", "stored = in $-$ out $+$ made $-$ used up"), ("energy", "stored = in $-$ out, with heat and work"))
SEE = (("a reaction", "atoms, or one extent", "4"), ("a loop", "line round all, then cut", "5, 11"), ("gas over liquid", "vapour pressure", "6, 7"),
       ("heat, or a motor", "kJ for each kilogram", "8, 9"), ("a level that moves", "slope = in $-$ out", "10"), ("a spare balance", "keep it as a test", "3"))


@figure("t1-99-six-steps", size=(FULL, H), kind="drawing",
        alt="A card in three parts. At the top three sentences: for the whole mass, stored is in minus out; for one substance, stored is in minus out plus made minus used up; for energy, stored is in minus out, with heat and work. At the bottom left the six steps: draw, choose a line, choose a basis, write what you know, count, solve and check. At the bottom right what to do with what you see: a reaction, atoms or one extent, Chapter 4; a loop, a line round all and then a cut, Chapters 5 and 11; gas over a liquid, the vapour pressure, 6 and 7; heat or a motor, kilojoules for each kilogram, 8 and 9; a level that moves, the slope is in minus out, 10; a spare balance, keep it as a test, 3.")
def back(c):
    page(c, FULL, H)
    card(c, 0.1, 6.55, 13.36, 9.0)
    for k, (what, says) in enumerate(SENTENCES):
        y = 8.5 - 0.72 * k
        words(c, 0.45, y, what, pos="right", colour=MASS, gap=0)
        words(c, 3.9, y, says, pos="right", gap=0)
    card(c, 0.1, 0.15, 4.75, 6.3)
    for k, t in enumerate(STEPS):
        y = 5.15 - 0.86 * k
        c.circle((0.65, y), 0.28, width=1.0, fill=tint(GREY, 0.75))
        words(c, 0.65, y, str(k + 1))
        words(c, 1.1, y, t, pos="right", colour=LINE if k == 1 else "ink", gap=0)
    words(c, 0.45, 5.9, "for every sheet", pos="right", colour=GREY, gap=0)
    card(c, 5.0, 0.15, 13.36, 6.3)
    for x, t in ((5.25, "you see"), (8.45, "you use"), (12.1, "chapter")):
        words(c, x, 5.9, t, pos="right", colour=GREY, gap=0)
    for k, (see, use, where) in enumerate(SEE):
        y = 5.15 - 0.86 * k
        words(c, 5.25, y, see, pos="right", gap=0)
        words(c, 8.45, y, use, pos="right", gap=0)
        words(c, 12.35, y, where, pos="right", gap=0)
        if k:
            c.segment((5.25, y + 0.43), (13.1, y + 0.43), color="light", width=0.6)
