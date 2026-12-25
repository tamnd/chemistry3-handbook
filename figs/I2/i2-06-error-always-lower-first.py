"""I2, Chapter 6, fig:spn-error-lower-first. The wrong rule "fill from below" for six electrons and a small gap."""

from _i2_06 import cross, fill, hook, page, say, seats
from chb.figlib import FULL, figure


@figure("i2-06-error-always-lower-first", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Iron(II) with six water molecules, gap 10,400 per centimetre. Left with a cross: three pairs below and nothing above. Right with a hook: one pair and two single electrons below, two single electrons above. The measured "
            "moment 5.20 fits four single electrons.")
def error_always_lower_first(c):
    page(c, FULL, 1.65)
    c.label((1.75, 3.2), r"\mathrm{[Fe(H_2O)_6]^{2+}}", pos="center", gap=0)
    say(c, 1.75, 2.55, "gap 10,400 cm⁻¹")
    say(c, 1.75, 1.95, "six d electrons")
    for x, spin, words in ((5.3, "low", "three pairs: moment 0"), (10.3, "high", "four single: moment 4.90")):
        seats(c, x, 1.35, fill(6, spin), w=0.72, gap=1.35)
        (cross if spin == "low" else hook)(c, x + 1.65, 2.35, 0.24)
        say(c, x, 0.85, words)
    say(c, 7.8, 0.3, "measured at 290 K: 5.20", bold=True)
