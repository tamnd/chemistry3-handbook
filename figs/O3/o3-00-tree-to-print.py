"""O3, tables: five questions for a mechanism, with empty lines for a reaction of one's own."""

from _o3_14_draw import FULL, GREY, IN, OUT, box, figure, page, words
from _o3_ideas import blank

ROWS = ((("More of the partner:", "is it faster?"), "it is there at the slow step", "it comes later, or there is plenty of it"),
        (("Two marked molecules:", "do halves mix?"), "the parts were apart on the way", "they stay in one pair or molecule"),
        (("A heavy atom at the bond:", "much slower?"), "the bond breaks on the highest pass", "it breaks at another place, or never"),
        (("The common ion:", "a brake?"), "a free cation is on the way", "no free one, or it is caught too fast"),
        (("Groups that pull electrons:", "do they help?"), r"a minus comes to the ring, $\rho > 0$", r"a minus leaves the ring, $\rho < 0$"))


@figure("o3-00-tree-to-print", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Five questions in boxes, one under the other, each with a branch for yes and a branch for no, and an empty line beside it. "
            "Is it faster with more of the partner? Do the halves of two marked molecules mix? Is it much slower with a heavy atom at the "
            "bond? Is the common ion a brake? Do groups that pull electrons help? Each branch names what the answer says.")
def tree_to_print(c):
    page(c, FULL, 3.4)
    words(c, 12.15, 8.35, "my reaction", "mutedtext")
    for k, (ask, yes, no) in enumerate(ROWS):
        y = 7.35 - 1.64 * k
        box(c, 2.3, y, 4.4, 1.06, list(ask), strong=True)
        for s, answer, text, ink in ((1, "yes", yes, IN), (-1, "no", no, OUT)):
            c.path([(4.55, y + s * 0.12), (4.75, y + s * 0.33), (4.95, y + s * 0.33)], color=ink, width=1.0)
            words(c, 5.0, y + s * 0.33, answer, ink, "right")
            words(c, 5.65, y + s * 0.33, text, pos="right")
        blank(c, 11.4, y - 0.1, 2.05)
        if k < 4:
            c.arrow((2.3, y - 0.58), (2.3, y - 1.06), color=GREY, width=1.0)
