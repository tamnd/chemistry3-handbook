"""P10, Chapter 7, section 3. Three counts on the real curve, for a check."""

from _p10_07 import COUNT, draw_curve, page, plot, ranges, says, words

from chb.figlib import BACK, FULL, figure, tint

H = 3.3
COUNTS = {"S": 2600, "T": 2350, "U": 2150}
HELD = {k: ranges(a, 25, -1500, 200) for k, a in COUNTS.items()}
assert HELD["S"][0][:2] == (-808, -774) and len(HELD["S"]) == 1, HELD["S"]
assert max(HELD["T"], key=lambda r: r[2])[:2] == (-482, -384) and [r[:2] for r in HELD["U"] if r[2] > 2] == [(-350, -289), (-208, -96), (-72, -57)], HELD


@figure("p10-07-check-how-many-ranges", size=(FULL, H), kind="graph",
        alt="The curve IntCal20 from 900 BC to the year 1, with three level bands of plus or minus 25. Band S at 2,600 meets the curve once, at a steep place. Band T at 2,350 meets it in one place that is less steep. Band U at 2,150 meets the curve in three places.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 12.6, 7.35), (-900, -1), (1950, 2800), (-900, -700, -500, -300, -100), (2000, 2200, 2400, 2600, 2800), "year", "radiocarbon age BP", tick=lambda y: f"{-y} BC", ytick=lambda v: f"{v:,}", grid=True)
    for k, a in COUNTS.items():
        (x0, y0), (x1, y1) = at(-900, a - 25), at(-1, a + 25)
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(COUNT, 0.78), layer=BACK)
        words(c, x1 + 0.35, (y0 + y1) / 2, k, colour=COUNT)
    draw_curve(c, at, -900, -1, step=3)
    says(c, 13.35, 0.2, "drawn from IntCal20")
