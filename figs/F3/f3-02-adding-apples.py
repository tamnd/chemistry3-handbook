"""F3, Chapter 2, fig:usi-adding-apples. Three sums: ready, ready after one factor, and never."""

from _f3_02 import COUNT, GOOD, KG_PER_LB, LATER, LITRES, NEED, POINT, POUNDS, tint

from chb.figlib import FULL, figure

assert (LITRES, NEED, f"{POUNDS:.0f}", f"{NEED - POUNDS * KG_PER_LB:.0f}") == (7682, 22300, "13597", "16132")

ROWS = ((("3924 L", GOOD), "+", ("3758 L", GOOD), "7682 L", "one sort, one unit", GOOD),
        (("22,300 kg", GOOD), "−", ("13,597 lb", LATER), "16,132 kg", "one sort, two units: first a factor", LATER),
        (("6007 J/mol", GOOD), "−", ("22.0 J/(mol K)", COUNT), "?", "two sorts: never", POINT))


@figure("f3-02-adding-apples", size=(FULL, 1.8), kind="drawing",
        alt="Three rows of tiles. First, 3924 litres plus 3758 litres is 7682 litres: one sort, one unit. Second, 22,300 kilograms minus "
            "13,597 pounds is 16,132 kilograms: one sort, two units, first a factor. Third, 6007 joules for each mole minus 22.0 joules "
            "for each mole and kelvin has a question mark: two sorts, never.")
def adding_apples(c):
    for k, ((a, ca), sign, (b, cb), result, words, colour) in enumerate(ROWS):
        y = -1.45 * k
        for x, w, text, tone in ((0, 3.0, a, ca), (3.9, 3.7, b, cb), (8.5, 2.6, result, colour if k else GOOD)):
            c.rounded_rect(x, y - 0.45, x + w, y + 0.45, 0.12, color=tone, width=0.9, fill=tint(tone, 0.8) if text != "?" else "white")
            c.text((x + w / 2, y), text, pos="center", color=tone)
        c.text((3.45, y), sign, pos="center")
        c.text((8.05, y), "=", pos="center")
        c.text((11.6, y), words, pos="right", gap=0, color=colour, size="footnotesize")
