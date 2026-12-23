"""S13, Chapter 6, fig:tea-three-questions. The three questions that decide how hard an electron is held."""

from _s13 import ELECTRON, electron, page
from _s13_06 import core

from chb.figlib import FULL, figure

ASK = (("1", "How large is the plus", "of the nucleus?", "larger: a higher price"), ("2", "How far away", "is the electron?", "farther: a lower price"),
       ("3", "How many electrons", "stand between?", "more: a lower price"))


@figure("s13-06-three-questions", size=(FULL, 2.7), kind="drawing",
        alt="Three columns with one question each. First, how large is the plus of the nucleus: a nucleus with 3 plus holds an "
            "electron with a short arrow, and one with 11 plus with a long arrow; a larger plus gives a higher price. Second, how "
            "far away is the electron: a near one has a long arrow and a far one a short arrow; farther gives a lower price. Third, "
            "how many electrons stand between: with none between the arrow is long, with four between it is short; more between "
            "gives a lower price.")
def ask(c):
    page(c, FULL, 2.7)
    for k, (n, a, b, end) in enumerate(ASK):
        x = 0.25 + 4.45 * k
        if k:
            c.segment((x - 0.2, 0.3), (x - 0.2, 6.6), color="light", width=0.8)
        c.circle((x + 0.35, 6.2), 0.27, color="ink", width=0.9)
        c.label((x + 0.35, 6.2), n, pos="center", size="footnotesize", tick=True)
        c.text((x + 0.75, 6.2), a, pos="right", gap=0)
        c.text((x + 0.75, 5.72), b, pos="right", gap=0)
        for y, strong in ((4.3, False), (2.2, True)):
            z = (11 if strong else 3) if k == 0 else 11
            far = 3.4 if k != 1 else (1.75 if strong else 3.6)
            pull = 1.7 if strong else 0.6
            if k == 1 and strong:
                pull = 0.75
            if k == 1 and not strong:
                pull = 0.3
            core(c, x + 0.55, y, z)
            electron(c, x + far, y, 0.15)
            c.arrow((x + far - 0.2, y), (x + far - 0.2 - pull, y), color=ELECTRON, width=2.0)
            if k == 2 and not strong:
                for u, v in ((1.35, 0.55), (1.6, 0.18), (1.6, -0.2), (1.35, -0.55)):
                    electron(c, x + u, y + v, 0.11)
        c.text((x + 2.05, 0.75), end, pos="center")
