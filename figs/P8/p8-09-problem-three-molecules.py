"""P8, Chapter 9: three molecules with their tails and head areas, on one scale."""

from _p8_09 import EDGE, FULL, HEAD, THREE, figure, head, length, math, page, panel, says, sign, soap, tail, tint, words  # noqa: F401

S = 1.55                                     # centimetres of the page for each nanometre


@figure("p8-09-problem-three-molecules", size=(FULL, 2.4), kind="drawing",
        alt="Three molecules with a red disc as the room of the head and yellow tails below it. P: head 0.70 square nanometres, one tail of 10 carbons. "
            "Q: 0.45 square nanometres, one tail of 16 carbons. R: 0.62 square nanometres, two tails of 14 carbons each.")
def three(c):
    page(c, FULL, 2.4)
    for k, (name, (n, tails, a)) in enumerate(THREE.items()):
        x0 = 0.15 + 4.45 * k
        panel(c, x0, 0.55, x0 + 4.25, 5.95, None)
        words(c, x0 + 0.4, 5.55, name)
        x, y = x0 + 1.3, 4.75
        r = S * math.sqrt(a / math.pi)
        c.path([(x + r * math.cos(t * math.pi / 30), y + 0.3 * r * math.sin(t * math.pi / 30)) for t in range(61)], closed=True, color=HEAD, width=1.2,
               fill=tint(HEAD, 0.75))
        for s in ((0,) if tails == 1 else (-0.24, 0.24)):
            tail(c, (x + s, y - 0.12), 270, S * length(n), n - 1, 0.055, width=1.4)
        head(c, (x, y), 0.14, -1)
        words(c, x0 + 4.1, 4.75, f"$a = {a:.2f}$ nm²", pos="left", gap=0)
        words(c, x0 + 4.1, 3.2, [f"{n} carbons"] if tails == 1 else ["two tails", f"with {n}", "carbons each"], pos="left", gap=0)
    says(c, 13.3, 0.2, "drawn to one scale")
