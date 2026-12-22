"""F4, Chapter 3, fig:sal-problem-molecules. Five molecules without their names."""

from _f4_ions import ion
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

FIVE = (("carbon-disulfide", 3), ("nitrogen-trifluoride", 4), ("sulfur-tetrafluoride", 5), ("dinitrogen-tetrafluoride", 6),
        ("bromine-pentafluoride", 6))


@figure("f4-03-problem-five-molecules", size=(FULL, 1.45), aspect="auto", kind="structure",
        alt="Five Lewis structures with numbers. 1: a carbon between two sulfurs, with double bonds. 2: a nitrogen with three "
            "fluorines. 3: a sulfur with four fluorines. 4: two nitrogens joined, each with two fluorines. 5: a bromine with "
            "five fluorines.")
def problem_five_molecules(c):
    page(c, FULL, 1.45)
    for k, (name, n) in enumerate(FIVE):
        assert len(molecules.structure(f"structures/{name}.yaml").atoms) == n
        x = (1.4, 4.05, 6.55, 9.25, 12.0)[k]
        ion(c, name, x, 2.15, bond=0.78)
        c.text((x, 0.28), rf"\strut \textbf{{{k + 1}}}", color="muted")
