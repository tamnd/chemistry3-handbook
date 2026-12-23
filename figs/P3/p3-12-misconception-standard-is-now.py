"""P3, Chapter 12, fig:ext-misconception-standard-is-now. Two quantities with nearly the same letter."""

from _p3_12 import GIBBS, RIGHT, grid, page

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("Which mixture?", "each substance in its standard state", "the one in the vessel, now"),
        ("What does it say?", "how large $K$ is", "which way the mixture goes"),
        ("Where from?", "a table", "the table and $Q_\\mathrm{r}$"),
        ("Does it change on the way?", "no", "yes, up to zero"),
        ("At balance?", "any value", "zero"))


@figure("p3-12-misconception-standard-is-now", size=(FULL, 2.25), kind="drawing",
        alt="A table with five questions and two columns, the standard Gibbs energy and the Gibbs energy of the mixture now. The first belongs to the "
            "standard states, gives K, comes from a table and does not change. The second belongs to the vessel now, gives the direction, needs the quotient, "
            "changes on the way, and is zero at balance.")
def two_letters(c):
    page(c, FULL, 2.25)
    grid(c, 0.25, 5.5, (3.7, 5.3, 4.0), ROWS, head=("", "$\\Delta G^\\circ$", "$\\Delta G$"), row=0.84, colours={1: GIBBS, 2: RIGHT}, align=["left", "center", "center"])
