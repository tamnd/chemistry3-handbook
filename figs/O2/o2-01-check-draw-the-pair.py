"""O2, Chapter 1, fig:mov-check-pair. Three partners at C=O with the first arrow only."""

from _o2 import page
from _o2_01 import fewer, frame, tag

from chb.figlib import FULL, figure, molecules

H = 1.35
THREE = (("hydroxide-adds-to-ethanal", 3, 0.5), ("hydride-and-pentan-3-one", 3, 4.7), ("ammonia-and-methanal", 4, 9.3))


@figure("o2-01-check-draw-the-pair", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three pairs of molecules, each with one curved arrow. A: from the lone pair of the hydroxide ion to the carbon atom of C=O in ethanal. B: from the pair of a hydride ion to the carbon atom of C=O in pentan-3-one. "
            "C: from the lone pair of ammonia to the carbon atom of methanal.")
def pairs(c):
    page(c, FULL, H)
    for k, (name, pin, x) in enumerate(THREE):
        rec = fewer(molecules.mechanism(f"mechanisms/{name}.yaml"), 1, keep=[0])
        frame(c, rec, 1, x, 1.25, pin=pin, bond=0.9, letters=(pin,))
        tag(c, "ABC"[k], x + 0.05, 3.1)
