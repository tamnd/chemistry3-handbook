"""T4, Chapter 7: the account of one tonne of chlorine."""

from _t4_07 import GONE, MASS, page, tonne, words

from chb.figlib import FULL, figure

H = 1.9


@figure("t4-07-one-tonne-of-chlorine", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A box with the title one tonne of chlorine. In: salt 1.648 t, water 0.508 t. Out with it: caustic soda 1.128 t, hydrogen 0.028 t. And electricity in: at least 1656 kilowatt-hours. Computed.")
def f(c):
    page(c, FULL, H)
    tonne(c, 6.73, 4.65, "chlorine", goes_in=[("salt", "1.648 t"), ("water", "0.508 t"), ("electricity", "at least 1656 kWh")], out=[("caustic soda", "1.128 t"), ("hydrogen", "0.028 t")],
          source="computed from the equation", w=6.6, row=0.55)
    words(c, 1.6, 3.45, ["salt and water", "for 1 t of", "chlorine"], colour=MASS)
    words(c, 11.9, 2.15, ["co-products:", "wanted, too"], colour=GONE)
