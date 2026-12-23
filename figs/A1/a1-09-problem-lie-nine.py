"""A1, Chapter 9, fig:grv-lie. A page from a notebook with a sentence that cannot be true."""

from _a1_09 import STRUT, page

from chb.figlib import FULL, figure

H = 2.6
EMPTY, FULL_ONES, AFTER = (21.4062, 21.4060), (21.6533, 21.6519, 21.6518), 21.4031
assert round(FULL_ONES[-1] - EMPTY[-1], 4) == 0.2458 and round(FULL_ONES[-1] - AFTER, 4) == 0.2487
ROWS = (("empty crucible, twice from the oven", "\\quad ".join(f"{m:.4f}" for m in EMPTY) + " g"), ("with the barium sulfate", "\\quad ".join(f"{m:.4f}" for m in FULL_ONES) + " g"),
        ("empty again, after cleaning", f"{AFTER:.4f} g"))
SAYS = ("The last two with the solid agree, so the mass is constant.", "The crucible has not changed. It is only porcelain.")


@figure("a1-09-problem-lie-nine", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A page with lines. Empty crucible, twice from the oven: 21.4062 and 21.4060 grams. With the barium sulfate: 21.6533, 21.6519 and 21.6518 grams. Empty again, after cleaning: 21.4031 grams. Below stands: the last two with the "
            "solid agree, so the mass is constant. The crucible has not changed. It is only porcelain.")
def page_of_notes(c):
    page(c, FULL, H)
    c.polygon([(0.9, 0.25), (12.6, 0.25), (12.6, 6.3), (0.9, 6.3)], fill="#FFFDF3", color="#A8A29E", width=1.1)
    c.segment((1.7, 0.25), (1.7, 6.3), color="#E7A3A3", width=1.0)
    for k in range(7):
        c.segment((0.9, 5.4 - 0.76 * k), (12.6, 5.4 - 0.76 * k), color="#C9D7EA", width=0.7)
    for k, (a, b) in enumerate(ROWS):
        c.text((1.95, 5.4 - 0.76 * k + 0.34), STRUT + a, pos="right")
        c.text((12.3, 5.4 - 0.76 * k + 0.34), STRUT + b, pos="left")
    for k, t in enumerate(SAYS):
        c.text((1.95, 5.4 - 0.76 * (k + 4) + 0.34), STRUT + f"\\emph{{{t}}}", pos="right")
