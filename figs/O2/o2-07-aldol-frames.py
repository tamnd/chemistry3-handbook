"""O2, Chapter 7, fig:ald-frames. The aldol of ethanal in base, step by step. The still twin of interactive/aldol-frame-slider."""

from _o2_07 import FULL, GIVE, TAKE, fields, figure, move, page, piece, say, scene, step

H = 3.3
M = step("two-ethanal-aldol-in-base")
WORDS = ["the base takes a proton", "the enolate attacks", "water gives a proton", "the aldol, and the base is back"]


@figure("o2-07-aldol-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. 1: hydroxide takes a proton from the alpha carbon of an orange ethanal, and the C-H pair goes to a C=C bond. 2: the pair comes back from O minus, and the C=C pair of the orange enolate reaches the C=O carbon of a blue ethanal; "
            "the pair of that C=O goes to oxygen. 3: a thick new bond joins blue and orange, and O minus takes a proton from water. 4: 3-hydroxybutanal, two blue carbon atoms and two orange ones, and hydroxide.")
def frames(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 2, 2)):
        scene(c, b, k + 1, WORDS[k])
        x, y = (b[0] + b[2]) / 2 + 0.1, (b[1] + b[3]) / 2 + 0.25
        shade = [(GIVE, 4, 5)] + ([(TAKE, 8, 9)] if k else [])
        _, at = piece(c, M, k + 1, x, y, shade=shade, new=[(9, 4)] if k > 1 else (), bond=0.95, letters=(5, 9) if k == 1 else (5,))
        if k == 1:
            say(c, at(8)[0] + 0.5, at(8)[1] - 0.5, "taker", TAKE)
            say(c, at(4)[0] + 0.4, at(4)[1] - 0.5, "giver", GIVE)
        if k < 2:
            move(c, "HE"[k], b[2] - 0.4, b[3] - 0.4)
