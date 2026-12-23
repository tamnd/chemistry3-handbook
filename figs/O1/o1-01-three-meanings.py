"""O1, Chapter 1, fig:car-meanings. The word "organic" on a food package, in a book of 1810 and in this book, and urea in each of them."""

from _o1_01 import CENTRE, GREY, IN, OUT, RIGHT, STRUT, WRONG, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"
X = (4.65, 8.1, 11.55)
NO = "not organic"


def book(c, x, y, w, h, colour, words):
    c.polygon([(x - w / 2 + 0.12, y - 0.1), (x + w / 2 + 0.1, y - 0.1), (x + w / 2 + 0.1, y + h - 0.12), (x - w / 2 + 0.12, y + h - 0.12)], fill="#F8F5EA", color="ink", width=0.8)
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.06, fill=colour, color="ink", width=1.0)
    c.segment((x - w / 2 + 0.2, y), (x - w / 2 + 0.2, y + h), color="white", width=0.8)
    for k, t in enumerate(words):
        c.text((x + 0.1, y + h / 2 + 0.24 * (len(words) - 1) - 0.48 * k), STRUT + t, color="white")


@figure("o1-01-three-meanings", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A food package, an old book of 1810 and this book, each with its question. The package asks: how was it farmed? Urea from an animal can pass, urea from a factory "
            "does not. The book of 1810 asks: does it come from a body? Urea from an animal passes, urea from a factory does not. This book asks: does it have carbon? Both pass.")
def meanings(c):
    page(c, FULL, 2.55)
    x = X[0]
    c.polygon([(x - 1.05, 4.2), (x + 1.05, 4.2), (x + 1.05, 5.85), (x - 1.05, 5.85)], fill="#E7D8B5", color="ink", width=1.0)
    c.polygon([(x - 1.05, 5.85), (x - 0.9, 6.15), (x + 0.9, 6.15), (x + 1.05, 5.85)], fill="#CDB98A", color="ink", width=1.0)
    c.polygon([(x, 5.05), (x + 0.3, 5.18), (x + 0.42, 5.6), (x + 0.1, 5.45)], fill="#4D7C0F", color="ink", width=0.6)
    c.polygon([(x, 5.05), (x - 0.3, 5.18), (x - 0.42, 5.6), (x - 0.1, 5.45)], fill="#65A30D", color="ink", width=0.6)
    c.text((x, 4.62), STRUT + "organic oats")
    book(c, X[1], 4.25, 2.3, 1.95, "#6B4423", ("Chemistry", "1810"))
    book(c, X[2], 4.25, 2.3, 1.95, CENTRE, ("Organic", "Chemistry I"))
    for u, a, b in zip(X, ("How was it", "Does it come", "Does it have"), ("farmed?", "from a body?", "carbon?"), strict=True):
        c.text((u, 3.6), STRUT + a, color=OUT)
        c.text((u, 3.15), STRUT + b, color=OUT)
    for y, where, answers in ((1.95, "an animal", ("can be organic", "organic", "organic")), (0.75, "a factory", (NO, NO, "organic"))):
        c.segment((0.1, y + 0.6), (13.36, y + 0.6), color="light", width=0.8)
        c.text((0.15, y + 0.2), STRUT + "urea from", pos="right", gap=0)
        c.text((0.15, y - 0.25), STRUT + where, pos="right", gap=0, color=IN)
        for u, good in zip(X, answers, strict=True):
            yes = good != NO
            c.rounded_rect(u - 1.2, y - 0.3, u + 1.2, y + 0.3, 0.14, fill=tint(RIGHT if yes else WRONG, 0.9), color=RIGHT if yes else WRONG, width=0.9)
            c.text((u, y), STRUT + good, color=RIGHT if yes else WRONG)
    assert GREY
