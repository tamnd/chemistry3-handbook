"""O1, Chapter 11, fig:cjg-crossing. From the cation over the lower hill to the higher valley, or over the higher hill to the lower one."""

from _o1_11 import FAR, NEAR, page, two_hills, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o1-11-cross-over-profile", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A valley high in the middle, the cation. To the left the way goes over a lower hill into a higher valley, the near product. To the right "
            "it goes over a higher hill into a lower valley, the far product. The drawing is not to scale.")
def crossing(c):
    page(c, FULL, H)
    at = two_hills(c, 6.73, 1.1, (0.30, 0.83, 0.62, 0.95, 0.08), ("near product", "", "cation and bromide", "", "far product"), wide=1.5, high=5.3)
    a, b = at(1), at(3)
    c.segment((a[0] - 0.3, a[1]), (b[0] + 0.3, a[1]), color="muted", width=0.7, dash="dashed")
    c.path([(b[0], a[1]), (b[0], b[1])], color="ink", width=1.0, arrow="->")
    words(c, b[0] + 0.7, b[1] + 0.25, "a hill 2.0 kJ/mol higher", FAR)
    words(c, a[0], a[1] + 0.35, "the lower hill", NEAR)
    p, q = at(0), at(4)
    c.segment((p[0] + 0.45, p[1]), (q[0] + 0.3, p[1]), color="muted", width=0.7, dash="dashed")
    c.path([(q[0], p[1]), (q[0], q[1])], color="ink", width=1.0, arrow="->")
    words(c, q[0] + 0.12, (p[1] + q[1]) / 2, "4.5 lower", FAR, "right")
    words(c, 0.2, 0.3, "drawn, not to scale", "mutedtext", "right")
