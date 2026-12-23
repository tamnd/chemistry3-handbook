"""S14, Chapter 2, fig:giv-six-the-same. One sodium ion inside the crystal, with its six nearest neighbours."""

from _s14_02 import MARK, STRUT, View, ion, page

from chb.figlib import figure


@figure("s14-02-six-the-same", size=(4.75, 2.75), kind="crystal",
        alt="A block of 27 small balls on thin lines. In the middle is a sodium ion. Six chloride ions, one on each side, stand at the same distance from it and are drawn dark. "
            "The other ions are pale.")
def six_the_same(c):
    page(c, 4.75, 2.75)
    v = View(3.7, 3.45, 1.85, az=14, el=27)
    cells = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
    things = [(v.depth(p), "ion", p) for p in cells]
    for p in cells:
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            q = tuple(a + b for a, b in zip(p, d, strict=True))
            if max(q) < 2:
                things.append((v.depth([(a + b) / 2 for a, b in zip(p, q, strict=True)]) - 0.02, "line", (p, q)))
    for _, kind, p in sorted(things, key=lambda t: t[0]):
        if kind == "line":
            near = (0, 0, 0) in p
            c.segment(v(p[0]), v(p[1]), color=MARK if near else "light", width=1.8 if near else 0.8)
            continue
        n = sum(abs(a) for a in p)
        plus = n % 2 == 0
        if n == 0:
            ion(c, *v(p), True, 0.36, "Na^{+}", size="scriptsize")
        else:
            ion(c, *v(p), plus, 0.24 if plus else 0.36, "Cl^{-}" if n == 1 else None, size="scriptsize", pale=n > 1)
    x = 7.9
    ion(c, x, 5.0, True, 0.3)
    c.text((x + 0.5, 5.0), STRUT + "one sodium ion", pos="right", gap=0)
    ion(c, x, 3.9, False, 0.36)
    c.text((x + 0.5, 3.9), STRUT + "six neighbours", pos="right", gap=0)
    c.segment((x - 0.3, 2.9), (x + 0.3, 2.9), color=MARK, width=1.8)
    c.text((x + 0.5, 2.9), STRUT + "282 pm, six times", pos="right", gap=0)

