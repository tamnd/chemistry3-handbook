"""T4, Chapter 8: the sulfate way as an account for one tonne of pigment"""

from _t4_08 import ACID_INK, band, GREY, IRON_INK, MASS, page, panel, says, TITAN_INK, WHITE, words

from chb.figlib import FULL, figure

H = 2.9


@figure("t4-08-sulfate-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Bands whose widths are masses. In from the left: 1.90 tonnes of ilmenite, 2.46 of sulfuric acid and 1.35 of water. Out to the right: 1.00 tonne of white pigment on top, 3.48 tonnes of green iron salt, and 1.23 tonnes of thin acid.")
def f(c):
    page(c, FULL, H)
    s = 0.62
    goes_in = (("ilmenite", WHITE["ilmenite"], TITAN_INK, 6.05), ("sulfuric acid", WHITE["sulfuric acid"], ACID_INK, 4.2), ("water", WHITE["water"], MASS, 2.4))
    out = (("titanium white", 1.0, TITAN_INK, 6.1), ("green iron salt", WHITE["iron salt"], IRON_INK, 4.25), ("thin acid", WHITE["thin acid"], ACID_INK, 2.2))
    total = sum(m for _, m, _, _ in goes_in)
    assert abs(total - sum(m for _, m, _, _ in out)) < 0.01
    low, high = 4.2 - s * total / 2, 4.2 + s * total / 2
    panel(c, 5.6, low - 0.15, 7.6, high + 0.15, GREY)
    words(c, 6.6, 4.2, ["iron and", "titanium", "are parted"])
    y = high
    for name, much, ink, at in goes_in:
        y -= s * much / 2
        band(c, (3.1, at), (5.6, y), s * much, ink)
        y -= s * much / 2
        words(c, 2.95, at, [name, f"{much:.2f} t"], pos="left", colour=ink)
    y = high
    for name, much, ink, at in out:
        y -= s * much / 2
        band(c, (7.6, y), (10.1, at), s * much, ink)
        y -= s * much / 2
        words(c, 10.25, at, [name, f"{much:.2f} t"], pos="right", colour=ink)
    words(c, 10.25, 1.35, "4.7 t of rest for 1 t of white", pos="left", colour=GREY)
    says(c, 13.3, 0.4, "computed for pure ilmenite")
