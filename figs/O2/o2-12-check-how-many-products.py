"""O2, Chapter 12, fig:amn-check-many. Three partners with nitrogen and the same haloalkane."""

from _o2_12 import PAIR, dots, mole, page, tag, way, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-12-check-how-many-products", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows with letters. In each row a partner with nitrogen, a plus, 1-bromobutane and an arrow to a question mark. A: ammonia. B: dibutylamine. C: tributylamine.")
def many(c):
    page(c, FULL, H)
    for k, (y, record) in enumerate(((5.75, None), (3.95, "dibutylamine"), (1.6, "tributylamine"))):
        tag(c, 0.4, y, "ABC"[k])
        if record:
            mole(c, record, 3.3, y, 0.5, pairs=(5,), color="ink")
        else:
            words(c, 3.3, y, r"$\mathrm{NH_3}$")
            dots(c, (3.17, y), (3.17, 0), 0.31)
        words(c, 6.1, y, r"$+$")
        mole(c, "1-bromobutane", 8.2, y, 0.55, color="ink")
        way(c, 10.6, y, 1.4)
        words(c, 12.6, y, "?", PAIR)
