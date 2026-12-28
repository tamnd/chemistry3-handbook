"""T2, Chapter 7, fig:hxr-ladder-of-u. Overall coefficients on a scale of powers of ten."""

from _t2_07 import BACK, COLD, FILL, FULL, GREY, HEAT, STILL, figure, ladder, page, rect, tint, words

ROWS = (("air and air", 7.9, 7.9, COLD), ("water and air", 11.3, 11.3, COLD), ("steam and air", 14.2, 14.2, STILL), ("water and water", 340, 400, COLD),
        ("steam and water", 1050, 1050, HEAT), ("milk and milk, thin plates", 5000, 5000, HEAT))


@figure("t2-07-ladder-of-u", size=(FULL, 2.7), kind="graph",
        alt="Six bars on a scale in powers of ten. Air and air 8, water and air 11, steam and air 14, water and water 340 to 400, steam and water 1050, milk and milk between thin plates 5000 "
            "watts for each square metre and kelvin.")
def views(c):
    page(c, FULL, 2.7)
    at = lambda v: ladder(4.7, 12.4, 1, 10000, v)                   # noqa: E731
    for k, w in ((1, "1"), (10, "10"), (100, "100"), (1000, "1000"), (10000, "10,000")):
        c.segment((at(k), 1.45), (at(k), 6.3), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(c, at(k), 1.1, w)
    words(c, 8.5, 0.4, "U in W/(m² K), in powers of ten")
    for i, (name, lo, hi, ink) in enumerate(ROWS):
        y = 1.95 + 0.77 * i
        rect(c, at(1), y - 0.24, at(hi), y + 0.24, colour=ink, fill=ink, k=0.6, width=0.8)
        words(c, 4.5, y, name, pos="left")
        text = f"{lo:.0f} to {hi:.0f}" if lo != hi else f"{hi:.0f}"
        rect(c, at(hi) + 0.1, y - 0.18, at(hi) + 0.2 + 0.2 * len(text), y + 0.18, colour=None, fill="#FFFFFF", k=0.0, width=0, layer=FILL)
        words(c, at(hi) + 0.12, y, text, pos="right")
