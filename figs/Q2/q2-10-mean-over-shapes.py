"""Q2, Chapter 10, fig:irn-shapes-mean. The two carbon shifts of ethanol for every share of the gauche shape."""

from _q2_10 import EXACT, FULL, HYBRID, MAIN, MARK, SMALL, carbon, computed, graph, np, page, rows, tms, words

from chb.figlib import figure


@figure("q2-10-mean-over-shapes", size=(FULL, 3.0), kind="graph",
        alt="Two graphs side by side with the share of gauche from 0 to 100 per cent across. In each a straight line goes from the shift of the anti shape to that of "
            "the gauche shape, for the CH3 carbon atom left and for the CH2 carbon atom right. A dot marks the share at 298 K.")
def fig(c):
    page(c, FULL, 3.0)
    ref = tms()
    anti, side = carbon("ethanol-anti"), carbon("ethanol-gauche")
    gap = {r["structure"]: float(r["energy_Eh"]) for r in rows("Q2/spectra-5/extract/energies.csv") if (r["method"], r["set"]) == MAIN}
    more = 2 * np.exp(-(gap["ethanol-gauche"] - gap["ethanol-anti"]) * 2625.4996 / 2.4790)
    share = 100 * more / (1 + more)
    for x0, k, name in ((1.5, "CH3", "CH$_3$: shift / ppm"), (8.3, "CH2", "CH$_2$: shift / ppm")):
        p, q = ref - anti[k], ref - side[k]
        mid = round((p + q) / 2)
        half = max(3, int(abs(p - q) / 2 + 1.5))
        f = graph(c, (x0, 1.35, x0 + 4.7, 6.4), (0, 100), (mid - half, mid + half), (0, 50, 100), range(mid - half, mid + half + 1, 1 if half < 4 else 2),
                  "share of gauche / \\%", name, low=0.85)
        c.segment(f(0, p), f(100, q), color=HYBRID, width=1.6)
        computed(c, [f(0, p), f(100, q)], color=HYBRID)
        v = p + (q - p) * share / 100
        c.segment(f(share, mid - half), f(share, v), color=EXACT, width=0.8, dash="dashed")
        c.circle(f(share, v), 0.1, color=EXACT, width=0.8, fill=EXACT, layer=MARK)
        words(c, f(0, p)[0] + 0.15, f(0, p)[1] + (0.35 if p > q else -0.35), "anti", pos="right", color=HYBRID, size=SMALL)
        words(c, f(100, q)[0] - 0.12, f(100, q)[1] + (-0.35 if p > q else 0.35), "gauche", pos="left", color=HYBRID, size=SMALL)
