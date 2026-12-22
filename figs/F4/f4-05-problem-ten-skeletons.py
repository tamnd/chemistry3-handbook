"""F4, Chapter 5, fig:ske-problem-ten. Ten skeletons without names, for a problem on formulas."""

from _f4_skel import MARK, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
S = molecules.structure
TEN = (S("structures/propan-2-ol.yaml"), S("structures/acetone.yaml"), S("structures/ethyl-acetate.yaml"), S("structures/urea.yaml"),
       S("structures/lactic-acid.yaml"), S("structures/toluene.yaml"), S("structures/nicotinic-acid.yaml"), S("structures/glycerol.yaml"),
       S("structures/thymol.yaml"), S("structures/2-2-4-trimethylpentane.yaml"))
X = (1.4, 4.0, 6.75, 9.4, 12.05, 1.05, 3.55, 6.5, 9.58, 12.18)
assert [m.formula for m in TEN] == ["C3H8O", "C3H6O", "C4H8O2", "CH4N2O", "C3H6O3", "C7H8", "C6H5NO2", "C3H8O3", "C10H14O", "C8H18"]


@figure("f4-05-problem-ten-skeletons", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Ten skeletons with the numbers 1 to 10 and no names. 1: a corner with two ends and OH. 2: a corner with two ends and a double "
            "line to O. 3: a chain with C=O and an O in it. 4: C=O between two NH2. 5: three carbons with OH, C=O and OH. 6: a benzene ring "
            "with one end. 7: a ring with N and a group COOH. 8: three carbons with three OH. 9: a benzene ring with OH and two branches. "
            "10: a chain of five carbons with three branches.")
def problem_ten_skeletons(c):
    page(c, FULL, 2.75)
    for k, mol in enumerate(TEN):
        x, y = X[k], 5.35 if k < 5 else 1.95
        skeleton(c, mol, (x, y), bond=0.64)
        c.text((x, y - 1.6), rf"\strut \textbf{{{k + 1}}}", color=MARK)
