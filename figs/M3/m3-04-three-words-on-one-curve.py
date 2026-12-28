"""M3, Chapter 4, section 3. Stiff, strong and tough on the curve of a steel, with a brass as rival."""

# names
from _m3 import CRACK, METAL, PULL, dot, line, page, plot, says, words
from _m3_04 import TINTS, bars

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.3


@figure("m3-04-three-words-on-one-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two measured curves of stress against strain. The curve of steel 4130 has three marks: its steep start is named stiff, its highest point at 452 megapascals is named strong, and the shaded area below it, 144 megajoules for each cubic metre, is named tough. The curve of brass starts less steeply, has its top lower, at 386 megapascals, and goes further, to 41 percent. Its area is a little larger, 151 megajoules for each cubic metre.")
def three(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.6, 7.2), (0, 50), (0, 500), (0, 10, 20, 30, 40), (0, 100, 200, 300, 400, 500), "strain in percent", "stress in MPa")
    steel, brass = [[(100 * e, s) for e, s in bars()[n]] for n in ("steel-4130-1", "brass-1")]
    c.path([at(0, 0), *[at(u, v) for u, v in steel], at(steel[-1][0], 0)], closed=True, color=None, width=0, fill=tint(METAL, 0.78), layer=FILL)
    line(c, at, steel, colour=METAL, width=2.2)
    line(c, at, brass, colour=TINTS["brass"], width=2.0)
    for p, colour in ((steel, METAL), (brass, TINTS["brass"])):
        c.segment(at(*p[-1]), at(p[-1][0], 0), color=colour, width=0.9, dash="dotted")
        dot(c, *at(*max(p, key=lambda q: q[1])), colour=colour)
    c.path([at(3.0, 90), at(0.35, 150)], arrow="->", color=PULL, width=1.4)
    words(c, *at(3.1, 85), [r"\textbf{stiff:} the slope", "at the start"], pos="right", colour=PULL, line=0.4)
    words(c, *at(12.6, 480), r"\textbf{strong:} the highest point", colour=CRACK)
    words(c, *at(17, 215), [r"\textbf{tough:} the area below,", r"144 MJ for each m$^3$"], line=0.42)
    words(c, *at(28.5, 430), "steel 4130", pos="right", colour=METAL)
    words(c, *at(41.3, 200), ["brass,", r"151 MJ/m$^3$"], pos="right", colour=TINTS["brass"], line=0.42)
    says(c, 13.35, 0.22, "measured, the first bar of each metal")
