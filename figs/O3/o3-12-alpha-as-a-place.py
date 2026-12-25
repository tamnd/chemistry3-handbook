"""O3, Chapter 12: alpha as a place."""

from _o3_12 import rows
from _o3_12_draw import FULL, page, ACID, bond_letters, FREE, GREY, math, model, np, words, figure


@figure("o3-12-alpha-as-a-place", size=(FULL, 3.1), aspect="auto", kind="energy-profile",
        alt="Three energy profiles side by side, each with a full curve and a dashed one that ends 10 kilojoules per mole "
            "lower. The pass falls by 3.3, 5.0 and 6.7 kilojoules per mole. Above each hill a proton stands between the acid "
            "A and a carbon atom, one third, one half and two thirds of the way over.")
def alpha_as_a_place(c):
    page(c, FULL, 3.1)
    for j, (name, share) in enumerate((("1/3", 1 / 3), ("1/2", 1 / 2), ("2/3", 2 / 3))):
        x0 = 0.5 + 4.35 * j
        c.path([(x0, 5.2), (x0, 0.95), (x0 + 3.95, 0.95)], color="ink", width=0.7)
        y = lambda e: 2.35 + 0.045 * e
        t = np.linspace(0, 1, 121)
        p = 0.25 + 0.5 * share + 0.0
        def hill(end, top):
            rows = []
            for s in t:
                w = math.sin(math.pi / 2 * min(s / p, 1)) ** 2 if s <= p else math.cos(math.pi / 2 * (s - p) / (1 - p)) ** 2
                rows.append((x0 + 0.35 + 3.3 * s, y(top * w + (0 if s <= p else end * (1 - w)))))
            return rows
        first, second = hill(0, 40), hill(-20, 40 - 20 * share)
        c.path(first, color="ink", width=1.6)
        c.path(second, color=ACID, width=1.6, dash="dashed")
        top = max(first, key=lambda q: q[1])
        c.arrow((x0 + 3.62, y(0) - 0.05), (x0 + 3.62, y(-20) + 0.05), color=ACID, width=0.9)
        words(c, x0 + 3.5, y(-10), "10", ACID, pos="left")
        words(c, top[0], y(40) - 1.35, f"{10 * share:.1f}", ACID)
        c.arrow((top[0], y(40) - 0.03), (top[0], y(40 - 20 * share) + 0.0), color=ACID, width=0.9)
        a, b = x0 + 0.95, x0 + 3.05
        h = a + 0.45 + share * (b - a - 0.9)
        c.segment((a + 0.2, 6.35), (b - 0.2, 6.35), color=GREY, width=0.9, dash="dotted")
        bond_letters(c, (a, 6.35), "A", 0.24, ACID)
        bond_letters(c, (b, 6.35), "C", 0.24)
        c.circle((h, 6.35), 0.21, fill="white", color=FREE, width=1.1, layer=4)
        c.text((h, 6.35), "H", color=FREE)
        words(c, x0 + 2.0, 7.2, "$\\alpha$ = " + name)
        words(c, x0 + 2.0, 0.6, "the way of the proton", "mutedtext")
    words(c, 0.62, 5.1, "energy", "mutedtext", pos="right")
    words(c, 0.3, 0.2, "drops in kJ/mol; dashed: with the stronger acid", ACID, pos="right")
    model(c, 13.4, 0.2)
