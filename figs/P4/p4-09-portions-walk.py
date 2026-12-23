"""P4, Chapter 9, fig:alo-portions-walk. Ten portions walk among five springs. In each step two springs are drawn, and a portion goes from the first to the second if it has one."""

from _p4_09 import COOL, FULL, HOT, INK, SMALL, card, numbers, page, text, tint

from chb.figlib import figure

H = 2.7
SHOW = (0, 2, 5, 10, 20)


def walk(seed, start=(1, 1, 5, 2, 1), need=5):
    """The states of the walk until the first spring has five. All ways to spread the portions come equally often in the long run."""
    u, s, out = numbers(seed), list(start), [tuple(start)]
    for _ in range(20):
        next(u)
    while s[0] < need:
        i, j = int(5 * next(u)), int(5 * next(u))
        if i != j and s[i]:
            s[i], s[j] = s[i] - 1, s[j] + 1
        out.append(tuple(s))
    return out


WAY = walk(56)


@figure("p4-09-portions-walk", size=(FULL, H), kind="particles",
        alt="Six small pictures, each with five springs as columns and ten portions as discs on them. The marked spring on the left has fewer than five discs in the first five pictures and five in the last one, where it "
            "reaches the dashed line.")
def portions(c):
    page(c, FULL, H)
    moments = [*SHOW, len(WAY) - 1]
    assert len(WAY) - 1 > SHOW[-1] and all(sum(WAY[i]) == 10 for i in moments)
    w, y0, d = 2.13, 1.35, 0.52
    for n, i in enumerate(moments):
        x0 = 0.32 + n * w
        last = n == 5
        card(c, x0, 0.75, x0 + w - 0.12, 5.6, color=HOT if last else "muted", fill=tint(HOT, 0.93) if last else "white")
        text(c, x0 + w / 2 - 0.06, 5.2, "start" if i == 0 else f"step {i}", HOT if last else INK, size=SMALL)
        c.segment((x0 + 0.08, y0 + 5 * d + 0.02), (x0 + 0.52, y0 + 5 * d + 0.02), color=HOT, width=1.0, dash="dashed")
        for k, m in enumerate(WAY[i]):
            x = x0 + 0.3 + k * 0.355
            c.segment((x - 0.14, y0), (x + 0.14, y0), color=HOT if k == 0 else INK, width=1.6)
            for j in range(m):
                c.circle((x, y0 + (j + 0.5) * d), 0.15, n=36, color=HOT if k == 0 else COOL, fill=tint(HOT if k == 0 else COOL, 0.45), width=0.8)
    text(c, 6.7, 6.3, "red: the marked spring, which opens with five portions", HOT, size=SMALL)
