"""F1, Chapter 12, fig:apx-crucible. A crucible is weighed with and without a solid. The difference keeps three digits of six."""

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure, tint

FULL_MASS, EMPTY, UNSURE = 18.2573, 18.2406, 0.0001
SOLID = FULL_MASS - EMPTY
assert f"{SOLID:.4f}" == "0.0167" and round(200 * UNSURE / SOLID, 1) == 1.2 and round(FULL_MASS / SOLID, -1) == 1090
assert f"{100 * UNSURE / FULL_MASS:.5f}" == "0.00055"
STEP = 0.5
GREY = "#9AA1A7"


def balance(c, x, digits, solid):
    """A balance with its display, and a crucible on the pan."""
    c.polygon([(x, 0), (x + 6.4, 0), (x + 5.8, 2.3), (x + 0.6, 2.3)], fill="#E4E7EA", color="#5C656D", width=1.1)
    c.polygon([(x + 1.3, 0.45), (x + 5.1, 0.45), (x + 5.1, 1.75), (x + 1.3, 1.75)], fill="white", color="#5C656D", width=0.9)
    for k, ch in enumerate(digits):
        c.label((x + 1.7 + k * STEP, 0.93 if ch == "." else 1.1), ch, pos="center", color=GREY if k < 4 else "ink")
    c.segment((x + 3.2, 2.3), (x + 3.2, 2.9), color="#5C656D", width=2.4)
    c.segment((x + 1.4, 2.95), (x + 5.0, 2.95), color="#5C656D", width=2.4)
    if solid:
        c.polygon([(x + 2.53, 3.62), (x + 3.87, 3.62), (x + 3.6, 3.95), (x + 3.2, 4.08), (x + 2.8, 3.95)], fill="white", color="ink", width=0.8)
    c.polyline([(x + 2.0, 5.3), (x + 2.6, 3.1), (x + 3.8, 3.1), (x + 4.4, 5.3)], color="#8A6B4F", width=2.0)


@figure("f1-12-crucible", size=(FULL, 2.0), kind="apparatus",
        alt="Two balances with a crucible on the pan. With a little white solid the display says 18.2573, and empty it says 18.2406. The digits 18.2 are "
            "grey in both. On the right stands the difference, 0.0167 gram, with an uncertainty of 0.0002 gram in the worst case, 1.2 percent.")
def crucible(c):
    balance(c, 0, "18.2573", True)
    c.label((7.3, 1.1), "-", pos="center")
    balance(c, 8.2, "18.2406", False)
    c.label((15.5, 1.1), "=", pos="center")
    c.polygon([(16.2, 0.2), (21.6, 0.2), (21.6, 2.0), (16.2, 2.0)], fill=tint(SHORT, 0.88), color=SHORT, width=1.1)
    c.label((18.9, 1.1), r"0.0167\ \mathrm{g}", pos="center")
    c.text((3.2, 5.6), "with the solid", pos="above", gap=0)
    c.text((11.4, 5.5), "empty", pos="above", gap=0)
    c.text((18.9, 3.9), "uncertain by up to", pos="center", color=EXACT)
    c.label((18.9, 2.9), r"0.0002\ \mathrm{g} = 1.2\,\%", pos="center", color=EXACT)
