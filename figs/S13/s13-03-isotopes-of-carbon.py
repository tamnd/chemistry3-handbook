"""S13, Chapter 3, fig:zed-isotopes-of-carbon. The nuclei of three isotopes of carbon."""

from _s13 import nucleus, page

from chb.figlib import FULL, figure


@figure("s13-03-isotopes-of-carbon", size=(FULL, 1.75), kind="particles",
        alt=("Three nuclei of carbon, each with six protons. Carbon-12 has six neutrons and is stable. Carbon-13 has seven neutrons "
             "and is stable. Carbon-14 has eight neutrons and decays."))
def carbon(c):
    page(c, FULL, 1.75)
    for x, a, fate in ((2.3, 12, "stable"), (6.73, 13, "stable"), (11.16, 14, "decays one day")):
        nucleus(c, x, 3.15, 6, a - 6, 0.25)
        c.label((x, 1.5), rf"{{}}^{{{a}}}\mathrm{{C}}", pos="center")
        c.text((x, 0.9), f"6 p and {a - 6} n", pos="center")
        c.text((x, 0.35), fate, pos="center", size="footnotesize", color="mutedtext")
