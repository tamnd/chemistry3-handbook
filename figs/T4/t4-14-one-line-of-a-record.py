"""T4, Chapter 14, fig:rtk-one-line-of-a-record. One line of an invented public record, and what each field says and does not say."""

from _t4_14 import BACK, FULL, GREY, MASS, figure, layer, page, rect, says, words

FIELDS = (("where", "Riverside county", ["a county, not", "a house"]), ("year", "2024", ["a sum,", "not a day"]), ("substance", "ammonia", ["a name that one", "can look up"]), ("to the air", "3.1 t", ["not where", "it went"]),
          ("to the water", "0 t", ["zero, or", "too little"]), ("how known", "estimated", ["computed, not", "measured"]))


@figure("t4-14-one-line-of-a-record", size=(FULL, 2.1), kind="drawing",
        alt="One line with six fields: Riverside county, 2024, ammonia, 3.1 tonnes to the air, 0 tonnes to the water, estimated. Below each field stands what it says: a county and not a house, a sum and not a day, a name that one can look up, not where it went, zero or too little, computed and not measured.")
def views(c):
    page(c, FULL, 2.1)
    wide = (2.75, 1.45, 2.3, 2.25, 2.25, 2.35)
    x = 0.12
    for (name, value, what), w in zip(FIELDS, wide, strict=True):
        rect(c, x, 4.0, x + w, 4.6, colour=GREY, fill=MASS, k=0.82, width=0.7, layer=BACK)
        rect(c, x, 3.2, x + w, 4.0, colour=GREY, fill="#FFFFFF", k=0, width=0.7, layer=BACK)
        words(c, x + w / 2, 4.3, name)
        words(c, x + w / 2, 3.6, value, colour=MASS)
        c.segment((x + w / 2, 3.1), (x + w / 2, 2.35), color=GREY, width=0.8)
        words(c, x + w / 2, 1.8, what, colour="mutedtext")
        x += w
    words(c, 0.12, 4.95, "One line of the record", pos="right", gap=0)
    says(c, 13.4, 0.6, "invented")
