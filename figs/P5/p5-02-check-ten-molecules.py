"""P5, Chapter 2, fig:jmp-check-ten. Ten small molecules for the question which of them light can grip."""

from _p5_02 import FULL, GREY, atom, figure, math, page, say

H = 1.95


def bond(c, p, q, n=1):
    d = math.dist(p, q)
    u = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    for k in range(n):
        s = 0.09 * (k - (n - 1) / 2)
        c.segment((p[0] + s * u[0], p[1] + s * u[1]), (q[0] + s * u[0], q[1] + s * u[1]), color=GREY, width=1.5)


def put(c, x, y, atoms, bonds):
    pts = [(x + a[1], y + a[2]) for a in atoms]
    for i, j, n in bonds:
        bond(c, pts[i], pts[j], n)
    for (s, *_), p in zip(atoms, pts, strict=True):
        atom(c, *p, s, 0.17 if s == "H" else 0.24)


B = 0.42
ROWS = (((r"$\mathrm{Ar}$", (("Ar", 0, 0),), ()), (r"$\mathrm{N_2}$", (("N", -B, 0), ("N", B, 0)), ((0, 1, 3),)), (r"$\mathrm{O_2}$", (("O", -B, 0), ("O", B, 0)), ((0, 1, 2),)),
         (r"$\mathrm{H_2}$", (("H", -0.33, 0), ("H", 0.33, 0)), ((0, 1, 1),)), (r"$\mathrm{CO}$", (("C", -B, 0), ("O", B, 0)), ((0, 1, 3),))),
        ((r"$\mathrm{HCl}$", (("H", -B, 0), ("Cl", B, 0)), ((0, 1, 1),)), (r"$\mathrm{H_2O}$", (("O", 0, 0.15), ("H", -0.48, -0.22), ("H", 0.48, -0.22)), ((0, 1, 1), (0, 2, 1))),
         (r"$\mathrm{NH_3}$", (("N", 0, 0.2), ("H", -0.52, -0.1), ("H", 0.0, -0.35), ("H", 0.52, -0.1)), ((0, 1, 1), (0, 2, 1), (0, 3, 1))),
         (r"$\mathrm{CO_2}$", (("O", -0.72, 0), ("C", 0, 0), ("O", 0.72, 0)), ((0, 1, 2), (1, 2, 2))),
         (r"$\mathrm{CH_4}$", (("C", 0, 0), ("H", 0, 0.5), ("H", -0.5, -0.14), ("H", 0.16, -0.48), ("H", 0.52, -0.05)), ((0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)))))


@figure("p5-02-check-ten-molecules", size=(FULL, H), kind="structure",
        alt="Ten molecules in two rows. First row: one atom of argon, then nitrogen, oxygen and hydrogen with two equal atoms, and carbon monoxide. Second row: hydrogen chloride, bent water, ammonia as a flat pyramid, straight carbon dioxide, and methane with four hydrogen atoms around the carbon.")
def draw(c):
    page(c, FULL, H)
    for r, row in enumerate(ROWS):
        for k, (name, atoms, bonds) in enumerate(row):
            x, y = 1.35 + 2.69 * k, 3.95 - 2.4 * r
            c.rounded_rect(x - 1.22, y - 1.35, x + 1.22, y + 0.85, 0.12, color="light", width=0.8)
            put(c, x, y, atoms, bonds)
            say(c, x, y - 1.05, name, pos="center", size="normalsize")
