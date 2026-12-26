"""O2, Chapter 7, fig:ald-beside. The aldol of ethanal and the Claisen condensation of ethyl acetate, frame under frame."""

from _o2_07 import ET, ETS, FULL, GIVE, TAKE, figure, move, page, panel, piece, say, step

H = 3.55
A, B = step("two-ethanal-aldol-in-base"), step("ethyl-ethanoate-claisen")


@figure("o2-07-aldol-beside-claisen", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows of three fields. Upper row, aldol: a base takes a proton, the enolate attacks the C=O of an aldehyde, and O minus takes a proton from water, so an OH stays. "
            "Lower row, Claisen: a base takes a proton, the enolate attacks the C=O of an ester, and the pair of O minus comes down while OEt leaves, so a C=O stays. The first two fields of both rows have the same moves, H and E.")
def beside(c):
    page(c, FULL, H)
    wide, tall = 4.47, 3.95
    for j, (way, name, end) in enumerate(((A, "Aldol", "an OH stays"), (B, "Claisen", "a C=O stays"))):
        y1 = 2.54 * H - 0.05 - (tall + 0.55) * j
        say(c, 0.1, y1 - 0.2, r"\textbf{" + name + "}", "ink", "right")
        for k in range(3):
            x0 = 0.05 + wide * k
            b = (x0, y1 - 0.45 - tall, x0 + wide - 0.12, y1 - 0.45)
            panel(c, *b)
            shade = [(GIVE, 4, 5)] + ([(TAKE, 8, 9)] if k else [])
            piece(c, way, k + 1, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.1, change=ET, names=ETS, shade=shade, new=[(9, 4)] if k > 1 else (),
                  bond=(0.74, 0.7, 0.74)[k] if j == 0 else (0.68, 0.6, 0.66)[k], letters=() if j else (5, 9) if k == 1 else (5,), r=0.23)
            if k < 2 or j:
                move(c, "HEL"[k], b[2] - 0.35, b[3] - 0.35)
            say(c, (b[0] + b[2]) / 2, b[1] + 0.25, ("a proton goes", "the enolate attacks", end)[k], "mutedtext")
