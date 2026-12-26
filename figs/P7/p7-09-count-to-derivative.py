"""P7, Chapter 9, fig:way-count-to-derivative. From a count at the borders of a box to the two laws of Fick."""

from _p7 import GREY, page
from _p7_09 import PARTNER
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-09-count-to-derivative", size=(FULL, 2.6), kind="drawing",
        alt="A map with two ways. Above: count at one border, half of the left box minus half of the right box; it leads to the first law, the stream is minus D times the slope. Below: "
            "count at two borders, in minus out; it leads to the second law, the change with time is D times the bend. An arrow goes from the first law to the second.")
def path(c):
    page(c, FULL, 2.6)
    a = box(c, 2.75, 5.0, 4.7, 1.5, ["count at one border:", "half of left", "minus half of right"], GREY)
    b = box(c, 2.75, 1.6, 4.7, 1.5, ["count at two borders:", "what comes in", "minus what goes out"], GREY)
    p = box(c, 10.2, 5.0, 5.2, 1.6, ["first law: the slope", r"$J = -D\,\frac{\partial c}{\partial x}$"], PARTNER, strong=True, line=0.75)
    q = box(c, 10.2, 1.6, 5.2, 1.6, ["second law: the bend", r"$\frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2}$"], PARTNER, strong=True, line=0.75)
    link(c, a, p, "small boxes", side=1)
    link(c, b, q, "small boxes", side=-1)
    link(c, p, q)
