"""F6, Chapter 6, fig:atw-prout. Weights measured before 1815, with oxygen as 8, and the whole numbers that Prout wrote for them."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, box, dot, figure, page, say, tint


LIST = (("hydrogen", 1.06, 1), ("carbon", 6.03, 6), ("nitrogen", 14.03, 14), ("phosphorus", 13.92, 14), ("sulfur", 16.0, 16), ("calcium", 20.37, 20),
        ("sodium", 23.28, 24), ("iron", 27.6, 28), ("zinc", 32.8, 32), ("chlorine", 35.28, 36), ("potassium", 39.28, 40), ("barium", 69.6, 70), ("iodine", 124.97, 124))
assert all(abs(m - n) < 1 for _, m, n in LIST) and sum(abs(m - n) > 0.7 for _, m, n in LIST) == 5


@figure("f6-06-prout-whole-numbers", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="Thirteen rows. In each a ring at the whole number of Prout, a blue dot at the measured weight and a bar between them, "
            "on a scale from 1 less to 1 more. " + ", ".join(f"{n} {m:g} to {p}" for n, m, p in LIST) + ".")
def prout_whole_numbers(c):
    page(c, FULL, 3.35)
    X = lambda d: 9.3 + 3.5 * d
    top, step = 7.55, 0.5
    say(c, 0.1, 8.15, r"\textbf{element}", pos="right")
    say(c, 4.3, 8.15, r"\textbf{measured}", pos="left", color=SOURCE)
    say(c, 5.55, 8.15, r"\textbf{Prout}", pos="left", color=INK)
    say(c, X(0), 8.15, "how far he had to go", color=GREY)
    for d in (-1, -0.5, 0, 0.5, 1):
        c.segment((X(d), 0.95), (X(d), 7.85), color=tint(GREY, 0.2 if d == 0 else 0.7), width=1.0 if d == 0 else 0.6)
        say(c, X(d), 0.62, f"{abs(d):g}" + (" less" if d < 0 else " more" if d > 0 else ""), color=GREY)
    for k, (name, m, n) in enumerate(LIST):
        y = top - step * k
        if k % 2 == 0:
            box(c, 0.02, y - step / 2, 5.7, y + step / 2, tint(GREY, 0.94), None)
        say(c, 0.1, y, name, pos="right")
        say(c, 4.3, y, f"{m:g}", pos="left", color=SOURCE)
        say(c, 5.55, y, str(n), pos="left")
        c.segment((X(0), y), (X(m - n), y), color=SLIP, width=3.0)
        c.circle((X(0), y), 0.13, n=30, color=INK, fill="white", width=1.3)
        dot(c, X(m - n), y, r=0.09)
    say(c, X(0), 0.2, "measured, compared with the whole number", color=GREY)
