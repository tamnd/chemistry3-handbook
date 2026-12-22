"""F4, Chapter 11, fig:han-read. L-alanine and L-cysteine with their groups on the same places, and two different letters."""

from _f4_11 import BAD, GOOD, centre, drawn, note, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-clockwise-r", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Two wedge drawings with NH2 on a full wedge, H on a broken wedge and COOH on a plain line to the right. The group on the plain "
            "line to the left is CH3 in alanine and CH2SH in cysteine. In alanine the way from 1 over 2 to 3 goes against the clock and the "
            "letter is S. In cysteine it goes with the clock and the letter is R.")
def clockwise_r(c):
    page(c, FULL, 1.95)
    for x, name, words, want in ((3.4, "CH3", r"\textsc{l}-alanine", "S"), (10.1, "CH2SH", r"\textsc{l}-cysteine", "R")):
        g = {"NH2": (242, "w"), "COOH": (30, "-"), name: (150, "-"), "H": (298, "h")}
        assert drawn(g) == want
        centre(c, (x, 2.75), g, want=want, size=1.25, turn=True)
        note(c, (x - 0.35, 0.4), words, "ink", pos="center")
        c.text((x + 1.0, 0.4), rf"\strut \emph{{\textbf{{{want}}}}}", color=GOOD if want == "R" else BAD)
