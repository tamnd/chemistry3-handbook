"""A1, Chapter 12, fig:elc-lie. A page of a notebook with one line that should have stopped the writer."""

from _a1_12 import STRUT, W, page

from chb.figlib import FULL, figure

LINES = ("Set the meter with one buffer: 6.86 reads 6.86.", "Slope: 59.16 mV, from the book. Not measured.", "Check in the buffer 4.01: it reads 4.33. Close enough.",
         r"Juice: pH $3.88 \pm 0.01$", r"Milk: pH $6.70 \pm 0.01$", r"Why $\pm 0.01$: the number did not move for a minute.")


@figure("a1-12-problem-lie-twelve", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A page of a notebook with six lines. The meter was set with one buffer, 6.86. The slope 59.16 mV is from the book, not measured. The buffer 4.01 reads 4.33, close enough. Juice 3.88 and milk 6.70, "
            "each plus or minus 0.01, because the number did not move for a minute.")
def lie(c):
    page(c, FULL, 2.1)
    c.polygon([(1.2, 0.1), (W - 1.2, 0.1), (W - 1.2, 5.2), (1.2, 5.2)], fill="#FFFDF5", color="muted", width=0.9)
    c.segment((2.0, 0.1), (2.0, 5.2), color="#E8A0A8", width=0.8)
    for k, words in enumerate(LINES):
        y = 4.65 - 0.78 * k
        c.segment((1.2, y - 0.32), (W - 1.2, y - 0.32), color="#D6E2EE", width=0.6)
        c.text((2.3, y), STRUT + words, pos="right", gap=0)
