"""A1, Chapter 7, fig:edt-supervised-view. The flask with calmagite, from the first drops to more than enough. Colours after a description."""

from _a1_07 import BLUE, RED, STRUT, VIOLET, burette, drop, flask, page

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = (("the first drops", "wine red", RED, 0.92), ("shortly before the end", "a touch of violet", RED, 0.5), ("the end", "blue", BLUE, 0.45), ("more EDTA", "the same blue", BLUE, 0.15))


@figure("a1-07-lab-supervised-view", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="Four times the same flask under a burette. With the first drops it is wine red. Shortly before the end a touch of violet stands where the drop falls. At the end it is blue. With more EDTA it stays blue.")
def view(c):
    page(c, FULL, 2.75)
    for k, (when, what, colour, full) in enumerate(STEPS):
        x = 1.75 + 3.32 * k
        burette(c, x, 3.35, 2.75, full)
        drop(c, x, 3.0, 0.08)
        flask(c, x, 0.75, 1.95, colour)
        if k == 1:
            for r, ink in ((0.36, "#9B2F70"), (0.22, VIOLET)):
                c.circle((x, 1.33), r, n=30, fill=ink, color=None)
        c.text((x, 6.5), STRUT + when)
        c.text((x, 0.3), STRUT + what, color="mutedtext")
