"""O3, Chapter 6: check late or early."""

from _o3_06 import GREY, PASS, frame, page, words

from chb.figlib import FULL, figure


@figure("o3-06-check-late-or-early", size=(FULL, 1.75), aspect="auto", kind="energy-profile",
        alt="Three pictures with the level of the start and the level of the end, and a question mark between them. In A the end is higher than the start, in B it is at the same height, in C "
            "it is much lower.")
def check_late_or_early(c):
    page(c, FULL, 1.75)
    for k, (name, up) in enumerate((("A", 1.0), ("B", 0.0), ("C", -1.0))):
        x = 0.3 + 4.4 * k
        frame(c, x, 0.2, x + 4.1, 4.2, k=0.97)
        words(c, x + 0.35, 3.85, "\\textbf{" + name + "}")
        c.segment((x + 0.35, 1.9), (x + 1.25, 1.9), color="ink", width=2.0)
        c.segment((x + 2.85, 1.9 + up), (x + 3.75, 1.9 + up), color="ink", width=2.0)
        c.path([(x + 1.25, 1.9), (x + 1.55, 2.35)], color=GREY, width=1.0, dash="dashed")
        c.path([(x + 2.85, 1.9 + up), (x + 2.55, 2.35 + 0.7 * max(up, 0))], color=GREY, width=1.0, dash="dashed")
        frame(c, x + 1.5, 2.15, x + 2.6, 3.65, PASS, 0.88)
        words(c, x + 2.05, 2.9, "?", PASS)
        words(c, x + 0.8, 1.55, "start", "mutedtext")
        words(c, x + 3.3, 1.55 + up, "end", "mutedtext")
