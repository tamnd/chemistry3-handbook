"""F6, Chapter 13, fig:nmt-lab. The home lab: 60 rings loose, in chains of three, in chains of fifteen, and a hand at one ring."""

from _f6_13 import FULL, GREY, INK, MARK, PIECE, WOOD, bold, box, figure, math, page, places, random, say, tint, wander

R = 0.17
TONES = (INK, PIECE, "#0F766E", GREY)              # one colour for each chain, so that one can follow it


def heap(k, x):
    """The middles of the 60 rings of box k, chain by chain. The box begins at x."""
    if k == 0:
        return [[p] for p in places(5, (x + 0.35, 0.95, x + 3.85, 3.05), 60, 0.27)]
    if k == 1:
        out = []
        rng = random.Random(8)
        for u, v in places(11, (x + 0.65, 1.15, x + 3.55, 2.85), 20, 0.38):
            a = rng.uniform(0, math.pi)
            out.append([(u + 0.25 * j * math.cos(a), v + 0.25 * j * math.sin(a) * 0.8) for j in (-1, 0, 1)])
        return out
    return [wander(60 + j, (x + 0.35 + 1.5 * (j % 2), 0.95 + 0.85 * (j // 2), x + 2.35 + 1.5 * (j % 2), 2.15 + 0.85 * (j // 2)), 15, 0.25) for j in range(4)]


def hand(c, x, y):
    """A hand from above whose thumb and finger hold something at (x, y)."""
    skin = tint(WOOD, 0.72)
    for s in (1, -1):
        c.path([(x + s * 0.07, y + 0.02), (x + s * 0.22, y + 0.38), (x + s * 0.17, y + 0.8)], color=GREY, width=8.6)
        c.path([(x + s * 0.07, y + 0.02), (x + s * 0.22, y + 0.38), (x + s * 0.17, y + 0.8)], color=skin, width=6.6)
    c.polygon([(x - 0.36, y + 0.66), (x + 0.36, y + 0.66), (x + 0.42, y + 1.1), (x + 0.27, y + 1.5), (x - 0.27, y + 1.5), (x - 0.42, y + 1.1)], color=GREY, fill=skin, width=1.0)
    c.polygon([(x - 0.34, y + 1.45), (x + 0.34, y + 1.45), (x + 0.38, y + 1.8), (x - 0.38, y + 1.8)], color=GREY, fill="#DCE6F2", width=1.0)


@figure("f6-13-lab-lift-one-link", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Three open boxes with 60 paper rings each. In the first box all rings are loose. In the second they hang together in 20 chains of three, in the third in 4 chains of fifteen. Over each box a hand holds one ring, drawn in violet, at "
            "the top of the heap.")
def lab(c):
    page(c, FULL, 2.5)
    for k, words in enumerate(("60 loose rings", "20 chains of three", "4 chains of fifteen")):
        x = 0.1 + 4.55 * k
        c.path([(x, 3.4), (x, 0.7), (x + 4.2, 0.7), (x + 4.2, 3.4)], color=WOOD, width=2.4)
        heaps = heap(k, x)
        assert sum(map(len, heaps)) == 60
        top = max((p for h in heaps for p in h), key=lambda p: p[1] - 0.25 * abs(p[0] - x - 2.1))
        for i, h in enumerate(heaps):
            for p in h:
                c.circle(p, R, n=28, color=TONES[i % 4] if k else INK, width=1.1)
        c.circle(top, R, n=28, color=MARK, width=2.4)
        hand(c, top[0], top[1] + 0.16)
        say(c, x + 2.1, 0.28, bold(words))
    box(c, 0.1, 5.55, 13.36, 6.25, GREY, "white", 0.8)
    say(c, 6.73, 5.9, "Lift the violet ring. How many come with it? Write your guess before you look.")
