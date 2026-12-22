"""F1, Chapter 13, fig:num-citric-acid. Citric acid with its three acid groups."""

from chb.figlib import figure, molecules

MOL = molecules.structure("structures/citric-acid.yaml")


@figure("f1-13-citric-acid", size=(3.4, 2.0), kind="structure",
        alt="The skeletal formula of citric acid. A chain of five carbon atoms carries an acid group at each end, and the middle carbon "
            "carries an OH group and a third acid group. The three OH parts of the acid groups are marked.")
def citric_acid(c):
    molecules.skeletal(c, MOL, highlight=(1, 9, 13))
