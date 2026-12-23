"""A2, Chapter 6, fig:cnm-summary. The three readings of a carbon file in one picture each: count, place, hydrogen atoms."""

from _a2 import CARBON, GREY, page, tint
from _a2_06 import FILE2, even, lines, words
from _a2_spectra import Sheet

from chb.figlib import FULL, figure

H = 2.5


@figure("a2-06-summary-three-readings", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three small spectra side by side. How many: seven lines numbered 1 to 7. Where: the same seven lines on a ruler with its zones. "
            "How many hydrogen atoms: lines upward for CH and CH3, downward for CH2, and an empty place for carbon without hydrogen.")
def summary(c):
    page(c, FULL, H)
    w = 4.0
    x = [0.15 + k * 4.58 for k in range(3)]
    for k, (head, foot) in enumerate((("How many?", ("at most one line", "for each kind")), ("Where?", ("the zone says what", "sits on the atom")), ("How many H?", ("DEPT counts them", "for each line")))):
        c.rounded_rect(x[k], 1.45, x[k] + w, 5.4, 0.1, color=CARBON, width=1.0, fill=tint(CARBON, 0.97))
        words(c, x[k] + w / 2, 5.9, rf"\textbf{{{head}}}")
        lines(c, x[k] + w / 2, 0.95, foot)
    even(c, (x[0] + 0.2, x[0] + w - 0.2, 2.1, 4.6), FILE2, 0.8, ticks=(), axis="", mark=False)
    words(c, x[0] + w / 2, 4.75, "seven lines", "mutedtext")
    s = even(c, (x[1] + 0.2, x[1] + w - 0.2, 2.5, 4.6), FILE2, 0.75, ticks=(), axis="", mark=False)
    for a, b in ((220, 185), (185, 160), (160, 90), (90, 50), (50, 0)):
        c.rounded_rect(s.x(a) + 0.02, 1.95, s.x(b) - 0.02, 2.35, 0.05, color=GREY, width=0.8, fill=tint(GREY, 0.8))
    words(c, x[1] + w / 2, 4.75, "zones", "mutedtext")
    t = Sheet(c, (x[2] + 0.2, x[2] + w - 0.2, 3.4, 4.6), 4, 0, "carbon", (), "", CARBON, mark=False)
    for v, h, name in ((3.5, 1, "CH"), (2.5, 1, "CH$_3$"), (1.5, -1, "CH$_2$")):
        t.bar(v, h, width=1.8)
        words(c, t.x(v), t.y(h) + 0.27 * h, name)
    c.circle((t.x(0.5), 3.4), 0.16, color="muted", width=0.8, dash="dashed")
    words(c, t.x(0.5), 3.85, "C")
