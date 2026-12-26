"""O2, Chapter 7, fig:ald-claisen-frames. Two molecules of ethyl acetate and ethoxide: the moves H, E, L and H."""

from _o2_07 import FULL, GIVE, TAKE, fields, figure, move, page, piece, say, scene, step

H = 3.45
M, LAST = step("ethyl-ethanoate-claisen"), step("oxo-ester-gives-its-proton")
WORDS = ["ethoxide takes a proton", "the enolate attacks the other ester", "ethoxide leaves", "the last proton goes"]


@figure("o2-07-claisen-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. 1: ethoxide takes a proton from the alpha carbon of an orange ethyl acetate. 2: the enolate attacks the C=O carbon of a blue ethyl acetate. 3: the blue carbon atom has four single bonds and an O minus; the pair comes back down and ethoxide leaves. "
            "4: ethyl 3-oxobutanoate with an H atom between its two C=O groups; ethoxide takes this proton. The new bond is thick.")
def frames(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 2, 2)):
        scene(c, b, k + 1, WORDS[k])
        way, n = (M, k + 1) if k < 3 else (LAST, 1)
        shade = [(GIVE, 4, 5)] + ([(TAKE, 8, 9)] if k else [])
        _, at = piece(c, way, n, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.2, shade=shade, new=[(9, 4)] if k > 1 else (), bond=0.72 if k == 1 else 0.82, r=0.24)
        if k == 1:
            say(c, at(8)[0] - 0.35, at(8)[1], "taker", TAKE, "left")
            say(c, at(4)[0] + 0.3, at(4)[1] - 0.5, "giver", GIVE)
        move(c, "HELH"[k], b[2] - 0.4, b[3] - 0.4)
