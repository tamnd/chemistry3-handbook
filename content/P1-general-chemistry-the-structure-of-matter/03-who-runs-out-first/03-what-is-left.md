---
title: What is left
---

Glass 5 is calm. What is in it now? Not soda, because it ran out. There is acid that waits, there are water and a salt, and the gas has gone into the room. How much of each?

You could work out one number after the other, and lose one on the way. A table with three rows does not let you lose one. It works for every reaction in these books, so learn it once and well.

## Start, change, end

Begin with the box of ammonia in @fig:lim-ammonia-box, where you can count. Four molecules of nitrogen and six of hydrogen are there, and the reaction runs twice.

| | $\ce{N2}$ | $\ce{H2}$ | $\ce{NH3}$ |
| --- | --- | --- | --- |
| Start | 4 | 6 | 0 |
| Change | −2 | −6 | +4 |
| End | 2 | 0 | 4 |

The first row is what you have. The second row is what the reaction does: the number of runs, times each coefficient, with a minus for what is used and a plus for what is made. The third row is the sum of the two above it.

Look at the three rows and ask where the recipe $1 : 3 : 2$ is. It is in the middle row, and only there: 2, 6 and 4. The first row is your choice. The last row is what is left of your choice. Many errors come from looking for the recipe in the first row or the last.

Now the same with moles. Glass 5 got 2.00 g of soda and 3.00 g of acid, which is \qty{23.808}{mmol} and \qty{15.615}{mmol}. The smaller quotient is \qty{7.936}{mmol}, from the soda. This is the number of runs. The middle row of @fig:lim-start-change-end is this number, times 3, 1, 3, 3 and 1.

::: figure fig:lim-start-change-end {fig=p1-03-start-change-end width=1}
The table for glass 5 as bars, in mmol. The bars of the change are drawn at half height. Bars that point down are used up, and bars that point up are made.
:::

::: example ex:lim-glass-five (What is in glass 5 at the end?)
The last row of @fig:lim-start-change-end is in mmol. Multiply each amount by its molar mass, and you have grams.

| | soda | acid | $\ce{CO2}$ | water | citrate |
| --- | --- | --- | --- | --- | --- |
| Start, mmol | 23.808 | 15.615 | 0 | 0 | 0 |
| Change, mmol | −23.808 | −7.936 | +23.808 | +23.808 | +7.936 |
| End, mmol | 0 | 7.679 | 23.808 | 23.808 | 7.936 |
| End, g | 0 | 1.475 | 1.048 | 0.429 | 2.048 |

The sum of the last row is $1.475 + 1.048 + 0.429 + 2.048 = 5.000$ g. At the start there were $2.00 + 3.00 = 5.00$ g. The two agree, as they must.
:::

The sum of the masses costs you one line, and it finds almost every mistake. Do it each time. The water in the table is only the water that the reaction makes. The water that was in the glass before is not counted.

A computer can fill the table too, and the work is short. Here it is in the language Go. A coefficient has the sign of the middle row, minus for what is used and plus for what is made.

```go file=examples/P1/who-runs-out/main.go region=table
// table lets the reaction run as often as it can.
func table(start, coef []float64) (change, end []float64) {
    runs := math.Inf(1)
    for i, c := range coef {
        if c < 0 { // used, not made
            runs = min(runs, start[i]/-c)
        }
    }
    for i, c := range coef {
        change = append(change, c*runs)
        end = append(end, start[i]+c*runs)
    }
    return change, end
}
```

The first loop looks for the smallest quotient. The second one writes the middle row and adds it to the first row. The whole program is in the folder `examples/P1/who-runs-out` of the repository of this book. Give it the amounts of glass 5, and it prints the first three rows of the table in @ex:lim-glass-five.

## A flame that gets too little air

Methane is the main part of natural gas. It burns by $\ce{CH4 + 2O2 -> CO2 + 2H2O}$. What if there is too little oxygen? On paper we can let 16.0 g of methane meet 48.0 g of oxygen.

::: example ex:lim-methane (Methane with too little oxygen)
The amounts are $16.0/16.043 = 0.997$ mol of methane and $48.0/31.998 = 1.500$ mol of oxygen. The quotients are $0.997/1 = 0.997$ mol and $1.500/2 = 0.750$ mol. The oxygen is smaller, so it runs out, and the reaction runs \qty{0.750}{mol} of times.

At the end there are $0.997 - 0.750 = 0.247$ mol of methane, \qty{0.750}{mol} of carbon dioxide and \qty{1.500}{mol} of water. In grams this is $3.97 + 33.01 + 27.02 = 64.00$ g. The start was $16.0 + 48.0 = 64.0$ g.
:::

In @fig:lim-methane-box you can count the same proportion with ten molecules. One molecule of methane in four finds no oxygen.

::: figure fig:lim-methane-box {fig=p1-03-methane-box width=1}
Four molecules of methane and six of oxygen, before and after. One methane is left over. Grey is carbon.
:::

::: pitfall pit:lim-flame (What a real flame does)
The table counts what the equation says, and a real flame that is short of oxygen does not keep to it. Part of the carbon gets only one oxygen atom, and carbon monoxide forms. It is a poison that you cannot see or smell. So a heater or a boiler in a house must always get enough fresh air. The table did not lie. It counted a reaction that is not the only one.
:::

This is why the makers of burners let another substance run out. A burner gets more air than the recipe asks for. The gas is then the limiting reactant, and oxygen is left over. How can a technician know how much air is too much? She puts a sensor into the chimney. In @fig:lim-chimney the oxygen that is left over is the message.

::: figure fig:lim-chimney {fig=p1-03-chimney width=0.86}
What is in the dry gas of a chimney when methane burns completely. At 1 the methane gets exactly the air that it needs. Calculated for air with 20.95 percent of oxygen, without the water.
:::

Try it. The sensor shows 4 percent of oxygen. Go from 4 on the upright axis to the red line, and then down. The burner gets about 1.2 times the air that it needs. Without the limiting reactant that number would say nothing at all.

## On purpose

When you cook, you do not want bread left over, or cheese. In chemistry people plan the rest. Often one reactant is dear and the other is cheap. Then the cheap one goes in excess, so that the dear one is used to the end.

A rocket is a stranger case. The large tank of the Space Shuttle had 616 tonnes of liquid oxygen and 103 tonnes of liquid hydrogen [@nasashuttle]. The reaction is $\ce{2H2 + O2 -> 2H2O}$. Which one was the limit?

The oxygen has the quotient $6.165\times10^{8}/31.998 = 1.93\times10^{7}$ mol, and the hydrogen $1.026\times10^{8}/(2 \times 2.016) = 2.54\times10^{7}$ mol. The oxygen is smaller, though it has six times the mass. For all the oxygen 78 tonnes of hydrogen would do. About a quarter of the hydrogen had no partner, as @fig:lim-rocket-tanks shows.

::: figure fig:lim-rocket-tanks {fig=p1-03-rocket-tanks width=1}
The load of the tank of the Space Shuttle in tonnes [@nasashuttle]. The dashed part of the hydrogen cannot burn, because the oxygen is gone. The split is calculated.
:::

Was it a mistake to carry 25 tonnes of gas that cannot burn? No. A rocket is pushed by the gas that leaves it, and light molecules leave faster than heavy ones. Hydrogen is the lightest molecule that there is. The part that does not burn still gets hot, and still pushes. The engineers did not want a perfect recipe. They wanted speed.

## From a box to an equation

Until now the equation came first. Turn it around. Somebody shows you a box before and after a reaction, and you have to find the equation. In @fig:lim-box-to-equation there are five molecules of carbon monoxide and two of oxygen before, and one molecule of carbon monoxide and four of carbon dioxide after.

::: figure fig:lim-box-to-equation {fig=p1-03-box-to-equation width=1 interactive=box-to-equation}
A box before and after, and no equation. The rows below are the table of this section, filled from the picture.
:::

Do not write down what you see in the boxes, as $\ce{5CO + 2O2 -> CO + 4CO2}$. The molecule that is left over did nothing. Take the change: four $\ce{CO}$ and two $\ce{O2}$ are gone, and four $\ce{CO2}$ are new. That is the recipe, and it can be made smaller. Divide by two:

$$ \ce{2CO + O2 -> 2CO2} $$

The equation is the middle row of the table, in the smallest whole numbers. The rest of the box is history.

::: check chk:what-is-left
1. A box has five $\ce{N2}$ and nine $\ce{H2}$. Make the table for $\ce{N2 + 3H2 -> 2NH3}$, when the reaction runs as often as it can.
2. Which row of the table must be in the proportion of the coefficients? Which rows need not be?
3. For glass 1, with 2.00 g of soda and 0.50 g of acid, how much soda is left at the end, in grams?
4. The sensor in a chimney shows no oxygen at all. Give two readings of this message. Which one is dangerous?
5. A friend finds 5.3 g of substances at the end of a table that began with 5.0 g. Is it a reaction that makes mass? What do you do?
:::
