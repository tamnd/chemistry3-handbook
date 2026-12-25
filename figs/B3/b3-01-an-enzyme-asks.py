"""B3, Chapter 1, fig:tfp-an-enzyme-asks. The same liquid in four glasses, each with another tool, and what it does afterwards."""

from _b3 import DNA, PROTEIN, RNA, cross, hook, page
from _b3_01 import chain, glass, helix, lines, scissors, words
from chb.figlib import FULL, figure


@figure("b3-01-an-enzyme-asks", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Four glasses. The first gets nothing, the second enzymes that cut protein, the third an enzyme that cuts RNA, the fourth an extract that cuts DNA. Under the first three stands a hook, and under the fourth a cross.")
def an_enzyme_asks(c):
    page(c, FULL, 2.95)
    tools = (["nothing", "(the control)"], ["enzymes that", "cut protein"], ["an enzyme that", "cuts RNA"], ["an extract that", "cuts DNA"])
    for k, name in enumerate(tools):
        x = 1.75 + 3.37 * k
        lines(c, x, 7.1, name)
        glass(c, x, 1.75, 2.6, 4.2, 0.8)
        for y, kind in ((4.35, "protein"), (3.35, "RNA"), (2.4, "DNA")):
            cut = (kind, k) in (("protein", 1), ("RNA", 2), ("DNA", 3))
            parts = [(x - 1.0, 0.75), (x + 0.3, 0.75)] if cut else [(x - 1.0, 2.0)]
            for a, w in parts:
                if kind == "protein":
                    chain(c, a, y, w, n=4 if cut else 8, r=0.1, high=0.1)
                else:
                    helix(c, a, y, w, one=kind == "RNA", high=0.16, turns=w)
            if cut:
                scissors(c, x + 0.02, y + 0.12, 0.42, -90, {"protein": PROTEIN, "RNA": RNA, "DNA": DNA}[kind])
        if k < 3:
            hook(c, x, 1.15, 0.26)
        else:
            cross(c, x, 1.15, 0.2, width=2.0)
        words(c, x, 0.45, "still works" if k < 3 else "is dead")
