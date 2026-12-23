"""A1, Chapter 2, fig:sep-lie. A page from a notebook with a sentence that cannot be true."""

from _a1_02 import STRUT, page

from chb.figlib import FULL, figure

H = 2.35
PORTION, BOTH, ADDED, BLANK = 3.0, 8.9, 5.0, 0.9
assert round(100 * (BOTH - PORTION) / ADDED) == 118
ROWS = (("empty vessel, all steps", f"{BLANK} $\\mu$g"), ("one portion", f"{PORTION} $\\mu$g"), (f"equal portion, {ADDED} $\\mu$g added", f"{BOTH} $\\mu$g"),
        ("recovery", "118 percent"))


@figure("a1-02-problem-lie-two", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A page with lines. Empty vessel through all steps 0.9 micrograms. One portion 3.0 micrograms. An equal portion with 5.0 micrograms added 8.9 micrograms. Recovery 118 percent. Below "
            "stands: more than 100 percent, because the iron of the blank was found too. The blank explains it.")
def page_of_notes(c):
    page(c, FULL, H)
    c.polygon([(1.6, 0.25), (11.9, 0.25), (11.9, 5.75), (1.6, 5.75)], fill="#FFFDF3", color="#A8A29E", width=1.1)
    c.segment((2.5, 0.25), (2.5, 5.75), color="#E7A3A3", width=1.0)
    for k in range(7):
        c.segment((1.6, 4.95 - 0.72 * k), (11.9, 4.95 - 0.72 * k), color="#C9D7EA", width=0.7)
    for k, (a, b) in enumerate(ROWS):
        y = 4.95 - 0.72 * k
        c.text((2.8, y + 0.32), STRUT + a, pos="right")
        c.text((11.4, y + 0.32), STRUT + b, pos="left")
    c.text((2.8, 2.07 + 0.32), STRUT + "\\emph{More than 100 percent. The blank explains it:}", pos="right")
    c.text((2.8, 1.35 + 0.32), STRUT + "\\emph{its 0.9 $\\mu$g was found together with the addition.}", pos="right")
