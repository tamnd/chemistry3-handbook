"""O3, Chapter 6: check faster or slower."""

from _o3_06 import IN, OUT, PASS, ball, dots, frame, page, words

from chb.figlib import FULL, figure


@figure("o3-06-check-faster-or-slower", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Four numbered steps, each with the start and the pass. Step 1: two neutral molecules join. Step 2: one molecule parts into two neutral ones. Step 3: one neutral molecule parts, and a plus and a minus grow. Step 4: two neutral "
            "molecules join, and a plus and a minus grow.")
def check_faster_or_slower(c):
    page(c, FULL, 2.9)
    for k in range(4):
        x, y = 0.2 + 6.7 * (k % 2), 3.85 - 3.55 * (k // 2)
        frame(c, x, y, x + 6.45, y + 3.25, k=0.97)
        c.circle((x + 0.42, y + 2.83), 0.25, fill="white", color=PASS, width=1.1)
        c.text((x + 0.42, y + 2.83), str(k + 1), gap=0)
        join, charge = k in (0, 3), k in (2, 3)
        c.arrow((x + 2.95, y + 1.65), (x + 3.6, y + 1.65), color="ink", width=1.1)
        for m, d in ((x + 1.55, 0.72 if join else 0.3), (x + 4.95, 0.42 if join else 0.55)):
            if m < x + 3 and not join:
                c.segment((m - d, y + 1.65), (m + d, y + 1.65), color="ink", width=2.0)
            ball(c, m - d, y + 1.65, IN, "", 0.3 if join or m > x + 3 else 0.28, 0.4)
            ball(c, m + d, y + 1.65, OUT, "", 0.3 if join or m > x + 3 else 0.28, 0.4)
            if m > x + 3:
                dots(c, (m - d + 0.27, y + 1.65), (m + d - 0.27, y + 1.65), "ink", 3, 0.03)
                if charge:
                    words(c, m - d, y + 2.25, "$\\delta+$", IN)
                    words(c, m + d, y + 2.25, "$\\delta-$", OUT)
        words(c, x + 1.55, y + 0.4, "start", "mutedtext")
        words(c, x + 4.95, y + 0.4, "pass", "mutedtext")
