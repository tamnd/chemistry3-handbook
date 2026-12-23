"""A2, Chapter 2, fig:mas-opening. Four closed bottles of steel with the same number and no name."""

from _a2_02 import FULL, GREY, STRUT, bottle, figure, page, tint


@figure("a2-02-opening-four-bottles", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Four equal grey steel bottles stand in a row, each held by a chain on the wall. Their valves are closed under caps. "
            "The tag on each bottle has only a question mark. In front of each bottle lies a slip of paper, and on all four slips "
            "is the number 44.")
def opening(c):
    page(c, FULL, 2.9)
    c.polygon([(0, 1.35), (13.46, 1.35), (13.46, 7.36), (0, 7.36)], color=None, fill="#F3F1EC")
    c.polygon([(0, 0), (13.46, 0), (13.46, 1.35), (0, 1.35)], color=None, fill="#DAD5CB")
    c.segment((0, 1.35), (13.46, 1.35), color=GREY, width=0.8)
    c.rounded_rect(0.35, 4.72, 13.11, 5.02, 0.05, color=GREY, width=0.7, fill="#C4B59B")
    for k in range(4):
        x = 1.95 + 3.19 * k
        bottle(c, x, 1.0, 1.5, 5.9)
        for j in range(13):                                                                    # the chain
            u = -0.9 + 0.15 * j
            c.circle((x + u, 4.87 - 0.16 * (1 - (u / 0.9) ** 2)), 0.085, n=20, color="#334155", width=1.0)
        c.segment((x, 4.68), (x, 3.98), color="ink", width=0.6)
        c.rounded_rect(x - 0.42, 3.05, x + 0.42, 3.98, 0.08, color="ink", width=0.8, fill="#FDFBF4")
        c.text((x, 3.5), STRUT + r"\textbf{?}", size="large")
        c.polygon([(x - 0.72, 0.18), (x + 0.6, 0.18), (x + 0.72, 0.86), (x - 0.6, 0.86)], color="ink", width=0.8, fill="white")
        c.text((x, 0.52), STRUT + "44", size="large")
