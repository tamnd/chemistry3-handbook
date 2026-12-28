---
title: Ten Densities and One Misfit
---

You have ten cells from a database, and ten measured densities from a handbook. The one side comes from X-rays, the other one from a balance. Do they agree? In nine cases they do. In one case they do not, and nobody planted the mistake for you. We found it when we made this table.

::: lab lab:cub-ten-densities (Which cell does not fit?) {kind=data data=cells-of-m2}

**What was done.** Ten records were taken from the Crystallography Open Database, each with its cell and its number of formula units. The measured densities stand in the Handbook of Mineralogy, on the page of the mineral with the same formula. The two sides come from different samples and from different people.

**The numbers.** A cell with one edge is a cube.

| Solid | Record | Cell, pm | $Z_\mathrm{f}$ | $M$, g/mol | Measured, g/cm³ |
| ------------ | ------------ | ------------ | ----- | ------- | ------------ |
| NaCl | 9003308 | 564.01 | 4 | 58.44 | 2.168 |
| TiO₂ | 9004141 | 459.3; 459.3; 295.9 | 2 | 79.87 | 4.23 |
| NaF | 9007457 | 463.40 | 4 | 41.99 | 2.79 |
| Cu₂O | 9007497 | 426.85 | 2 | 143.09 | 6.14 |
| AgCl | 9008597 | 547 | 4 | 143.32 | 5.556 |
| Ag | 9008459 | 408.62 | 4 | 107.87 | 10.5 |
| Au | 9008463 | 407.83 | 4 | 196.97 | 19.3 |
| FeS₂ | 5000115 | 541.79 | 4 | 119.97 | 5.018 |
| Fe₃O₄ | 9000926 | 839.58 | 8 | 231.53 | 5.175 |
| PbS | 9008694 | 593.62 | 4 | 239.26 | 7.58 |

The sources, in the order of the table: the records [@cod9003308; @cod9004141; @cod9007457; @cod9007497; @cod9008597; @cod9008459; @cod9008463; @cod5000115; @cod9000926; @cod9008694], and the pages of the handbook [@handbookhalite; @handbookrutile; @handbookvilliaumite; @handbookcuprite; @handbookchlorargyrite; @handbooksilver; @handbookgold; @handbookpyrite; @handbookmagnetite; @handbookgalena].

The last solid, lead sulfide, is a mineral that nobody should handle for fun, because lead is poisonous, above all for children. Here you work with its numbers only.

**Your work.**

1. **Forecast.** How large a difference would you still call "agreement"? Write down a percentage before you compute, and a reason for it.
2. **Compute.** Use @eq:cub-density for all ten. The first two you know already.
3. **Compare.** Divide each computed density by the measured one. Which solid stands apart?
4. **Test the count.** Could a wrong $Z_\mathrm{f}$ explain it? What would the ratio be then?
5. **Turn it round.** Take the measured density of this solid for true. Which edge must the cube have?
6. **Judge.** Write two sentences: what you know, and what you would look up next.

:::

## Compare

Do your own work first. These are our numbers.

::: figure fig:cub-ten {fig=m2-01-density-of-ten-solids width=1}
The density from the cell divided by the measured one, for the ten solids of the lab. The band shows one percent up and down. The cells are from the records and the measured values from the handbook pages that the table names.
:::

- **Forecast.** One percent is a fair border. The edges are good to better than one part in a thousand, so the cell gives the density to about 0.3 percent. A density in a handbook can have a few parts in a thousand of dirt, holes or rounding in it.
- **Compute.** In the order of the table: 2.164, 4.249, 2.803, 6.110, 5.816, 10.50, 19.29, 5.010, 5.197 and 7.597 g/cm³.
- **Compare.** Nine ratios lie between 0.995 and 1.005. Silver chloride has 1.047.
- **Test the count.** With 3 or 5 formula units in place of 4 the ratio would change by a quarter. So the count is not guilty.
- **Turn it round.** From 5.556 g/cm³ follows
$$ a = \left(\frac{4 \times 143.32}{6.022 \times 10^{23} \times 5.556}\right)^{1/3} \text{cm} = 555.4\ \text{pm}. $$
The record has 547 pm. That is 1.5 percent less, and with the third power it makes the 4.7 percent.
- **Judge.** We know that this record and this measured density cannot both describe the same silver chloride. We looked further. The page of the handbook has a cell of its own, with 5.554 Å, and this is just the edge that the measured density asks for [@handbookchlorargyrite]. So the balance and one X-ray measurement are on one side, and the record is by itself on the other. The record goes back to a large collection of 1963. Why its edge is shorter we do not know, and the record does not say it.

**What the data rule out.** That every number in a database is right because it is in a database.

**What they cannot tell.** Whether the record holds a slip of the pen, another sample or another temperature. For this you must open the source behind it.

You now have a habit that costs one minute: before you use a cell, compute its density.

No person has done this lab with the chapter in hand yet. We have worked through the numbers with a program.
