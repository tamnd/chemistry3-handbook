"""F4, Chapter 7, fig:arr-problem-frames. Four frames of one step in a wrong order: ammonium gives a proton to hydroxide."""

from _f4_arrows import PT
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 2.05
NH, OH, MEET, FAR, LONE = 101, 97, 260, 350, 28      # pm; the distances of the two molecules are choices for the drawing
ORDER = (("A", 1.5), ("B", 3), ("C", 0), ("D", 1))   # the frame and its moment, from 0 to 3
assert [f for f, t in sorted(ORDER, key=lambda p: p[1])] == ["C", "D", "A", "B"]


def places(t):
    if t <= 1:
        return NH, FAR - (FAR - MEET) * t
    if t <= 2:
        return NH + (MEET - NH - OH) * (t - 1), MEET
    d = MEET + (FAR - MEET) * (t - 2)
    return d - OH, d


@figure("f4-07-problem-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames with the letters A to D, each with the group H3N on the left, a hydrogen atom and the group OH on the right. A: "
            "the hydrogen atom is in the middle, with a pair on each side. B: it sits at oxygen, far from nitrogen, which has a lone pair. "
            "C: it sits at nitrogen, and oxygen is far away with a lone pair. D: it sits at nitrogen, and oxygen is near.")
def problem_frames(c):
    page(c, FULL, H)
    k = 0.0098
    c.segment((6.73, 0.2), (6.73, 5.0), color="light", width=0.8)
    c.segment((0.2, 2.6), (13.2, 2.6), color="light", width=0.8)
    for i, (name, t) in enumerate(ORDER):
        x0, y = 1.75 + 6.73 * (i % 2), 3.8 - 2.6 * (i // 2)
        h, d = places(t)
        u = min(1.0, max(0.0, t - 1))
        c.text((0.3 + 6.73 * (i % 2), y + 0.95), name, pos="center", color="muted")
        molecules._letters(c, (x0, y), "N", 3, "left")
        molecules._letters(c, (x0 + k * h, y), "H")
        molecules._letters(c, (x0 + k * d, y), "O", 1, "right")
        for s in (0.3, -0.3):
            for e in (2 * PT, -2 * PT):
                c.point((x0 + k * d + e, y + s), color="ink", r=0.85)
        for p in (NH / 2 + u * (LONE - NH / 2), d - LONE + u * (LONE - OH / 2)):
            for e in (2 * PT, -2 * PT):
                c.point((x0 + k * p, y + e), color="accent", r=1.35)
