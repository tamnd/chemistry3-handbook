"""F5, Chapter 10: the wheel with sixteen places and the path of the rule times 5, plus 3."""

from _f5_10 import CHOSEN, FINE, STRUT, page, rule, says, wheel

from chb.figlib import FULL, figure


@figure("f5-10-wheel-of-sixteen", size=(FULL, 2.95), kind="drawing",
        alt="A ring with the numbers 0 to 15. Lines join each number with the next one by the rule times 5, plus 3, keep the rest. Four strong "
            "arrows with the numbers 1 to 4 go from 7 to 6, from 6 to 1, from 1 to 8 and from 8 to 11. The other lines are thin. Beside the ring "
            "the four steps are worked out: 5 times 7 plus 3 is 38, rest 6; 33, rest 1; 8, rest 8; 43, rest 11.")
def sixteen(c):
    page(c, FULL, 2.95)
    path, back = rule(7, 5, 3, 16)
    assert len(path) == 16 and back == 7 and path[:5] == [7, 6, 1, 8, 11]
    at = wheel(c, 3.75, 3.75, 3.05, 16)
    for a, b in zip(path[4:], [*path[5:], 7], strict=True):
        c.arrow(at(a, 0.4, b), at(b, 0.4, a), color="muted", width=0.6)
    for a, b in zip(path[:4], path[1:5], strict=True):
        c.arrow(at(a, 0.4, b), at(b, 0.4, a), color=CHOSEN, width=1.8)
    c.circle(at(7), 0.42, color=CHOSEN, width=1.6)
    says(c, 7.9, 6.3, "The first four steps:")
    for i, (a, b) in enumerate(zip(path[:4], path[1:5], strict=True)):
        y = 5.5 - 0.72 * i
        c.label((7.9, y), rf"5 \times {a} + 3 = {5 * a + 3}", pos="right", gap=0, size=FINE)
        c.text((11.15, y), STRUT + "rest", pos="right", gap=0, size=FINE)
        c.text((12.3, y), STRUT + rf"\textbf{{{b}}}", color=CHOSEN)
    says(c, 7.9, 2.2, ["Thin lines: the other twelve", "steps. The last one comes", "back to 7."], color="muted")
