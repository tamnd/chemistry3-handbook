"""P3, Chapter 3, fig:tab-body. From the heat of burning to the energy for the body, one gram each."""

from _p3_03 import GREY, HEAT, STOCK, STRUT, WORK, page, rect, tint, words

from chb.figlib import FULL, figure

ROWS = (("protein", 5.65, 1.25, 0.92, 4.00), ("fat", 9.40, 0.0, 0.95, 8.90), ("carbohydrate", 4.15, 0.0, 0.97, 4.00))


@figure("p3-03-body-as-slow-fire", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table for one gram in kilocalories. Protein: 5.65 in the vessel, 1.25 leaves as urea, 92 percent taken up, 4.00 for the body. Fat: 9.40, nothing, 95 percent, "
            "8.90. Carbohydrate: 4.15, nothing, 97 percent, 4.00.")
def body(c):
    page(c, FULL, 2.1)
    x = (0.3, 4.6, 7.0, 9.4, 12.0)
    for q, a, b in zip(x, ("one gram", "in the steel", "out with", "share that", "for the"), ("", "vessel", "the urine", "is taken up", "body")):
        pos = "right" if q < 1 else "center"
        words(c, q, 4.9, a, STOCK, pos=pos)
        if b:
            words(c, q, 4.45, b, STOCK, pos=pos)
    c.segment((0.1, 4.1), (13.36, 4.1), color="ink", width=1.0)
    for k, (name, gross, out, share, net) in enumerate(ROWS):
        y = 3.55 - 0.95 * k
        assert abs((gross - out) * share - net) < 0.06
        if k == 0:
            rect(c, 0.1, y - 0.47, 13.36, y + 0.47, tint(HEAT, 0.92), None)
        words(c, x[0], y, name, pos="right")
        c.text((x[1], y), STRUT + f"${gross:.2f}$", gap=0)
        c.text((x[2], y), STRUT + (f"$-{out:.2f}$" if out else "none"), gap=0, color=HEAT if out else GREY)
        c.text((x[3], y), STRUT + rf"{100 * share:.0f} \%", gap=0)
        c.text((x[4], y), STRUT + f"${net:.2f}$", gap=0, color=WORK)
    c.segment((0.1, 1.1), (13.36, 1.1), color="ink", width=0.8)
    words(c, 13.3, 0.6, "in kcal for one gram", GREY, pos="left")
