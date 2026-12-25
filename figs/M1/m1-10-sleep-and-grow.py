"""M1, Chapter 10: sleep and grow."""

from _m1_10 import after, page, strand, words

from chb.figlib import FULL, figure


H = 2.5


@figure("m1-10-sleep-and-grow", size=(FULL, H), aspect="auto", kind="particles",
        alt="Six chains at three moments. At the start each has two units and a cap. After four steps four of them have grown and two have not. After twelve steps four of them have six units and two have five.")
def turns(c):
    page(c, FULL, H)
    for k, step in enumerate((0, 4, 12)):
        x = (0.4, 3.6, 8.2)[k]
        words(c, x, 5.85, f"step {step}", pos="right")
        for j, n in enumerate(after(step)):
            strand(c, x + 0.1, 5.05 - 0.8 * j, n, "cap", step=0.3, r=0.11)
            words(c, x + (1.35, 2.25, 2.75)[k], 5.05 - 0.8 * j, str(n), "mutedtext", "left")
