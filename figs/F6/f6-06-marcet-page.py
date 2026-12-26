"""F6, Chapter 6, fig:atw-marcet. A passage from Conversations on Chemistry, edition of 1817, conversation XIII, typed again."""

from _f6_06 import FULL, SOURCE, figure, leaf, page


LINES = [r"\textsc{Caroline.} In that case, I suppose, there would hardly be two", "compounds exactly similar, though composed of the same materials?", None,
         r"\textsc{Mrs. B.} On the contrary, it is found that a remarkable uniformity", "prevails, as to proportions, between the ingredients of bodies of similar",
         "composition. Thus water, as you may recollect to have seen in a former", "conversation, is composed of two volumes of hydrogen gas to one of",
         "oxygen, and this is always found to be precisely the proportion of its", "constituents, from whatever source the water be derived."]


@figure("f6-06-marcet-page", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="An old page with typed lines. Caroline: In that case, I suppose, there would hardly be two compounds exactly similar, "
            "though composed of the same materials? Mrs. B.: On the contrary, it is found that a remarkable uniformity prevails, "
            "as to proportions, between the ingredients of bodies of similar composition. Thus water is composed of two volumes "
            "of hydrogen gas to one of oxygen, and this is always found to be precisely the proportion of its constituents, from "
            "whatever source the water be derived. The lines with the two volumes have a blue ground.")
def marcet_page(c):
    page(c, FULL, 2.55)
    leaf(c, 0.3, 0.1, 13.15, 6.35, LINES, source="Jane Marcet, Conversations on Chemistry, fifth edition, 1817", marks=((7, SOURCE), (8, SOURCE)), lead=0.56)
