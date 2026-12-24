"""F3, Chapter 13, fig:con-where-the-digits-end. The mass of the electron and the constant of gravitation, one digit in each cell."""

from _f3_13 import CONST, FIXED, READ, tint

from chb.figlib import FULL, figure


def cells(name):
    """(digits before the power of ten, how many of the last digits are in doubt, the number in the brackets)."""
    value, doubt = str(CONST[name]["value"]).split("e")[0], str(CONST[name]["uncertainty"]).split("e")[0]
    brackets = doubt.replace(".", "").lstrip("0")
    assert len(value) == len(doubt)
    return value, len(brackets), brackets


ROWS = [("mass of the electron", "m_e", r"\times 10^{-31}\ \mathrm{kg}"), ("constant of gravitation", "G", r"\times 10^{-11}\ \mathrm{m^3/(kg\,s^2)}")]
assert cells("m_e") == ("9.1093837139", 2, "28") and cells("G") == ("6.67430", 2, "15")


@figure("f3-13-where-the-digits-end", size=(FULL, 1.75), kind="drawing",
        alt="Two rows of digits in cells. The mass of the electron has eleven digits, 9.1093837139, and the last two, 39, are shaded. The constant of gravitation has six "
            "digits, 6.67430, and the last two, 30, are shaded. Under the shaded cells stands how far they may be off: 28 and 15.")
def where_the_digits_end(c):
    w = 0.6
    for (words, name, power), y in zip(ROWS, (3.0, 0.75), strict=True):
        value, doubtful, brackets = cells(name)
        c.text((0, y + 0.4), words, pos="right", gap=0)
        x, places = 4.35, []
        for ch in value:
            if ch == ".":
                c.text((x + 0.09, y + 0.2), ".", pos="center", gap=0, color="ink")
                x += 0.18
                continue
            places.append(x)
            x += w
        for i, (p, ch) in enumerate(zip(places, value.replace(".", ""), strict=True)):
            bad = i >= len(places) - doubtful
            c.polygon([(p, y), (p + w, y), (p + w, y + 0.8), (p, y + 0.8)], fill=tint(FIXED, 0.7) if bad else tint(READ, 0.88), color=FIXED if bad else READ, width=0.7)
            c.text((p + w / 2, y + 0.4), ch, pos="center", color="ink")
        c.label((x + 0.15, y + 0.4), power, pos="right", gap=0)
        for p, ch in zip(places[-doubtful:], brackets, strict=True):
            c.text((p + w / 2, y - 0.38), ch, pos="center", color=FIXED)
        c.text((places[-doubtful] - 0.1, y - 0.38), "±", pos="left", gap=0, color=FIXED)
    c.view(0, 13.4, 0, 3.95)
