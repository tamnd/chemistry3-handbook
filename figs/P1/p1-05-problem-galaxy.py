"""P1, Chapter 5, fig:lin-problem-galaxy. The light of a far galaxy, computed: the four lines of hydrogen with each wavelength 5
percent longer. The strip does not say which element it is; the reader finds it."""

from _p1_05 import CODES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
FAR = [(w * 1.05, b) for w, b in CODES["H"]]
assert [f"{w:.1f}" for w, _ in FAR] == ["689.1", "510.4", "455.8", "430.7"]


@figure("p1-05-problem-galaxy", size=(FULL, 1.35), kind="spectrum", aspect="auto",
        alt="A dark strip with four lines, at 430.7, 455.8, 510.4 and 689.1 nanometres.")
def problem_galaxy(c):
    s = Strip(c, 0.4, 13.0, 0.0, 0.9).ground().lines(FAR, width=1.6)
    for w, _ in FAR:
        c.segment((s.x(w), 0.9), (s.x(w), 1.05), color="ink", width=0.5)
        c.text((s.x(w), 1.05), f"{w:.1f}", pos="above", gap=2, size="footnotesize")
    s.scale()
