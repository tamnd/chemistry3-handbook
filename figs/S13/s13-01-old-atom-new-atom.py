"""S13, Chapter 1, fig:ray-old-new. The atom as a full ball, and the atom with electrons and an open question."""

from _s13_01 import WIDE, electron, figure, page, tint


@figure("s13-01-old-atom-new-atom", size=(WIDE, 1.75), kind="drawing",
        alt="Left: a full grey ball, named before 1897. Right: a circle with a dashed line that holds three electrons and a large question "
            "mark, named after 1897. An arrow goes from left to right.")
def oldnew(c):
    page(c, WIDE, 1.75)
    c.circle((2.6, 2.6), 1.45, color="ink", width=1.0, fill=tint("ink", 0.6))
    c.arrow((4.6, 2.6), (6.1, 2.6), color="ink", width=1.2)
    c.circle((8.1, 2.6), 1.45, color="ink", width=1.0, dash="dashed", fill="white")
    for x, y in ((-0.75, 0.6), (0.85, 0.35), (-0.3, -0.95)):
        electron(c, 8.1 + x, 2.6 + y, 0.2)
    c.label((8.15, 2.55), r"\mathbf{?}", pos="center", size="Huge")
    c.text((2.6, 0.95), "before 1897", pos="below", gap=2)
    c.text((8.1, 0.95), "after 1897", pos="below", gap=2)
