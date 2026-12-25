"""A3, Chapter 7, fig:ift-further. Two lines 1 per centimetre apart, after four different ways."""

from _a3_07 import ANALYTE, foothold, frame, line, model, page, panel, say, seen, under
from chb.figlib import FULL, figure


@figure("a3-07-further-is-finer", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Four spectra of the same two lines, 1 per centimetre apart. After 0.2 centimetres there is one wide hill, after 0.5 one narrower hill, after 1 centimetre two hills that touch, after 2 centimetres two hills with free ground between them.")
def further_is_finer(c):
    page(c, FULL, 3.0)
    model(c, 13.3, 7.3)
    lines = [(-0.5, 1), (0.5, 1)]
    for k, far in enumerate((0.2, 0.5, 1, 2)):
        x0 = 0.1 + 3.35 * k
        panel(c, x0, 0.85, x0 + 3.2, 6.9)
        say(c, x0 + 1.6, 6.45, f"to {far:g} cm", bold=True)
        g = frame(c, (-4, 4), (0, 2.1), (x0 + 0.2, 1.5, x0 + 3.0, 5.9))
        for at in (-0.5, 0.5):
            line(c, g, at, 0, at, 2.05, hue="muted", dash="dashed")
        under(c, g, lambda v, f=far: seen(lines, f, v), ANALYTE, 0.8, n=500, width=1.5)
        foothold(c, g, (-3, 0, 3), names=("$-3$", "0", "3"))
    say(c, 6.73, 0.4, "distance from the middle of the two lines, in waves per centimetre", small=True, hue="muted")
