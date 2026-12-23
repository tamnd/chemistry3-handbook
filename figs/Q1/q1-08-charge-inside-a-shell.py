"""Q1, Chapter 8, fig:hli-charge-inside-a-shell. A double cone through an electron inside a shell, and an electron outside of a shell."""

from _q1_08 import INK, NEAR, PUSH, electron, math, np, page, text, tint

from chb.figlib import figure

H = 2.6
R = 2.35


def shell(c, x, y):
    c.circle((x, y), R, n=160, color=tint(PUSH, 0.45), width=3.0)


@figure("q1-08-charge-inside-a-shell", size=(NEAR, H), kind="drawing",
        alt="Left: a charged ring and an electron inside, half way from the middle to the skin. A narrow double cone through the electron cuts a short piece of the near skin and a piece of the far skin that is three times as wide. "
            "Two equal arrows push the electron in opposite directions. Right: an electron outside of a ring, with one arrow away from the middle.")
def shells(c):
    page(c, NEAR, H)
    x, y, turn = 2.75, 3.95, math.radians(25)
    shell(c, x, y)
    u = np.array([math.cos(turn), math.sin(turn)])
    m = np.array([x, y])
    p = m + 0.5 * R * u

    def hit(t):
        d = np.array([math.cos(t), math.sin(t)])
        b = float(np.dot(p - m, d))
        return p + d * (-b + math.sqrt(b * b - float(np.dot(p - m, p - m)) + R * R))
    half = math.radians(10)
    for base in (turn, turn + math.pi):
        ts = np.linspace(base - half, base + half, 25)
        c.path([p, *[hit(t) for t in ts]], closed=True, color=None, fill=tint(PUSH, 0.85), layer=0)
        c.path([hit(t) for t in ts], color=PUSH, width=4.0)
        for t in (ts[0], ts[-1]):
            c.path([p, hit(t)], color=PUSH, width=0.6)
    for s in (1, -1):
        c.arrow(p + s * 0.18 * u, p + s * 0.85 * u, color=INK, width=1.5)
    electron(c, *p, r=0.17)
    c.circle(tuple(m), 0.05, n=20, color=INK, fill=INK, width=0.5)
    near, far = hit(turn), hit(turn + math.pi)
    assert round(np.linalg.norm(far - p) / np.linalg.norm(near - p), 6) == 3
    text(c, *(near + 0.12 * u), "area 1", INK, "right", gap=2)
    text(c, x - 1.0, y - 1.55, "area 9", INK)
    text(c, x, 0.75, "inside: the pushes cancel", INK)
    x2 = 8.7
    shell(c, x2, y)
    q = np.array([x2 + R + 0.75, y])
    c.path([(x2, y), tuple(q)], color=PUSH, width=1.0, dash="dashed")
    c.circle((x2, y), 0.16, n=40, color=PUSH, fill=PUSH, width=0.6)
    c.arrow(q + np.array([0.18, 0]), q + np.array([0.95, 0]), color=INK, width=1.5)
    electron(c, *q, r=0.17)
    text(c, x2 + 0.4, 0.75, "outside: as if all sat in the middle", INK)
