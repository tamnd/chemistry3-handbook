---
title: Hot and thin
---

The chain says how ethane breaks. It does not say how far. Ethene and hydrogen can also go back to ethane, and in a cold gas they do so nearly to the end. Two things push the reaction to the right, and a cracker uses both: it is hot, and its gas is thin.

## Where it turns {#sec:crk-where-it-turns}

The reaction needs heat, 136.9 kJ for each mole of ethane. In return there is more disorder, because one molecule becomes two. At a low temperature the heat decides, and at a high temperature the disorder does. Somewhere between them it turns.

::: example ex:crk-where-it-turns (The temperature where it turns)
*The question.* From which temperature on can ethane at 1 bar become mostly ethene? And when would ethene go one step further, to ethyne?

*The plan.* The Gibbs energy of the reaction is zero at $T_1 = \Delta H/\Delta S$, if we take both as constant. The heats and the entropies at 25 °C are in the tables of the project.

*The first step.* $\ce{C2H6 -> C2H4 + H2}$ has $\Delta H = 136.9$ kJ/mol and $\Delta S = 219.6 + 130.7 - 229.6 = 120.6$ J/(K mol). So

$$T_1 = \frac{\qty{136900}{}}{\qty{120.6}{}}\ \text{K} = 1135\ \text{K} = 862\ \text{°C}.$$

*The second step.* $\ce{C2H4 -> C2H2 + H2}$ has 174.5 kJ/mol and 112.1 J/(K mol), which gives 1557 K, or 1284 °C.

*Is that good enough?* Not for the first step. $\Delta H$ and $\Delta S$ grow a little on the way up, because ethene and hydrogen together take up more heat than ethane does. With the heat capacities of the tables [@linstrom2026] they are 143.9 kJ/mol and 134.8 J/(K mol) at 800 °C, and this gives 1067 K, or 794 °C. So the simple number is nearly 70 degrees too high. From here on we count with the better one.

*Look back.* A cracker works at about 850 °C. That is above the first turn and far below the second. So it can make much ethene, and only a little ethyne comes with it.
:::

This is why the tube has to glow. The heat is not only there to make the reaction *fast*. Below 700 °C the reaction could not go far enough, however long one waits. A catalyst would not help with this. It makes the way shorter and leaves the end where it is (@sec:cat-same-ends).

## One becomes two {#sec:crk-thin}

@fig:crk-how-far-ethane-goes shows how far ethane can go when it has all the time in the world.

::: figure fig:crk-how-far-ethane-goes {fig=t4-09-how-far-ethane-goes width=1 interactive=slide-the-steam}
The share of the ethane that can become ethene, against the temperature, at 2 bar. The upper curve has one molecule of steam for each molecule of ethane. Computed from the tables of heat and entropy, with ethene and hydrogen as the only products.
:::

At 850 °C and 2 bar it is 73 percent. The steam takes no part in the reaction, and still the curve with steam is higher. Why?

Think of an ethene and a hydrogen that could go back to ethane. They have to *meet*. In a thick gas they meet often, and in a thin gas seldom. The ethane needs no partner to break. So a thin gas breaks more, and joins less (@fig:crk-thin-gas-breaks-better).

::: figure fig:crk-thin-gas-breaks-better {fig=t4-09-thin-gas-breaks-better width=1}
Twelve molecules of ethane at 850 °C: in a small box, in a box four times as large, and in this box filled up with steam. How many have broken is computed for the equilibrium and rounded to whole molecules. For ethene and hydrogen, steam is as good as empty space.
:::

There are two ways to make a gas thin. One can work at a low pressure. Or one can fill it up with something that does not react. A pressure below that of the air would draw air into a red-hot tube full of fuel through every leak, and nobody wants that. So the plant fills up with steam. In the cooler the steam turns to water, and the water is easy to take away. Nitrogen would do the same for the equilibrium, but then somebody would have to get the nitrogen out again.

::: example ex:crk-steam (How much does steam help?)
*The question.* At 850 °C the constant of the equilibrium is $K = 2.24$, with pressures in bar. How far can ethane go at 2 bar, without steam and with one steam for each ethane?

*The plan.* Begin with 1 mol of ethane and $n$ mol of steam. When the share $x$ has reacted, there are $1 - x$ of ethane, $x$ of ethene, $x$ of hydrogen and $n$ of steam, together $1 + x + n$. The pressure of each gas is its share of the total pressure $P$. So

$$ K = \frac{x^2}{(1 - x)(1 + x + n)}\cdot\frac{P}{1\ \text{bar}}. $$ {#eq:crk-steam}

*Without steam.* With $n = 0$ the two brackets give $1 - x^2$. Then $x^2 = K/(K + 2) = 2.24/4.24 = 0.528$, and $x = 0.73$.

*With one steam.* With $n = 1$ we get $4.24\,x^2 + 2.24\,x - 4.48 = 0$. The positive answer is $x = 0.80$.

*Look back.* The gain is seven of a hundred molecules. That looks small, but a large plant would have to send these seven round again and heat them again. At 700 °C the steam lifts the share from 31 to 39 percent, which is a quarter more.
:::

Real plants do not use the same steam for all feeds. For ethane they take about 0.3 kg of steam for each kilogram, which is half a molecule for each molecule. For heavy oil it is up to 3 kg [@doeethylene2000]. The equilibrium of ethane does not explain that. There is a second reason for the steam, and it is soot.

> **What steam does, and what it does not do.** It thins the gas. It brings heat with it. And it slows down the soot on the wall, because hot steam eats some of the carbon: $\ce{C + H2O -> CO + H2}$. The gas that is made there is carbon monoxide. Nobody can see or smell it, and it kills. A detector for it belongs in each home that burns something [@epaco2026].

## The end of the line {#sec:crk-end-of-the-line}

Is 73 percent the last word, then? For @fig:crk-how-far-ethane-goes we allowed two products, ethene and hydrogen. But the atoms could do something else. Ethene can fall apart into its elements:

$$\ce{C2H4(g) -> 2 C(s) + 2 H2(g)}.$$

This gives 52.3 kJ/mol *off*, and there is more disorder afterwards. Both point the same way. So this reaction goes downhill at every temperature, in the hot tube and also in a cold steel bottle.

> **The deepest valley.** At 850 °C and 1 bar, ethene with hydrogen lies about as high as the ethane it came from. Carbon with hydrogen lies about 110 kJ/mol lower. Both are counted with the heats and entropies of 25 °C. If equilibrium had the last word, a cracker would make soot and hydrogen, and nothing else.

Then why is there ethene at all? Because the way to the soot is slow. In the cold bottle it is so slow that nobody ever sees it. In the tube it is slow *for a quarter of a second*. The next section starts the clock.

::: check chk:hot-and-thin
1. Which of the two would you take to get more ethene from ethane: a higher or a lower pressure? Say why with the word "meet".
2. Steam does not stand in the equation. How can it move the equilibrium?
3. A friend has a catalyst that makes the reaction a thousand times faster at 500 °C. Read @fig:crk-how-far-ethane-goes. Will he get much ethene?
4. Ethane at 850 °C and 1 bar, without steam: is the share larger or smaller than 73 percent?
:::
