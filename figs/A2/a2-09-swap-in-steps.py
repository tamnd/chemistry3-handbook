"""A2, Chapter 9, fig:exh-steps. The swap of a proton for a deuteron on ethanol, in two steps."""

from _a2_09 import FULL, GREY, PROTON, STRUT, figure, heavy, molecules, page

WAY = molecules.mechanism("mechanisms/ethanol-swaps-its-proton.yaml")
WORDS = (("A D comes.",), ("The old H goes.",), ("The H is in the water.",))


@figure("a2-09-swap-in-steps", size=(FULL, 3.3), aspect="auto", kind="mechanism",
        alt="Three pictures from left to right. First, a curved arrow goes from a lone pair of the oxygen atom of ethanol to a D of the ion D3O plus below it. "
            "Second, the oxygen atom has both H and D and a plus, and an arrow goes from heavy water above it to the H. Third, the "
            "ethanol has OD, and the ion with one H and two D is above it.")
def swap(c):
    page(c, FULL, 3.3)
    for k, x in enumerate((2.75, 7.25, 11.75)):
        first = len(c.items)
        molecules.state(c, WAY, k + 1, (x - 1.7 * 0.92, 4.6 + 0.85 * 0.92), bond=0.92, letters=(1,))
        heavy(c, first)
        c.text((x - 0.35, 0.4), STRUT + f"{k + 1}. " + WORDS[k][0], color=(PROTON, PROTON, GREY)[k])
        if k:
            molecules.reaction_arrow(c, (x - 2.95, 4.0), "<=>", 0.75)
