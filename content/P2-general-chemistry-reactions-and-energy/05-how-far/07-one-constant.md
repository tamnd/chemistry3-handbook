---
title: Is the constant constant?
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. A program typed the numbers from a picture of the printed page, and it did so twice. The two typings agree. No person has compared them with the paper yet.

How much ammonia can you get? In 1923 A. T. Larson and R. L. Dodge answered this for a laboratory of the United States Department of Agriculture. They pressed nitrogen and hydrogen through an iron tube nearly five metres long and full of catalyst. The tube lay in a coil in a bath of melted salt (@fig:far-larson-tube). Behind it they measured the ammonia. Then they let the gas flow more slowly and measured again, until a slower flow changed nothing any more. They did it with a gas that brought too little ammonia, and with one that brought too much. Both came to the same end [@larson1923, pages 2919 to 2923]. You know this test from the ester in @sec:far-two-thirds.

::: figure fig:far-larson-tube {fig=p2-05-larson-tube width=1}
The measurement of 1923 as a scheme. The gas goes in with too little ammonia, or in another run with too much. Not to scale, and the number of turns is not from the paper.
:::

Before you compute: $K$ of one reaction should depend on the temperature and on nothing else. The pressure in the table goes from 10 to 100 atm. Do you expect the same constant in each row? Write down by how many percent it may change before you stop believing in the law.

::: lab lab:far-one-constant (Twenty-eight mixtures of ammonia) {kind=data data=larson-dodge-1923}

**The numbers.** The table has the percentage of ammonia at equilibrium [@larson1923, Table I].

| Temperature, °C | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: |
| 325 | 10.38 | | | |
| 350 | 7.35 | 17.80 | 25.11 | |
| 375 | 5.25 | 13.35 | 19.44 | 30.95 |
| 400 | 3.85 | 10.09 | 15.11 | 24.91 |
| 425 | 2.80 | 7.59 | 11.71 | 20.23 |
| 450 | 2.04 | 5.80 | 9.17 | 16.35 |
| 475 | 1.61 | 4.53 | 7.13 | 12.98 |
| 500 | 1.20 | 3.48 | 5.58 | 10.40 |

The authors think that no constant from this table is wrong by more than 3 percent, and that most are much better. The temperature is good to 0.5 °C.

**Your work.** Put the pressure in atm into @eq:far-ammonia-part, as they did. This changes the size of $\sqrt{K}$ by 1 percent and no conclusion.

1. **Your constants.** Compute $\sqrt{K}$ for the column of 10 atm. At 325 °C it is $0.1038/(0.8962^2 \times 0.325 \times 10) = 0.0398$. With a spreadsheet, do all 28.
2. **Their constants.** The authors print these for 10 atm, from the top down: 0.0401, 0.0266, 0.0181, 0.0129, 0.00919, 0.00659, 0.00516, 0.00381. Divide each of yours by theirs. Do the quotients lie on both sides of 1?
3. **Find the reason.** Their gas was 76.2 percent hydrogen, 23.5 percent nitrogen and 0.3 percent argon. How does it differ from the gas of @eq:far-ammonia-part? Which difference matters more?
4. **The pressure.** Divide $\sqrt{K}$ at 100 atm by $\sqrt{K}$ at 10 atm, for each temperature from 375 °C on. Compare with the 3 percent, and with the number that you wrote down.
5. **The heat.** Plot $\ln K = 2\ln\sqrt{K}$ against $1/T$ for 10 atm, with $T$ in kelvin. The slope is $-\Delta H^\circ/R$. Give $\Delta H^\circ$ with its standard error.
6. **A forecast.** Fit the line again without the row of 325 °C. Which percentage does it give there? Then follow the line of all eight rows to 25 °C. The table of @sec:far-cold-far has $K = 5.8\times10^5$.

:::

Do your own sums first. From here on the page tells what comes out.

## A difference with a direction {#sec:far-lab-direction}

Your constants are all too small, by half a percent to one percent. @fig:far-larson-one-side has the 28 quotients. Chance would throw some up and some down. A difference that always has the same sign has a cause.

::: figure fig:far-larson-one-side {fig=p2-05-larson-one-side width=0.8}
Constants from the percentages, divided by the constants that the authors print. Above: computed for one part of nitrogen and three of hydrogen. Below: for the gas that they had.
:::

The cause is in the gas. It has a little too much hydrogen, and this makes only 0.1 percent. The argon does the rest. Three parts in a thousand take part in nothing, but they carry their share of the pressure. In $\sqrt{K}$ the pressures of nitrogen and hydrogen stand with the powers 1/2 and 3/2, so 0.3 percent becomes twice as much, 0.6 percent. The two together explain most of the shift. Then 0.2 percent is left on average, again nearly all on one side. The article gives the parts of the gas to a tenth of a percent, and that is rough enough to hide it: with 0.25 percent of argon in place of 0.3 the average is nearly zero.

You could have been content with "it agrees to one percent", and then you would not have seen the argon. The gas itself was found in this way. Lord Rayleigh weighed nitrogen from the air and nitrogen made from ammonia, and the second was always lighter, in the end by one part in 200. That was far more than his errors. He looked for the cause together with William Ramsay, and it was a gas that nobody knew [@rayleigh1904, page 91].

## The law bends a little {#sec:far-lab-bend}

From 10 to 100 atm $\sqrt{K}$ grows by 3 to 11 percent, and it grows at each temperature. In @fig:far-larson-points you see the same thing in the percentages. The curves carry the constants of 10 atm up to 100 atm, and the last points lie above them.

::: figure fig:far-larson-points {fig=p2-05-larson-points width=1}
Ammonia at equilibrium against the pressure. The points are the measurements of 1923. Each curve has one constant, the one of its point at 10 atm.
:::

The errors of the authors do not explain this. A wrong thermometer would move all four values of a row together. So $K$, as we compute it from the pressures, is only nearly constant. It is a good law for thin gases, and at 100 atm the molecules are no longer far apart. They attract each other, ammonia most of all. P3 replaces the pressure by a quantity that takes this into account.

Is a law that fails by 10 percent a bad law? The pressure went up ten times. @eq:far-ammonia-part foresees 24.0 percent of ammonia at 400 °C and 100 atm from a value taken at 10 atm, and 24.9 percent were there. An engineer can plan with that.

## The slope and what it means {#sec:far-lab-slope}

The line for 10 atm gives $\Delta H^\circ = -103.0 \pm 0.7$ kJ/mol, for two moles of ammonia. @fig:far-larson-log has the points, the line, and under it what the line leaves over.

::: figure fig:far-larson-log {fig=p2-05-larson-log width=0.9}
Above: $\ln K$ against $1/T$ for 10 atm, with the best straight line. Below: the points less the line. The error of 3 percent in $\sqrt{K}$ would be 0.06 here.
:::

The table for 25 °C says −92.2 kJ/mol. The difference is 15 times the standard error, and nobody made a mistake. The table speaks about 25 °C and the slope about the middle of the measured range, 410 °C. Four moles of gas take up more heat for each kelvin than the two moles of ammonia that come from them. So the hot gases lie higher above the hot ammonia than the cold ones do above the cold. With the heat capacities of the table [@wagman1968] for 25 °C, 35.06 J/(mol K) for ammonia, 29.12 for nitrogen and 28.82 for hydrogen, you get
$$ \Delta C_p = 2 \times \qty{35.06}{} - \qty{29.12}{} - 3 \times \qty{28.82}{} = \qty{-45.5}{}\ \text{J/(mol K)}. $$ {#eq:far-lab-capacity}
Over 385 K this makes 17.5 kJ/mol. That is even more than the 10.8 that we need, because the heat capacity of ammonia grows when it gets hot. The sign and the size fit.

**The forecast.** Without its first row the line gives 10.47 percent at 325 °C, and 10.38 were measured. One step beyond the points works well. The long way to 25 °C does not: the line of all eight rows arrives at $K = 1.8\times10^6$, three times too high. This is the other side of what happened in @sec:far-cold-far, where the way went from the cold to the hot. A straight line knows nothing about the bend outside its own points.

## What this table cannot tell you

It has no value below 325 °C, where the most ammonia waits. There the catalyst was too slow, and a gas that does not change looks the same as a gas at rest. That is why the authors came from both sides.

And all of it comes from one laboratory and one apparatus. If the bath was two degrees warmer at the thermometer than at the catalyst, each row is wrong in the same direction, and no repeat in that room would show it.
