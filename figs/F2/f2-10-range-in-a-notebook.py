"""F2, Chapter 10, fig:mel-notebook. Two lines of two notebooks about the same tube."""

from _f2_04 import PUSH, STEEL, tint

from chb.figlib import FULL, figure

PAPER, RULE = "#FFFDF5", "#A9BCCB"


def page(c, lines, w=9.4, h=5.2):
    c.rounded_rect(0, 0, w, h, 0.12, fill=PAPER, color=STEEL, width=0.8)
    for i in range(5):
        c.segment((0.3, 0.75 + 0.9 * i), (w - 0.3, 0.75 + 0.9 * i), color=RULE, width=0.5)
    c.segment((1.1, 0), (1.1, h), color=tint(PUSH, 0.55), width=0.6)
    for i, line in enumerate(lines):
        if line:
            c.text((1.4, 4.35 - 0.9 * i + 0.28), line, pos="right", gap=0, size="small")


@figure("f2-10-range-in-a-notebook", size=(FULL, 1.95), panels=2, kind="drawing",
        alt="Two notebook pages. The first says: benzoic acid, melting point 122. The second says: benzoic acid, tube 2, first wet 121.8 degrees Celsius, clear 122.4 degrees "
            "Celsius, heated by 1 degree per minute near the end, the melt has no colour, melting range 121.8 to 122.4 degrees Celsius.")
def notebook(a, b):
    for c in (a, b):
        c.view(-0.2, 9.6, -0.2, 5.4)
    page(a, ["benzoic acid", "mp 122"])
    page(b, ["benzoic acid, tube 2", "first wet 121.8 °C, clear 122.4 °C", "1 °C per minute near the end", "melt without colour", "melting range 121.8 to 122.4 °C"])
    a.caption = "one number"
    b.caption = "a range and how it was found"
