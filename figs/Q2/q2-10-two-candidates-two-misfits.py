"""Q2, Chapter 10, fig:irn-two-misfits. The heap of the known molecules with the misfits of three candidates."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, MARK, carbon, heap, page, shift_line, words

from chb.figlib import figure


@figure("q2-10-two-candidates-two-misfits", size=(FULL, 2.8), kind="graph",
        alt="The heap of thirteen blocks in grey. Over it three rows with two dots each, the misfits of three candidates for the lines 58.28 and 18.41. The dots of "
            "ethanol lie over the heap, and each of the others has a dot far outside.")
def fig(c):
    page(c, FULL, 2.8)
    a, b = shift_line()
    lines_ = (58.28, 18.41)
    got = []
    for name, m in (("ethanol", "ethanol-anti"), ("propane", "propane"), ("dimethyl ether", "dimethyl-ether")):
        s = sorted((a - b * v for v in carbon(m).values()), reverse=True)
        got.append((name, [d - v for d, v in zip(lines_, s * (2 // len(s)))]))
    wide = max(abs(v) for _, r in got for v in r)
    f = heap(c, 1.35, 0.36, wide=wide, names=False)
    for i, (name, r) in enumerate(got):
        y = 6.3 - 0.95 * i
        c.segment((f(-f.xr[1], 0)[0], y), (f(f.xr[1], 0)[0], y), color=GREY, width=0.3)
        words(c, 0.3, y + 0.32, name, pos="right", color=(HYBRID, EXACT, EXACT)[i])
        for v in r:
            c.circle((f(v, 0)[0], y), 0.11, color=(HYBRID, EXACT, EXACT)[i], width=0.8, fill=(HYBRID, EXACT, EXACT)[i], layer=MARK)
