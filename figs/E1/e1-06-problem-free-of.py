"""E1, Chapter 6, fig:pan-problem-box. The box of an invented pan, with six lines."""

from _e1 import page
from _e1_label import pack

from chb.figlib import HALF, figure

LINES = ("1. free of substance X!", "2. nonstick for ever", "3. never heat it empty", "4. low or medium heat", "5. spoons of wood or plastic", "6. coating: PTFE")


@figure("e1-06-problem-free-of", size=(HALF, 1.9), kind="drawing",
        alt="A box with the invented name Easy Pan and six lines: free of substance X, nonstick for ever, never heat it empty, low or medium heat, spoons of wood or plastic, coating PTFE.")
def free(c):
    page(c, HALF, 1.9)
    pack(c, 0.55, 0.15, 5.6, 4.45, "Easy Pan", LINES, head="On the box:")
