---
title: Round once, at the end
---

A cube of metal has an edge of 1.24 cm and a mass of 5.15 g. Which density does it have? Two students compute it, and one of them has a taste for tidy numbers. (The cube is invented, and so are the students.) Their answers are 2.70 and 3.1 g/cm³. A table of metals would send them to two different places.

Neither of them made a slip on the calculator. One rounded each number as soon as it appeared, and the other waited until the end.

## A chain of tidy numbers {#sec:rep-chain}

::: example ex:rep-round-early (One cube and two ways to compute)
The edge is 1.24 cm and the mass is 5.15 g, with standard uncertainties of 0.01 cm and 0.01 g. Find the density, first with all digits and then with two digits after every step.

1. *All digits.* The volume is $1.24^3 = 1.906624$ cm³. The density is $5.15/1.906624 = 2.7011$ g/cm³.
2. *Two digits after every step.* The edge becomes 1.2 cm. A face has $1.2 \times 1.2 = 1.44$, so 1.4 cm². The volume is $1.4 \times 1.2 = 1.68$, so 1.7 cm³. The mass becomes 5.2 g, and $5.2/1.7 = 3.06$, so 3.1 g/cm³.
3. *The uncertainty.* The edge is uncertain by 0.81 percent. It enters three times, always with the same error, so the volume is uncertain by 2.4 percent. The 0.2 percent of the mass adds almost nothing. That makes 0.066 g/cm³.

The result is 2.70 ± 0.07 g/cm³, with the standard uncertainty behind the ±. The tidy way ended six of these uncertainties away.
:::

Look at the first step of the second way. It took 0.04 cm from the edge, and that is 3 percent. The volume has the edge three times, so it lost 9 percent before anybody had divided by anything. Four more roundings came after it. Three of them pushed the density further up, and one, from 1.68 to 1.7, pulled it back by 1 percent. In the end it is 15 percent too high. In another chain more of the errors might have cancelled. This is the bad thing about it: you never know which kind of chain you have. @fig:rep-round-early has both roads.

::: figure fig:rep-round-early {fig=f3-07-round-early width=1}
The same cube on two roads. The upper road keeps all digits and rounds once. The lower one rounds each number to two digits. The red-brown numbers have lost something.
:::

## How many spare digits are enough? {#sec:rep-spare-digits}

You cannot write down endless digits, and you do not have to. @eq:rep-rounding says how much one rounding costs. If you round $k$ times on the way to a result, each time to a step $d$ in units of the result, the squares of all $k$ costs add:

$$ u_\mathrm{total} = u\,\sqrt{1 + \frac{k}{12}\left(\frac{d}{u}\right)^2}. $$ {#eq:rep-many-roundings}

Take a step of a tenth of the uncertainty, $d = u/10$. Twelve roundings make the doubt larger by half a percent. A hundred of them make it larger by 4 percent. So one digit more than the final result will get is enough for nearly any computation by hand, and with two you can forget the matter (@fig:rep-cost-of-many).

::: figure fig:rep-cost-of-many {fig=f3-07-cost-of-many width=0.85}
How much larger the doubt becomes after many roundings on the way, for steps as large as $u$, half of $u$, and a tenth of $u$. With a hundredth of $u$ the line could not be told from the axis.
:::

But this holds only if the errors of rounding do not know of each other. When the same rounded number is used again and again, as the edge of the cube was, its error comes back each time with the same sign. Then the costs themselves add, and not their squares. A number that you use often, such as a molar mass or the factor of a solution, deserves its two spare digits most of all.

In practice you let the machine do it. A cell of a spreadsheet keeps about 15 digits, whatever it shows. When you tell it to show two decimals, only the picture changes. The digits get lost when a person reads the picture, writes 1.24 on paper and types it into the next sheet. If a number has to travel, let the next cell point to the first one. A handbook of several American agencies on the measurement of radioactivity says it in half a line: only final results should be rounded [@marlap2004, 19.3.9].

A second trap is to round twice. A volume of 20.8446 mL becomes 20.845 today and 20.85 tomorrow. In one step it would be 20.84. The difference is small, but it goes in the same direction each time this happens.

The raw reading is no exception to all this. Write down what the instrument shows, with the zero at the end. A burette that is read to 0.05 mL gives 20.90 mL and not 20.9.

## What rounding does to a list {#sec:rep-rounded-lists}

So far one number was rounded. It gets worse when a whole list is rounded before anybody looks at its scatter.

Youden's rod has 100 results, from 0.062 to 0.082 percent of magnesium [@youden1984, Table 6]. They were written down in steps of 0.001. Suppose that a tidy person had cut them to two decimals, because "percent with two decimals is good enough". @fig:rep-rounded-to-steps has both lists.

::: figure fig:rep-rounded-to-steps {fig=f3-07-rounded-to-steps width=0.85}
The hundred results of the rod, one dot for each. Above, in the steps of the report. Below, after rounding to two decimals. The triangles are the means.
:::

Three heaps are left, and 85 of the 100 results are in one of them. The mean has moved from 0.0678 to 0.0691 percent. One reason is the trap that you have already met: nine results stood at 0.065, and all nine went up. The shift looks like little until you compare it with what the mean had been worth: its standard uncertainty was 0.0003 percent, so rounding has moved it by more than four of them. The standard deviation went up from 0.0030 to 0.0038. If all results had been a little closer together, they would have fallen into one heap, and it would have been zero.

Why was the first list good enough, although it was rounded too? Its steps are a third of the standard deviation. The readings fall now on one side of a step and now on the other, and in the mean the roundings cancel. With steps of 0.01 they do not get the chance. The result is simple to remember: *the steps of a list must be smaller than its scatter*. So the readings themselves decide how fine that is, and half a standard deviation is safe.

::: check chk:round-once
1. Five titrations of vinegar need 20.90, 20.85, 20.85, 20.80 and 20.95 mL. A sheet shows the mean 20.87, the standard deviation 0.0570088 and the standard uncertainty 0.0254951. Write the result. What would have come out for the uncertainty if somebody had rounded $s$ to 0.06 first?
2. A friend rounds 7.3449 to 7.345, a day later to 7.35, and for the report to 7.4. What should stand in the report, if it has room for one decimal?
3. You add 48 masses, and each was rounded to 0.1 g. Which standard uncertainty have the roundings brought into the sum? How far could they push it in the worst case?
4. "I give all eleven digits, so nothing can get lost." What do you answer?
:::

The number is now ready to go out. It will hardly travel by itself. It goes into a table with others, or it becomes a point in a graph.
