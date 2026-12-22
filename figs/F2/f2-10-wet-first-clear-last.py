"""F2, Chapter 10, fig:mel-stages. Five stages of one melting in the thin tube."""

from _f2_10 import STAGES, tube

from chb.figlib import FULL, figure

SAY = ("dry", "first wet", "it sinks", "last crystal", "clear")


@figure("f2-10-wet-first-clear-last", size=(FULL, 2.1), panels=5, kind="story",
        alt="The same thin tube five times. First a dry powder. Then small drops at the wall. Then the powder has come off the wall and sinks into a liquid. Then one crystal is "
            "left in a clear liquid. At the end there is only clear liquid, half as high as the powder was.")
def stages(*cs):
    for c, what, say in zip(cs, STAGES, SAY, strict=True):
        c.view(-1.7, 1.7, -0.6, 5.0)
        tube(c, 0, 0, what, seed=21, long=4.6)
        c.caption = say
