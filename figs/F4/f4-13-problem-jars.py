"""F4, Chapter 13, fig:wor-problem-jars. Four jars with their CAS numbers for exr:wor-four-jars. One number is wrong on purpose."""

from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

JARS = (("citric acid", "77-92-9"), ("sodium chloride", "7674-14-5"), ("vitamin C", "50-81-7"), ("urea", "57-13-6"))


def passes(number):
    *digits, check = number.replace("-", "")
    return sum(k * int(d) for k, d in enumerate(reversed(digits), 1)) % 10 == int(check)


assert [passes(n) for _, n in JARS] == [True, False, True, True] and passes("7647-14-5") and passes("7671-44-5")


@figure("f4-13-problem-jars", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Four jars with labels. Citric acid, 77-92-9. Sodium chloride, 7674-14-5. Vitamin C, 50-81-7. Urea, 57-13-6.")
def problem_jars(c):
    page(c, FULL, 1.5)
    for i, (name, number) in enumerate(JARS):
        x, w = 0.15 + 3.35 * i, 3.1
        c.rounded_rect(x, 0.1, x + w, 3.1, 0.3, width=1.1, fill="#F8FAFC", color="muted")
        c.rounded_rect(x + 0.3, 3.1, x + w - 0.3, 3.65, 0.1, width=1.0, fill=tint(COUNT, 0.6), color=COUNT)
        c.rounded_rect(x + 0.05, 0.75, x + w - 0.05, 2.45, 0.04, fill="white", color=MARK, width=1.0)
        c.text((x + w / 2, 1.98), STRUT + name)
        c.text((x + w / 2, 1.24), STRUT + number, color=COUNT)
