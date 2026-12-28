"""Q2, Chapter 1, fig:pln-page. The form with seven parts."""
from _q2_01 import FULL, PARTS, figure, form, page

ENTRIES = (("One sentence with a question mark, about the substance",), ("The two sides, with the same atoms and electrons",), ("Phase, shapes, temperature, and what falls away",),
           ("Method and functions, the same for both sides, with a reason",), ("The size at which the answer would change",), ("A case of the same kind with a measured answer",),
           ("The result that makes me stop, and the place of the files",))


@figure("q2-01-plan-of-one-page", size=(FULL, 2.7), kind="drawing",
        alt="A form with seven rows. Question: one sentence with a question mark, about the substance. Difference: the two sides, with the same atoms and electrons. Model: phase, shapes, temperature, and what falls away. "
            "Method: method and functions, the same for both sides, with a reason. Allowed error: the size at which the answer would change. Test: a case of the same kind with a measured answer. End: the result that makes me stop, and the place of the files.")
def plan(c):
    page(c, FULL, 2.7)
    form(c, 0.2, 0.2, 13.25, 6.65, [(f"{i + 1}  {p}", e) for i, (p, e) in enumerate(zip(PARTS, ENTRIES, strict=True))], name=3.1)
