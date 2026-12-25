"""I2, Chapter 7, fig:hmp-hausmannite. The two kinds of manganese in the oxide Mn3O4."""

from _i2_04 import model
from _i2_07 import page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-manganese-oxide-has-both", size=(FULL, 2.85), aspect="auto", kind="crystal",
        alt="The two kinds of manganese in the oxide with three manganese and four oxygen. Left, manganese(II) with four oxygen at 204.4 pm. Right, manganese(III) with four oxygen near at 193.2 pm and two far, above and below, at 228.4 pm.")
def manganese_oxide_has_both(c):
    page(c, FULL, 2.85)
    two = [("O", p) for p in ((-157.4, 0, -130.0), (0, -157.4, 130.0), (0, 157.4, 130.0), (157.4, 0, -130.0))]
    three = [("O", p) for p in ((-128.5, -144.2, 6.0), (-128.5, 144.2, -6.0), (128.5, -144.2, 6.0), (128.5, 144.2, -6.0), (0, -16.0, 227.8), (0, 16.0, -227.8))]
    for x, atoms, title, lines in ((3.4, two, "manganese(II), five d electrons", ("four at 204.4 pm",)), (10.0, three, "manganese(III), four d electrons", ("four at 193.2 and two at 228.4 pm",))):
        panel(c, x - 3.25, 0.1, x + 3.25, 7.1)
        model(c, (x, 3.75), "Mn", atoms, 30, 14, 0.0085, rm=0.42, r=0.36)
        say(c, x, 6.75, title, bold=True)
        for k, words in enumerate(lines):
            say(c, x, 0.6 - 0.5 * k, words)
