"""O2, Chapter 10, fig:dir-error-meta. The wrong picture with one hill that has gone down, and the right one with three that have gone up."""

from _o2 import cross, hook, page
from _o2_10 import GREY, OUT, say, smooth

from chb.figlib import FULL, figure

H = 2.7
PASS = 3.5


@figure("o2-10-error-meta-is-attracted", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two fields with three hills for ortho, meta and para and a dashed line for the pass of benzene. Left, with a cross: only the hill of meta has gone down under the line. Right, with a hook: all three hills stand over the line, and meta is the lowest of them.")
def error(c):
    page(c, FULL, H)
    for x0, tops, words, good in ((0.3, (PASS, PASS - 1.0, PASS), r"``The ester attracts it to \textit{meta}.''", False), (7.0, (PASS + 1.4, PASS + 0.65, PASS + 1.5), r"``\textit{Meta} is the least bad.''", True)):
        say(c, x0 + 3.2, 6.35, words)
        (hook if good else cross)(c, x0 + 0.1, 6.35)
        for k, name in enumerate(("ortho", "meta", "para")):
            x = x0 + 0.1 + 2.0 * k
            c.curve(smooth([(x, 1.2), (x + 0.15, 1.2), (x + 0.95, tops[k]), (x + 1.65, tops[k] - 0.8), (x + 1.8, tops[k] - 0.8)]), color=OUT if tops[k] != PASS else GREY, width=1.6)
            say(c, x + 0.95, 0.4, r"\textit{" + name + "}")
            if tops[k] != PASS:
                c.path([(x + 1.35, PASS), (x + 1.35, tops[k] + 0.05)], color="ink", width=1.2, arrow="->")
        c.segment((x0, PASS), (x0 + 6.1, PASS), color="ink", width=0.9, dash="dashed")
    say(c, 0.35, 5.3, "dashed: a place of benzene", pos="right", colour=GREY)
    c.segment((6.65, 0.3), (6.65, 6.6), color="light", width=0.8)
