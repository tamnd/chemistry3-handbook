"""O2, Chapter 10, fig:dir-chance. Five free places and no preference: two, two and one."""

from _o2 import page
from _o2_10 import CENTRE, GREY, IN, OUT, Ring, group, say, tint

from chb.figlib import FULL, figure

H = 2.2
KIND = {2: ("ortho", IN), 6: ("ortho", IN), 3: ("meta", OUT), 5: ("meta", OUT), 4: ("para", CENTRE)}


@figure("o2-10-chance-forty-forty-twenty", size=(FULL, H), aspect="auto", kind="graph",
        alt="On the left toluene with five coloured places: two beside CH3 with the letter o, two further on with m, one opposite with p. On the right three rows of boxes, 20 % for each box: ortho two boxes, 40 %, meta two boxes, 40 %, para one box, 20 %.")
def chance(c):
    page(c, FULL, H)
    r = Ring(c, 2.4, 2.7, 0.95)
    r.guest(1, "CH3", far=0.8)
    for k, (name, colour) in KIND.items():
        p = r.out(k, 0.42)
        c.circle(p, 0.26, color=colour, width=1.0, fill=tint(colour, 0.8))
        c.text(p, r"\textit{" + name[0] + "}", color=colour)
    for n, (name, colour, count) in enumerate((("ortho", IN, 2), ("meta", OUT, 2), ("para", CENTRE, 1))):
        y = 4.2 - 1.3 * n
        say(c, 6.6, y, r"\textit{" + name + "}", pos="left")
        for k in range(count):
            c.rounded_rect(6.8 + 2.2 * k, y - 0.4, 8.95 + 2.2 * k, y + 0.4, 0.08, color=colour, width=1.0, fill=tint(colour, 0.75))
        say(c, 6.8 + 2.2 * count + 0.2, y, rf"{20 * count}\,\%", pos="right")
    say(c, 6.8, 0.45, r"one box for each free place: 20\,\%", GREY, "right")
