"""O1, Chapter 8, fig:sub-nucleophile-or-base. The hydroxide ion takes a proton, and it attacks a carbon atom."""

from _o1_08 import CENTRE, IN, OUT, mark, page, state, step, way, words

from chb.figlib import FULL, figure


@figure("o1-08-nucleophile-or-base", size=(FULL, 2.3), kind="drawing",
        alt="Two lines. Above, a pair of the hydroxide ion goes to the hydrogen atom of hydrogen chloride, and the pair of the bond goes to chlorine; "
            "this gives water and chloride, and hydroxide is a base. Below, the same pair goes to the carbon atom of chloromethane, and the pair "
            "of the bond goes to chlorine; this gives methanol and chloride, and hydroxide is a nucleophile.")
def both_jobs(c):
    page(c, FULL, 2.3)
    for name, y, job, goal in (("hydroxide-and-hydrogen-chloride", 4.45, "a base", "to hydrogen"),
                               ("hydroxide-and-chloromethane", 1.75, "a nucleophile", "to carbon")):
        m = step(name)
        d, at = state(c, m, 1, 0.5, y, letters=(3,))
        for n, colour in ((2, IN), (3, CENTRE), (4, OUT)):
            mark(c, at(n), colour)
        way(c, 6.4, y, 1.0)
        d, at = state(c, m, 2, 8.0, y, letters=(3,))
        for n, colour in ((2, IN), (3, CENTRE), (4, OUT)):
            mark(c, at(n), colour)
        words(c, 0.5, y - 1.05, f"Here hydroxide is {job}: its pair goes {goal}.", "mutedtext", "right")
    c.segment((0.3, 2.95), (13.1, 2.95), color="light", width=0.8)
