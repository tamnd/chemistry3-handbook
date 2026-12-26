"""I2, Chapter 2, fig:lig-strong. Five meanings of the word strong, each with its own number and its chapter."""

from _i2_02 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = (("few metal ions stay free", "the constant of the complex", "10"),
        ("it opens a wide gap for the d electrons", r"the gap $\Delta$, from the colour", "4"),
        ("it leaves slowly", "the time that one ligand stays", "12"),
        ("it goes well with this metal, hard or soft", "constants with two metals, compared", "9"),
        ("it closes a ring", "the gain over two single hands", "11"))


@figure("i2-02-strong-donor-is-small-question", size=(FULL, 1.6), aspect="auto", kind="story",
        alt="A table with five meanings of a strong ligand. Few metal ions stay free: the constant, Chapter 10. It opens a wide gap: the gap from the "
            "colour, Chapter 4. It leaves slowly: the time of stay, Chapter 12. It goes well with a hard or a soft metal: two constants compared, "
            "Chapter 9. It closes a ring: the gain over two single hands, Chapter 11.")
def strong_donor_is_small_question(c):
    page(c, FULL, 1.6)
    t = tb.Table(c, [[STRUT + x for x in row] for row in ROWS], head=["what somebody means by strong", "the number for it", "chapter"], height=0.62,
                 widths=[6.2, 5.5, 1.5], at=(0.1, 3.95), align=["left", "left", "center"])
    for k in (0, 2, 4):
        t.tint(row=k, color="#0F766E", k=0.92)
