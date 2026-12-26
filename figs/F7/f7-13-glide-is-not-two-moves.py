"""F7, Chapter 13, fig:wlp-glide-parts. A row of flags with a glide: the push does not fit, the mirror does not fit, both together do."""

from _f7_13 import FLAG, GLIDE, MIRROR, RIGHT, SAME, TURN, WRONG, page, tint

from chb.figlib import FULL, figure


@figure("f7-13-glide-is-not-two-moves", size=(FULL, 2.75), kind="drawing",
        alt="The same strip of flags three times, in grey, with a blue copy. After a push by half a step the copy does not fit. After a mirror on the middle line it does not fit. After both it fits.")
def f(c):
    page(c, FULL, 2.75)
    def strip(y, push, flip, color, fill, width):
        for k in range(-1, 7):
            for up in (1, -1):
                x = 0.7 + 2.0 * k + (1.0 if up < 0 else 0.0) + push
                pts = [(x + 0.85 * u, y + up * flip * (0.16 + 0.95 * v)) for u, v in FLAG]
                if 0.1 < pts[0][0] and pts[1][0] < 9.6:
                    c.path(pts, closed=True, color=color, fill=fill, width=width)
    for k, (push, flip, words, ok) in enumerate(((1.0, 1, "only the push", False), (0.0, -1, "only the mirror", False), (1.0, -1, "both, as one move", True))):
        y = 5.95 - 2.25 * k
        strip(y, 0.0, 1, "muted", tint(SAME, 0.55), 0.6)
        c.segment((0.1, y), (9.7, y), color=MIRROR if k == 1 else GLIDE, width=1.1, dash="dashed" if k == 1 else "dotted")
        strip(y, push, flip, TURN, None, 1.6)
        c.text((11.6, y + 0.25), words, size="small")
        c.text((11.6, y - 0.3), "fits" if ok else "does not fit", size="small", color=RIGHT if ok else WRONG)
