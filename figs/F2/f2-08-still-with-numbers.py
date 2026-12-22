"""F2, Chapter 8, fig:dis-still-with-numbers. The still with ten numbers; the names are in the text."""

from _f2_08 import number, still

from chb.figlib import FULL, figure


@figure("f2-08-still-with-numbers", size=(FULL, 3.6), kind="apparatus",
        alt="A still with ten numbers. 1 the table that goes up and down, 2 the bath on the hot plate, 3 the flask, 4 the clamp at its neck, 5 the still head, "
            "6 the thermometer, 7 the condenser, 8 the water in at its low end, 9 the water out at its high end, 10 the receiver under the open end.")
def still_with_numbers(c):
    c.view(-13.5, 26.5, -8.0, 23.2)
    s = still(c)
    for at, n, p in (((6.0, -5.4), 1, (3.4, -3.3)), ((8.4, 0.6), 2, (6.0, 0.9)), ((-5.4, 6.2), 3, (-2.6, 5.4)), ((-4.6, 12.4), 4, (-1.2, s.first[1] + 0.2)),
                     ((-4.6, 16.2), 5, (-0.7, 14.6)), ((3.8, 20.4), 6, (0.2, 19.6)), ((s.mid[0] + 3.6, s.mid[1] + 4.6), 7, (s.mid[0] + 1.0, s.mid[1] + 1.1)),
                     ((s.water_in[0] - 0.4, s.water_in[1] - 2.0), 8, tuple(s.water_in)), ((s.water_out[0] + 0.6, s.water_out[1] + 2.0), 9, tuple(s.water_out)),
                     ((s.end[0] + 5.2, s.end[1] - 4.4), 10, (s.end[0] + 2.0, s.end[1] - 5.2))):
        number(c, at, n, p=p)
