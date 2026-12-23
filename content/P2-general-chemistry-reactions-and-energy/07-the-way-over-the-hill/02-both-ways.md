---
title: Both ways
---

Twice the yeast: twice the oxygen, or the same oxygen in half the time? The oxygen comes out of the peroxide, and the amount of peroxide has not changed. In 20 mL of the 3 percent solution are 17.6 mmol of it, and they can give 8.8 mmol of oxygen, about 210 mL of gas at 20 °C. No yeast can get out more. Twice the yeast has twice the catalase, so the foam comes twice as fast (@fig:cat-same-end-faster). If you wrote "the same oxygen in half the time", you were right. In @lab:cat-yeast you weigh the oxygen of four cups, with safety glasses on and the cups open.

::: figure fig:cat-same-end-faster {fig=p2-07-same-end-faster width=0.8}
Oxygen from 20 mL of 3 percent peroxide. The curves are computed, and the half-lives of 20 s and 10 s are chosen. The dots mark one half of the peroxide. A foam also holds air and loses gas, so its height is only a rough measure of these curves.
:::

That was easy, because this reaction runs until nothing is left. Many reactions do not. They stop part of the way, at an equilibrium. Could a good catalyst push such a reaction further?

## A reaction that stops part of the way {#sec:cat-part-way}

Chemists have heated hydrogen and iodine in a closed bulb of glass:
$$ \ce{H2 + I2 <=> 2HI}. $$
Max Bodenstein measured both directions in the 1890s. At 700 K his rate constants are, in our units, $k_\mathrm{f} = 0.0321$ L/(mol s) for the way to $\ce{HI}$ and $k_\mathrm{r} = 0.000579$ L/(mol s) for the way back [@hinshelwood1929]. At equilibrium the two rates are equal, so
$$ k_\mathrm{f}[\ce{H2}][\ce{I2}] = k_\mathrm{r}[\ce{HI}]^2, \qquad K = \frac{[\ce{HI}]^2}{[\ce{H2}][\ce{I2}]} = \frac{k_\mathrm{f}}{k_\mathrm{r}} = \frac{\qty{0.0321}{}}{\qty{0.000579}{}} = 55. $$ {#eq:cat-k-ratio}

With equal amounts of hydrogen and iodine at the start this means that 79 percent of the iodine ends up in $\ce{HI}$. It does not matter from which side you come. If the bulb holds nothing but $\ce{HI}$ at the start, the $\ce{HI}$ falls apart until the same 79 percent are left. @fig:cat-both-sides shows both roads to the one end. In (b) both rate constants are ten times as large. The curves are steeper, and they meet at the same height.

::: figure fig:cat-both-sides {fig=p2-07-both-sides width=1}
The bulb at 700 K, filled from either side: 0.0100 mol/L each of hydrogen and iodine, or 0.0200 mol/L of $\ce{HI}$. Computed from the rate constants of Bodenstein. From hydrogen and iodine, nine tenths of the way take 152 min in (a) and 15 min in (b).
:::

But here we made both constants ten times as large by hand. Must a real catalyst do that? Could it not help the way there more than the way back?

## Why it cannot help one side {#sec:cat-one-side}

Suppose it could. @fig:cat-k-unchanged-table does the sum. If only $k_\mathrm{f}$ grew a thousand times, $K$ would grow a thousand times too, from 55 to 55,000. Nearly all of the iodine would end up in $\ce{HI}$.

::: figure fig:cat-k-unchanged-table {fig=p2-07-k-unchanged-table width=0.8}
Three cases at 700 K. The rate constants are in L/(mol s). Only the first two can be.
:::

What is wrong with that? Think of any reaction of gases in which two small molecules join into a big one. Imagine the mixture in a cylinder under a piston that carries a weight, at equilibrium. Now suppose we own a catalyst that moves the equilibrium toward the big molecules. Push it in. Small molecules join, there are fewer molecules, and the piston sinks. Pull it out. The mixture goes back to its old equilibrium, there are more molecules, and the piston rises with its weight. Push, pull, push, pull: @fig:cat-perpetual-machine is an engine. It lifts weights for ever, it burns nothing, and it takes its heat from the air of one room.

::: figure fig:cat-perpetual-machine {fig=p2-07-perpetual-machine width=1}
The engine that cannot be. The plate at the side is the imagined catalyst. Count the atoms: there are nine in each cylinder.
:::

This is what the second law of Chapter 4 forbids (@law:why-second-law). Heat from one room at one temperature does not turn into work in a machine that runs in circles. So no such catalyst exists, and we know it without testing a single one [@hinshelwood1929]. The same argument says something about the rates.

::: derivation der:cat-same-k (Each path keeps the same balance) {lean="none: the claim about each path is physics, and the rest is one cancelled factor"}
Let the old path have the constants $k_\mathrm{f}$ and $k_\mathrm{r}$, and the path with the catalyst $k_\mathrm{f}'$ and $k_\mathrm{r}'$. In the bulb without a catalyst, the equilibrium is at $K = k_\mathrm{f}/k_\mathrm{r}$. Now put the catalyst in. The equilibrium does not move, so at these same concentrations the new path must also have equal rates both ways:
$$ \frac{k_\mathrm{f}'}{k_\mathrm{r}'} = \frac{k_\mathrm{f}}{k_\mathrm{r}} = K. $$
With both paths open, the constants add up, and the ratio is
$$ \frac{k_\mathrm{f} + k_\mathrm{f}'}{k_\mathrm{r} + k_\mathrm{r}'} = \frac{K k_\mathrm{r} + K k_\mathrm{r}'}{k_\mathrm{r} + k_\mathrm{r}'} = K. $$
A catalyst that makes the way there a thousand times faster makes the way back a thousand times faster too.
:::

@fig:cat-each-path shows a mixture at equilibrium, with one arrow for each molecule that crosses in a short time.

::: figure fig:cat-each-path {fig=p2-07-each-path width=1}
(a) The old path is balanced, and the new one is balanced too, with three times the traffic. (b) Here the new path carries more one way than back. The amounts would drift away from $K$, and that is the machine of @fig:cat-perpetual-machine.
:::

There is a shorter way to the same result. $K$ follows from $\Delta G^\circ$, which is a difference between the products and the starting substances. The catalyst is neither. It has no place in the formula.

On the energy profile this is easy to see. @fig:cat-both-barriers-fall has the numbers for hydrogen iodide. In the gas the hill is 184 kJ/mol high, seen from $\ce{HI}$. On a gold wire it is 105, so it is 79 lower. The two valleys stay where they are. Then the hill, seen from the other side, must be 79 lower as well.

::: figure fig:cat-both-barriers-fall {fig=p2-07-both-barriers-fall width=1}
One new top for both directions, in kJ/mol. The numbers 167, 184 and 105 were measured [@hinshelwood1929]. The 88 follows from them. The step between the valleys is a small difference of two large numbers, so it is rough. The curves are drawn.
:::

::: pitfall pit:cat-more-product (More product with a catalyst)
"With a catalyst you get more product." You often do, after one hour. After one hour the slow mixture is not done yet. Wait long enough, and both have the same amount. In @fig:cat-both-sides compare the two graphs at 60 min and then think of the next day.
:::

## Does the experiment agree? {#sec:cat-end-tested}

An enzyme is a good test, because it can bring a slow reaction to its end from both sides. Bayliss in 1913 and Bourquelot in 1914 did this with enzymes that split sugar compounds. They started once from the compound and once from its parts, and reached the same mixture [@haldane1930, page 2].

There was one famous exception. In 1907 Dietz let an ester react with water. With an acid as the catalyst, 14.5 percent of the ester had split at the end. With an enzyme from the pancreas it was 25 percent, and he reached both ends from both sides. Two catalysts, two equilibria! Must the second law go?

J. B. S. Haldane looked for the cause 23 years later, and his guess is a lesson in itself [@haldane1930, page 3]. When the ester splits, it gives butyric acid, an acid with four carbon atoms. In the strongly acid mixture this stays whole. The solution with the enzyme is neutral, and there much of the acid gives its proton away and becomes an ion. The ion does not take part in the way back. So the two flasks did not hold the same reaction (@fig:cat-acid-gives-away). Haldane wanted the experiment done again with this in mind.

::: figure fig:cat-acid-gives-away {fig=p2-07-acid-gives-away width=1}
What Dietz measured at the end, and the guess of Haldane about the cause. In (b) the acid leaves the balance as an ion, so more of the ester has to split.
:::

Keep this case for the day when a catalyst seems to move an equilibrium. Ask first what else changed: the acidity, the temperature, or the amount. A catalyst that is there in a large amount can also bind a good part of one substance, and then that substance is missing from the balance.

## What a catalyst can do for you {#sec:cat-choose}

If the end is fixed, why does industry pay for catalysts? There are three good reasons.

The first is time. A mixture that needs a thousand years has no end that you will see.

The second is temperature. Without a catalyst, heat is the only way to make a slow reaction fast. But heat moves $K$, as Chapter 4 showed for reactions that give out heat: the hotter, the less product. A catalyst gives you the rate at a lower temperature, where $K$ is better. In this way you do get more product. It comes from the temperature, not from the catalyst.

The third is choice. Often a substance can react in two ways, and a catalyst can open a path for only one of them.

::: example ex:cat-select (From 1 percent to 99.99)
A substance A turns into B and into C. Without a catalyst 99 percent become B and 1 percent becomes C. A catalyst makes only the way to C a million times faster. How much C do you get [@haldane1930, page 2]? The parts go with the rates, 99 to 1 before and 99 to 1,000,000 after:
$$ \frac{\qty{1000000}{}}{\qty{1000000}{} + \qty{99}{}} = \qty{0.9999}{}. $$
Now 99.99 percent is C.
:::

@fig:cat-choice counts it for 100 molecules.

::: figure fig:cat-choice {fig=p2-07-choice width=0.8}
What 100 molecules of A become. Rings are B and full dots are C. With the catalyst you would need 10,000 molecules to find one B.
:::

This is no conflict with what we said before. We stop when A is used up, long before B and C reach their own equilibrium with each other. The end of that long road is still the same. But nobody waits for it, and a living cell least of all. The same sugar becomes alcohol in yeast and lactic acid in a tired muscle, and the enzymes of the two cells make the choice.

So far the catalyst has been a tunnel, a thing that stands there. In truth it takes part. What does it do inside the reaction, and how does it get out again?

::: check chk:both-ways
1. In the bulb at 700 K a catalyst makes $k_\mathrm{f}$ equal to 3.21 L/(mol s). How large is $k_\mathrm{r}$ now, and how large is $K$?
2. A path with a catalyst has a hill of 60 kJ/mol. The reaction gives out 25 kJ/mol. How high is the hill on the way back?
3. You find a catalyst that makes water and oxygen into hydrogen peroxide in the dark, at room temperature, from nothing else. Should you buy it? Use the sign of $\Delta G^\circ$.
4. A factory runs a reaction that gives out heat. With a new catalyst it can work at 400 °C and not at 550 °C, and it gets more product. A visitor says: "So the catalyst moved the equilibrium." What do you answer?
:::
