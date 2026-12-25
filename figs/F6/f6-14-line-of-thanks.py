"""F6, Chapter 14, fig:wim-line. Who did which task for penicillin in Oxford. The moving figure is interactive/line-of-thanks."""

from _f6_14 import FULL, GREY, HANDS, SOFT, dot, figure, page, say

WORDS = (["find the", "mould"], ["lead"], ["get it", "out"], ["make", "vessels"], ["watch", "at night"], ["animal", "tests"], ["treat", "patients"], ["grow the", "mould"], ["burn", "pots"])


@figure("f6-14-line-of-thanks", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A table with eight people or groups and nine tasks. Fleming found the mould, Florey led the group, Chain got the substance out, Heatley did this too and made the vessels and watched at night, Jennings tested on animals, Mary Ethel Florey treated patients, six women grew the mould, potters without a name burnt the pots.")
def line(c):
    page(c, FULL, 2.1)
    at = lambda k: 3.6 + 1.16 * k
    for k, w in enumerate(WORDS):
        say(c, at(k), 4.55 + 0.42 * (len(w) - 1), w, color=GREY)
        c.segment((at(k), 0.3), (at(k), 4.3), color="#E5E7EB", width=0.6)
    for j, (name, tasks) in enumerate(HANDS):
        y = 4.0 - 0.5 * j
        c.segment((0.1, y - 0.25), (13.4, y - 0.25), color=SOFT, width=0.6)
        say(c, 0.2, y, name, pos="right", color=GREY if j == 7 else "ink")
        for t in tasks:
            if j == 7:
                c.circle((at(t), y), 0.13, color=GREY, fill="white", width=1.2, dash="dashed")
            else:
                dot(c, at(t), y, r=0.13)


