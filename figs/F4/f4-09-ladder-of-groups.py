"""F4, Chapter 9, fig:grp-ladder. The order of the groups as stairs with three landings. The moving figure is
interactive/who-wins."""

from _f4_groups import KINDS, ORDER, page
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure, molecules

FORMULA = {"acid": r"\mathrm{COOH}", "ester": r"\mathrm{COO{-}R}", "amide": r"\mathrm{CONH_2}", "nitrile": r"\mathrm{C{\equiv}N}",
           "aldehyde": r"\mathrm{CHO}", "ketone": r"\mathrm{C{=}O}", "alcohol": r"\mathrm{OH}", "amine": r"\mathrm{NH_2}"}
FRONT = {"acid": "carboxy-", "ester": "acetyloxy-", "amide": "acetamido-", "nitrile": "cyano-", "aldehyde": "oxo-", "ketone": "oxo-",
         "alcohol": "hydroxy-", "amine": "amino-"}


@figure("f4-09-ladder-of-groups", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A stair of eight steps that goes down from left to right: acid, ester, amide, nitrile, aldehyde, ketone, "
            "alcohol, amine. Each step has the formula of its group and its ending. Three brackets under the stair say how "
            "many lines go from the carbon to O or N: three for the first four, two for the next two, one for the last two. A "
            "row under the stair has the prefix of each group when it loses. On the ground stand halogen, ether and nitro, "
            "which never get the ending.")
def ladder_of_groups(c):
    page(c, FULL, 3.4)
    x0, w = 0.45, 1.57
    for k, kind in enumerate(ORDER[:8]):
        x, top = x0 + k * w, 7.9 - 0.55 * k
        colour = KINDS[kind].colour
        c.path([(x, 2.35), (x + w, 2.35), (x + w, top), (x, top)], color=colour, width=0.9, closed=True, fill=tint(colour, 0.84))
        c.text((x + w / 2, top - 0.32), STRUT + KINDS[kind].name, color=colour)
        c.text((x + w / 2, top - 0.86), FORMULA[kind], math=True, size="footnotesize")
        c.text((x + w / 2, top - 1.38), STRUT + r"\textbf{" + KINDS[kind].ending.replace("-yl ", "") + "}", size="footnotesize")
        c.text((x + w / 2, 2.0), STRUT + FRONT[kind], size="scriptsize", color=colour)
    for first, last, count in ((0, 3, "three lines to O or N"), (4, 5, "two lines"), (6, 7, "one line")):
        a, b = x0 + first * w + 0.08, x0 + (last + 1) * w - 0.08
        c.path([(a, 1.55), (a, 1.4), (b, 1.4), (b, 1.55)], color="muted", width=0.9)
        c.text(((a + b) / 2, 1.08), STRUT + count, size="footnotesize", color="mutedtext")
    c.text((6.73, 0.42), STRUT + r"never an ending: chloro-, bromo-, methoxy-, nitro-", size="footnotesize", color="mutedtext")
    c.arrow((9.3, 8.0), (7.6, 8.0), color="muted", width=1.0)
    c.text((9.45, 8.0), STRUT + "higher gets the ending", size="footnotesize", color="mutedtext", pos="right")
