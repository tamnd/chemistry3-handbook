"""F4, Chapter 4, fig:cpx-sum. The account of [Fe(CN)6]4-: iron starts at +2, and six cyanides take one step down each."""

from _f4_tags import MARK, MINUS, PLUS, page

from chb.figlib import FULL, figure

X, N, Q = 2, 6, -1
Z = X + N * Q
assert Z == -4


@figure("f4-04-charge-sum-complex", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A line with the charges from minus four to plus three. Iron stands at plus two. Six arrows, one for each cyanide, "
            "go one step to the left each and end at minus four, the charge of the complex.")
def charge_sum_complex(c):
    page(c, FULL, 2.1)

    def x(q):
        return 9.6 + 1.45 * q
    y = 1.9
    c.segment((x(-4) - 0.7, y), (x(2) + 0.9, y), width=1.0)
    for q in range(-4, 3):
        c.segment((x(q), y - 0.12), (x(q), y + 0.12), width=1.0)
        c.label((x(q), y - 0.45), f"{q:+d}" if q else "0", pos="center")
    for k in range(N):
        a, b = x(X - k), x(X - k - 1)
        c.path([(a, y + 0.2), (a - 0.1, y + 0.75), (b + 0.12, y + 0.75)], color=MINUS, width=0.9)
        c.arrow((b + 0.12, y + 0.75), (b + 0.04, y + 0.22), color=MINUS, width=0.9)
        c.label(((a + b) / 2, y + 1.08), r"\mathrm{CN^-}", pos="center", color=MINUS, size="footnotesize")
    c.circle((x(X), y), 0.13, fill=PLUS, color=PLUS)
    c.circle((x(Z), y), 0.13, fill=MARK, color=MARK)
    c.text((x(X), y - 1.05), r"\strut iron(II), $x = +2$", color=PLUS)
    c.text((x(Z), y - 1.05), r"\strut the complex, $z = -4$", color=MARK)
    c.label((x(-1), 4.55), r"z = x + 6 \times (-1) = -4", pos="center")
