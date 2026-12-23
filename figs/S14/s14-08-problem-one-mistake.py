"""S14, Chapter 8, fig:met-problem-one-mistake. A layer of magnesium with too few electrons."""

from _s14_08 import FILL, POOL, core, electron, packed, page, spread

from chb.figlib import figure

SIZE = (3.7, 1.75)


@figure("s14-08-problem-one-mistake", size=SIZE, kind="particles",
        alt="Eight red cores with 2+ stand in two packed rows of four on a green ground. Between them there are eight small blue electrons with a minus.")
def problem_one_mistake(c):
    page(c, *SIZE)
    box = (0.4, 0.35, 9.0, 4.1)
    c.rounded_rect(*box, 0.25, fill=POOL, color=None, layer=FILL)
    cores = packed(1.4, 1.35, 2, 4, 1.95)
    for p in spread(8, (box[0] + 0.25, box[1] + 0.25, box[2] - 0.25, box[3] - 0.25), cores, 0.42, 0.15, seed=3, gap=0.4):
        electron(c, *p, 0.15)
    for p in cores:
        core(c, p, 2, 0.42)
