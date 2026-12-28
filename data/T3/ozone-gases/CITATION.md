# Citation

"Consumption of ozone-depleting substances", Our World in Data, with numbers of the UN Environment Programme (2023), <https://ourworldindata.org/grapher/ozone-depleting-substance-consumption>. We downloaded the table on 2026-12-28. The book reference is `owidozone2026`.

| File | What it holds |
| --- | --- |
| `extract/world.csv` | the rows of the whole world, 1986 and 1989 to 2021, for six groups of gases, with one digit after the point |

## What the columns hold

All numbers are in ODP tonnes: the tonnes of the gas, times its harm to ozone for one tonne, with CFC-11 as 1.

| Column | Group |
| --- | --- |
| `cfc` | chlorofluorocarbons |
| `halons` | halons, gases with bromine that put out fires |
| `carbon_tetrachloride`, `methyl_chloroform`, `methyl_bromide` | one substance in each column |
| `hcfc` | hydrochlorofluorocarbons, the first substitutes |

## Uncertainty and gaps

- The numbers are the reports of the states, added up. The table gives no uncertainty.
- There are no rows for 1987 and 1988. In 1986 only CFCs and halons were reported well. The small numbers of the other groups in 1986 do not mean that nobody used them.
- The table has a zero where a state gave no number.
- Use means: made, plus brought in, minus sent out. What is destroyed is taken off too. So a year can have a number below zero.
- The numbers do not show gas that somebody made and did not report. They do not show the gas that leaks from old machines.
