"""F4, Chapter 7, fig:arr-gallery. The eight arrows of the chapter in a table."""

from _f4_arrows import arrow
from _f4_tags import page

from chb.figlib import FULL, figure

H = 3.2
ROWS = [("one-way", "plain arrow", "what is used, what is made", "reacts and gives", "yes"),
        ("both-ways", "balance arrow", "two sides, both there", "is in balance with", "yes"),
        ("resonance", "resonance arrow", "two drawings of one thing", "the truth is between", "no"),
        ("curved", "curved arrow", "a pair, and its new place", "these two move", "yes"),
        ("hook", "fishhook", "one electron, its new place", "this one moves", "yes"),
        ("backward", "backward arrow", "a product, its sources", "could be made from", "no"),
        ("dipole", "dipole arrow", "minus end, plus end", "charge is uneven", "no"),
        ("metal", "donor arrow", "a giver, a metal atom", "gave both electrons", "no")]
XS = (1.75, 4.65, 8.95, 12.35)


@figure("f4-07-arrow-gallery", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table of eight arrows: " + " ".join(f"{n}, between {j}: {w}; does time pass: {t}." for _, n, j, w, t in ROWS))
def arrow_gallery(c):
    page(c, FULL, H)
    top, step = 7.75, 0.88
    for x, words in zip(XS, ("name", "stands between", "says", "time?"), strict=True):
        c.text((x, top), words, pos="right", gap=0, color="muted")
    for i, (kind, name, joins, says, time) in enumerate(ROWS):
        y = top - 0.85 - step * i
        c.segment((0.05, y + step / 2), (2.54 * FULL - 0.05, y + step / 2), color="light", width=0.6)
        arrow(c, kind, (0.2, y), 1.15, "accent", 1.0)
        for x, words in zip(XS, (name, joins, says, time), strict=True):
            c.text((x, y), r"\strut " + words, pos="right", gap=0, color="ink")
