"""Q1, Chapter 14, fig:mis-check-orbital. Three sentences about orbitals; which are right?"""

from _q1_14 import INK, MOST, SQUARE, page, text, tint

from chb.figlib import figure

H = 2.35


@figure("q1-14-check-orbital", size=(MOST, H), kind="drawing",
        alt="Three boxes with a letter and a sentence each. a: An orbital is a function of one electron. b: Ethene has a sigma and a pi orbital, and no other description is right. c: The levels of the filled orbitals say roughly what it costs to take one electron away.")
def three(c):
    page(c, MOST, H)
    rows = (("a", ("An orbital is a function of one electron.",)),
            ("b", (r"Ethene has a $\sigma$ and a $\pi$ orbital, and no other", "description is right.")),
            ("c", ("The levels of the filled orbitals say roughly", "what it costs to take one electron away.")))
    for i, (name, lines) in enumerate(rows):
        y = 5.0 - 1.95 * i
        c.rounded_rect(1.4, y - 0.8, 11.8, y + 0.8, 0.15, color=SQUARE, fill=tint(SQUARE, 0.93), width=0.9)
        text(c, 0.75, y, name, INK, size="small")
        for k, t in enumerate(lines):
            text(c, 1.75, y + 0.48 * ((len(lines) - 1) / 2 - k), t, INK, "right", gap=0, size="small")
