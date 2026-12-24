---
title: One Breath a Year
---

This is a lab on paper. Since 1991 people have filled glass flasks with air on the mountain Mauna Loa in Hawaii, and a laboratory in California measures the oxygen and the carbon dioxide in them [@scripps2026]. In P2 you took the means of whole years from this series, and you saw oxygen fall (@lab:eqp-air). Now you take what was averaged away there: the months.

::: lab lab:atm-oxygen-breath (The half-year shift) {kind=data data=scripps-o2-mlo}

You need the table, squared paper and an hour. The laboratory fits one average year to all its measurements since 1991, and it prints each month with this season and without it. We took the difference. So the table is the average year of the air over Hawaii. Both gases are in ppm of the air, so equal numbers mean equal numbers of molecules (@sec:eqp-per-meg).

| Month | $\ce{CO2}$, ppm | $\ce{O2}$, ppm | Month | $\ce{CO2}$, ppm | $\ce{O2}$, ppm |
| --- | ---: | ---: | --- | ---: | ---: |
| January | 0.30 | −1.50 | July | 0.45 | 0.68 |
| February | 0.90 | −2.29 | August | −1.94 | 3.68 |
| March | 1.56 | −3.22 | September | −3.58 | 5.33 |
| April | 2.75 | −4.56 | October | −3.39 | 4.84 |
| May | 3.33 | −4.31 | November | −2.00 | 2.88 |
| June | 2.40 | −2.16 | December | −0.68 | 0.43 |

1. **Predict.** When do the plants of the northern half of the earth take in the most carbon dioxide? In which month will the air then have the least of it, at the beginning, in the middle or at the end of the summer? And the oxygen? Write it down.
2. **Draw.** Put both gases into one graph, month against ppm. Go from January to December, and then repeat the first six months, so that you see a whole wave.
3. **The turning points.** In which month is each gas highest, and in which is it lowest? How many months lie between the top of one and the top of the other?
4. **The breath.** How far does each gas swing from its lowest to its highest month? Divide the swing of oxygen by the one of carbon dioxide.
5. **The land.** Plants on land give about 1.05 molecules of $\ce{O2}$ for each molecule of $\ce{CO2}$ that they take [@friedlingstein2026]. How much of the swing of oxygen can they explain?
6. **The size.** Air has 209,500 ppm of oxygen. Which share of it does one breath of the year move?
7. **The breath and the trend.** From 2014 to 2024 the yearly mean of oxygen fell from −560.5 to −817.1 per meg. How many ppm is this in one year? Compare it with the breath.

:::

## What we found

These are our own results from the table. Do yours first.

- *The turning points.* Carbon dioxide is highest in May and lowest in September. Oxygen is lowest in April and highest in September. So the two are mirror images: when one is at its top, the other is at its bottom, half a year away (@fig:atm-one-breath).
- *The breath.* Carbon dioxide swings by 6.9 ppm and oxygen by 9.9 ppm. The ratio is 1.43.
- *The land.* It explains $1.05 \times 6.9 = 7.3$ ppm. The other 2.6 ppm did not come from leaves on land.
- *The size.* $9.9/209{,}500$ is 0.005 percent. In a thousand breaths of your own you could not feel it.
- *The trend.* 256.6 per meg in ten years are 5.4 ppm in one year. In a summer the plants of the north give nearly two years of this loss back, and in the winter they take it again.

::: figure fig:atm-one-breath {fig=e2-03-one-breath-a-year width=1}
How the air at Mauna Loa breathes. Each dot is one month of the average year that the laboratory fitted to its measurements since 1991 [@scripps2026]. Both gases have the same scale. The first six months are drawn twice.
:::

**Why September and not June?** The leaves work hardest around June. But a store is not highest when the tap is widest open. It is highest when the tap has closed so far that the drain has caught up, and that is at the end of the summer. The oxygen goes on rising as long as the leaves give more than the rotting takes.

**And the other 2.6 ppm?** They must come from the sea. In spring and summer the small algae in its upper water make oxygen, and the water gets warm and holds less gas. Both push oxygen into the air. The sea takes up and gives back carbon dioxide too, but much more slowly, because most of it is there as an ion and not as a gas. Chapter 8 has the oxygen in water. We took this explanation from what is known about water and gases. The table does not show the sea.

**What the data rule out.** "The oxygen of the air is a fixed store that does not move." It goes up and down each year with the leaves. And the opposite: "Without the forests we could not breathe next year." The whole breath is five thousandths of a percent.

**What they do not tell.** They come from one mountain in the northern half. In the southern half the seasons are turned round, so there the breath must come half a year later. This table cannot show it.

*How good are the numbers?* The oxygen of a single month lies about 1.3 ppm away from the smooth curve of the laboratory, up or down. For an average over more than thirty years this is little. But an average also hides something: whether the breath has become deeper since 1991. Look in `data/P2/scripps-o2-mlo/extract/monthly.csv` if you want to know.
