"""P5, Chapter 6, fig:nmd-check-co2. Two dances of carbon dioxide for the check question."""

from _p5 import page
from _p5_06 import row, straight

from chb.figlib import figure


@figure("p5-06-check-which-dance-is-lower", size=(5.3, 1.05), kind="drawing",
        alt="Two drawings of carbon dioxide. In A the two oxygen atoms go outward and the carbon atom rests. In B the carbon atom goes to the right and both oxygen atoms go a little to the left.")
def two(c):
    page(c, 5.3, 1.05)
    one, other = (d[1][:, 0] for d in straight())
    assert straight()[0][0] < straight()[1][0]
    for x, name, ways in ((3.7, "A", -one if one[0] > 0 else one), (10.4, "B", other if other[1] > 0 else -other)):
        c.text((x - 2.6, 1.2), name)
        row(c, x, 1.2, ways=ways, size=1.5, times=30.0)
