"""F4, Chapter 11, fig:han-problem-centres. Six skeletons without wedges: which atoms are centres?"""

from _f4_11 import note, page
from _f4_11 import EIGHT, flat
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
FILES = ("structures/propane-1-2-diol.yaml", "structures/thymol.yaml", "structures/camphor.yaml", "structures/ascorbic-acid.yaml",
         "structures/naproxen.yaml", "structures/aspartame.yaml")


@figure("f4-11-problem-eight-centres", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Six skeletal formulas without wedges: propane-1,2-diol, thymol, camphor, ascorbic acid, naproxen and aspartame.")
def problem_eight_centres(c):
    page(c, FULL, 2.95)
    for path, x, y, low in zip(FILES, (1.6, 5.0, 8.3, 11.5, 3.3, 9.9), (5.95, 5.95, 5.95, 5.95, 2.15, 1.95), (4.2,) * 4 + (0.4,) * 2, strict=True):
        name, bond, _ = EIGHT[path]
        skeleton(c, flat(molecules.structure(path)), (x, y), bond)
        note(c, (x if name != "aspartame" else x - 1.3, low), name)
