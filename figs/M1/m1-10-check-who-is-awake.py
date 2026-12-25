"""M1, Chapter 10: check who is awake."""

from _m1_10 import page, panel, strand

from chb.figlib import FULL, figure


H = 2.45


@figure("m1-10-check-who-is-awake", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three crowds of twelve chains. P: two chains with bright ends, ten with caps. Q: nine with bright ends, three with caps. R: six with black ends, five with caps and one with a bright end.")
def who(c):
    page(c, FULL, H)
    kinds = {"P": "ccccoccccocc", "Q": "ooocoooccooo", "R": "dcdcddocdcdc"}
    assert [kinds[k].count("o") for k in "PQR"] == [2, 9, 1] and kinds["R"].count("d") == 6
    for k, (name, ends) in enumerate(kinds.items()):
        x0 = 0.2 + 4.45 * k
        c.label((x0 + 2.1, 5.85), name, pos="center", gap=0)
        panel(c, x0, 0.3, x0 + 4.15, 5.4)
        for j, e in enumerate(ends):
            strand(c, x0 + 0.25 + 2.0 * (j % 2), 0.72 + 0.84 * (j // 2), 5, {"c": "cap", "o": "one", "d": "dead"}[e], start=False, step=0.25)
