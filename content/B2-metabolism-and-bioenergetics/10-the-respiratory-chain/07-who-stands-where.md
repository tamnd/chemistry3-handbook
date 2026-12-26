---
title: Who Stands Where?
---

Now you do what people did with the true chain. You get a table with six carriers. They have no names, only letters, and somebody has shuffled them. Can you find the row?

::: lab lab:rsp-who-stands-where (Who stands where?) {kind=data data=half-reactions,B2/invented-pulse}

The table is **invented for this page**. A small program made it, and the notes describe the program. It has six carriers in a row, and an error of about one percent on each number, as a careful instrument would have. The numbers are the *loaded* share in percent.

| Carrier | No oxygen | Just after a little oxygen | A little later | Steady run with much oxygen |
| :-: | ---: | ---: | ---: | ---: |
| A | 98 | 97 | 84 | 56 |
| B | 98 | 70 | 50 | 36 |
| C | 98 | 95 | 74 | 47 |
| D | 98 | 99 | 91 | 70 |
| E | 99 | 30 | 21 | 14 |
| F | 99 | 94 | 76 | 46 |

1. *Guess.* Which carrier stands next to oxygen? Which column tells you at one look?
2. *The first column.* Why is everybody at 98 or 99? Are the differences in it worth anything?
3. *From the pulse.* Use columns 2 and 3. Who falls first, who next? Write down a row.
4. *From the steady run.* Use column 4 only. Write down a second row.
5. *Who cannot be ordered?* One pair changes its places when you go from one column to the next. Which pair? What does an error of one percent mean for it?
6. *In volts.* In the steady run, how far is the real potential of E from its own $E^{\circ\prime}$, and how far is that of D? Use @eq:rsp-share, and take one electron and 37 °C.
7. *Names.* Can you say from this table which letter is cytochrome *c*? What more would you need? The data set `half-reactions` has potentials. Do they help?

:::

::: figure fig:rsp-lab-shares {fig=b2-10-lab-shares width=1}
An empty graph for the table. Draw one line for each carrier over the four states.
:::

## Compare {#sec:rsp-who-compare}

**The guess.** E falls from 99 to 30 at once, when the others have hardly noticed anything. It stands next to oxygen.

**The first column.** Without oxygen no electron can leave, so all are full. The differences are errors of the instrument. Whoever reads an order from 98 and 99 reads noise.

**The pulse.** Just after the oxygen, E has lost 69 points and B 28. C and F have lost 3 and 5, A one, and D nothing. A little later the row is E, B, then C and F, then A, then D. From the food to the oxygen: D, A, (F and C), B, E.

**The steady run.** 70, 56, 47 and 46, 36, 14. That is the same row: D, A, (C and F), B, E. Two ways, one answer!

**The pair.** In column 2, C has 95 and F has 94. In column 3 it is 74 and 76, and in column 4 it is 47 and 46. The one that is ahead changes each time, and the gap is never larger than two errors. *This table cannot order them.* In the program the two hand their electron to and fro much faster than they get new ones. So they always have nearly the same share. To order them you need something else: their potentials, or a look into the machine.

**In volts.** For E, $14/86 = 0.163$, and $-61.5 \times \log_{10} 0.163 = +48$ mV. For D, $70/30 = 2.33$ gives −23 mV. So E stands 48 mV *above* its own $E^{\circ\prime}$ in number, and D 23 mV below. This does not yet say who stands higher on the ladder. For this one must know each $E^{\circ\prime}$.

**Names.** No. A letter in a table has no colour. With a spectrum of each carrier you could say who is a cytochrome *c*. With its potential as well, you could put it on the ladder. The data set has a potential for cytochrome *c*, but this table has none to compare with it. *An order is not yet an identity.*

**What it shows and what it does not.** You have read a row from shares, in two ways that do not depend on each other. But the row was put in by us, and it was a simple one, with one electron for each carrier and one copy of each. In a true chain Q is there in large numbers, and four copies of one carrier may stand beside one of another. Then a carrier with many copies changes slowly, even if it stands near oxygen. You would have to count electrons and not percent.
