"""F4, Chapter 9, fig:grp-four-steps. From the drawing to the name in four frames, for a molecule with one group."""

from _f4_groups import COUNT, KINDS, MARK, bent, dots, ending, has, marked, page, skeleton
from _f4_chain import numbers

from chb.figlib import FULL, figure, molecules

# atoms of the record: 1, 2, 4 and 5 the chain from the far end, 3 the branch, 6 the O of the OH
MOL = bent(has(molecules.structure("structures/3-methylbutan-1-ol.yaml"), "alcohol"), 30, 90, -30, 30, -30)
CHAIN = [5, 4, 2, 1]
STEPS = (("Which group?", "OH: -ol"), ("Which chain?", "four carbons: butan"), ("From which end?", "OH at 1, not at 4"),
         ("What is left?", "3-methylbutan-1-ol"))


@figure("f4-09-name-one-group", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="Four frames with the same skeleton. In the first the OH has a band: which group, minus ol. In the second dots "
            "mark the chain of four carbons that carries the OH: butan. In the third the numbers 1 to 4 start at the OH. In "
            "the fourth the branch at carbon 3 is marked, and the whole name is 3-methylbutan-1-ol.")
def name_one_group(c):
    page(c, FULL, 1.75)
    for k, (head, say) in enumerate(STEPS):
        x = 1.75 + 3.33 * k
        c.text((x, 4.1), rf"\strut \textbf{{{k + 1}}} {head}", color="mutedtext")
        d = marked(c, MOL, (x, 2.65), bond=0.72, r=0.23) if k in (0, 3) else skeleton(c, MOL, (x, 2.65), 0.72)
        if k == 1:
            dots(c, d, CHAIN, MARK, r=0.11)
        if k >= 2:
            numbers(c, d, CHAIN, MARK)
        if k == 3:
            dots(c, d, [3], COUNT, r=0.11)
            ending(c, (x, 0.85), say, "ol", "alcohol")
        else:
            c.text((x, 0.85), rf"\strut {say}", color=(KINDS["alcohol"].colour, MARK, MARK)[k])
