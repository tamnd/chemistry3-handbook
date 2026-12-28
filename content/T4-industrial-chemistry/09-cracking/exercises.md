---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with one of two questions: "how far?" or "how fast?". Where a number is invented, the text says so.

## First steps

::: exercise exr:crk-bonds-of-propane {level=1 kind=context}
Propane has a chain of three carbon atoms. Breaking a bond between two of them costs 372 kJ/mol. A hydrogen at an end costs 423, and one in the middle 413 [@blanksby2003].

- *(a)* Which bond breaks first when propane gets hot, and which two radicals come out?
- *(b)* A hydrogen atom meets a propane molecule. Which hydrogen does it take more easily, and which radical is left?
- *(c)* There are six hydrogens at the ends and two in the middle. Why may the ends still give more radicals?
:::

::: exercise exr:crk-turn-propane {level=1 kind=computation}
Propane can become propene and hydrogen. This needs 125 kJ/mol. The disorder grows by about 130 J/(K mol), a round number of ours.

- *(a)* At which temperature does the reaction turn?
- *(b)* Compare with ethane. Which of the two needs the hotter tube?
- *(c)* Why is the disorder nearly the same for both?
:::

::: exercise exr:crk-half-life-820 {level=1 kind=data}
Use the model of @eq:crk-model-rate and @fig:crk-half-life-ladder.

- *(a)* Read the half-life at 820 °C from the figure, as well as you can.
- *(b)* Compute $k$ and the half-life at 820 °C.
- *(c)* How much ethane is left after 0.30 s, if the way back does not count?
- *(d)* Read from the figure at which temperature the half-life is one second.
:::

::: exercise exr:crk-hydrogen-of-a-tonne {level=1 kind=computation}
A plant makes 1.0 t of ethene from ethane.

- *(a)* How many moles of hydrogen come out with it by the equation, and how many kilograms?
- *(b)* Burning hydrogen gives 242 kJ/mol with the water as a vapour. How many gigajoules is that?
- *(c)* Is this enough for the heat of the reaction? What could still be lacking in a real furnace?
:::

::: exercise exr:crk-one-bar {level=1 kind=computation}
Ethane stands at 850 °C without steam, until nothing changes any more. No soot forms. $K = 3.49$ with pressures in bar.

- *(a)* Which share becomes ethene at 1 bar? Use @eq:crk-steam.
- *(b)* Which share at 4 bar?
- *(c)* A tank with this mixture has a pressure of 1 bar. What is the pressure of the hydrogen in it?
:::

## Two ideas

::: exercise exr:crk-gentle-furnace {level=2 kind=computation}
A plant runs its furnace gently. In one pass only 40 percent of the ethane reacts, but 90 percent of this becomes ethene. Compare with @fig:crk-ethane-goes-back. The numbers are invented.

- *(a)* How much fresh ethane does one tonne of ethene need?
- *(b)* How much gas has to go through the furnace, and how much goes round?
- *(c)* What does the gentle plant save, and what does it pay for that?
:::

::: exercise exr:crk-four-columns {level=2 kind=context views=true}
A gas holds methane, ethene, ethane, propene and butane. You want each of them pure. You have columns, and each one makes one cut. Use @fig:crk-ladder-of-boiling-points.

- *Curve:* write the five boiling points in order, with the gaps between them. Which gap is the smallest?
- *Picture:* draw four columns in a row. Write at each top and bottom what leaves there.
- *Particles:* draw what the *top* of the last column holds, the one with the smallest gap. Which strangers do you expect there?
- *Words:* why did you leave the smallest gap for a small stream?
:::

::: figure fig:crk-problem-propane {fig=t4-09-problem-propane width=0.9}
For @exr:crk-two-chains-of-propane. The Gibbs energy of two ways for propane, against the temperature, computed with $\Delta S$ = 130 J/(K mol) for both.
:::

::: exercise exr:crk-two-chains-of-propane {level=2 kind=derivation views=true}
Propane has two kinds of hydrogen. So it has two kinds of radicals, and two chains.

- *Mechanism:* draw the radical with its single electron on an *end* carbon, and cut the bond beside it. Which two products come out? The smaller radical then takes a hydrogen from a fresh propane. Write the sum of the turn.
- *Mechanism:* do the same for the radical with its electron on the *middle* carbon.
- *Curve:* one way needs 82 kJ/mol and the other one 125. Which line of @fig:crk-problem-propane belongs to which way? What do the lines say at 500 °C?
- *Symbols:* propane gives 42 kg of ethene and 16 kg of propene from 100 kg [@doeethylene2000]. How many molecules of ethene are that for each molecule of propene?
:::

::: exercise exr:crk-megawatts {level=2 kind=computation}
A plant makes one million tonnes of ethene from ethane in a year.

- *(a)* Which power in megawatts does the reaction itself take?
- *(b)* In a furnace 45 percent of the heat of the fuel goes into the reaction (our number). Which power does the fuel bring?
- *(c)* A home uses 10 kWh of electricity in a day (our number). How many homes would use as much as the reaction?
:::

::: exercise exr:crk-one-number-is-wrong {level=2 kind=data}
In the table of @sec:crk-four-feeds, 100 kg of ethane give 76 kg of ethene, 3 of propene, 2 of molecules with four carbon atoms, 6 of methane and 9 of hydrogen. Atoms do not get lost.

- *(a)* How many kilograms of hydrogen *atoms* are in 100 kg of ethane?
- *(b)* How many are in the products of the table? Take $\ce{C4H8}$ for the molecules with four carbon atoms.
- *(c)* Which number of the table is too large? What is the largest value it can have, if the other four are right?
- *(d)* The same report was read by many people. What does that tell you about tables?
:::

::: exercise exr:crk-check-a-sentence {level=2 kind=context}
Check a sentence. We invented it, but you can meet sentences like it: "Steam cracking wastes heat only because nobody has found a catalyst. With a good catalyst the plant would run at 400 °C and need no heat at all."

- *(a)* Which part of the sentence is about how *fast*, and which is about how *far*?
- *(b)* What can a catalyst change, and what not?
- *(c)* How much heat does the reaction need for one tonne, whatever the catalyst?
- *(d)* Write a true sentence that says what a catalyst could do for a cracker.
:::

## Three ideas

::: exercise exr:crk-how-much-steam {level=3 kind=derivation}
1 mol of ethane and $n$ mol of steam stand at a total pressure $P$.

- *(a)* Derive @eq:crk-steam from the pressures of the three gases.
- *(b)* Show that $x$ goes to 1 when $n$ grows without end, at any temperature.
- *(c)* How much steam do you need at 850 °C and 2 bar, so that 90 percent of the ethane can become ethene?
- *(d)* Somebody says: "Then take ten steam for each ethane." Name two things that this would cost.
:::

::: exercise exr:crk-best-moment {level=3 kind=derivation}
A feed A becomes B, and B becomes C. Both steps are of the first order, with $k_1$ and $k_2$, and nothing goes back. At the start there is only A. Then the share of B is
$$b = \frac{k_1}{k_1 - k_2}\left(\mathrm{e}^{-k_2 t} - \mathrm{e}^{-k_1 t}\right).$$

- *(a)* Show that B is largest at $t = \ln(k_1/k_2)/(k_1 - k_2)$.
- *(b)* Compute this time and the largest share for $k_1 = 10$ s⁻¹ and $k_2 = 0.80$ s⁻¹.
- *(c)* @fig:crk-stop-in-time has nearly the same two constants at 850 °C. There the top is at 0.23 s and at 69 percent. Which part of the truth is missing in your formula?
- *(d)* Both constants double. What happens to the best moment, and what to the largest share?
:::

::: exercise exr:crk-without-a-flame {level=3 kind=estimation}
A plant for one million tonnes of ethene a year wants to heat its furnaces with electricity.

- *(a)* Estimate the electric power. The reaction needs 4.9 GJ for each tonne, and the gas has to be heated too. Say what you add for that.
- *(b)* A wind turbine has 5 MW on its plate and gives 35 percent of it as a mean over the year (our numbers). How many turbines does the plant need?
- *(c)* The wind stops for a day, and the furnace must not cool. Name two ways out, and what each of them costs.
:::

::: exercise exr:crk-who-closes-first {level=3 kind=data}
The prices are invented, in dollars for one tonne: ethene 900, propene 800, molecules with four carbon atoms 700, hydrogen 1500, methane 200, the rest 400. Ethane costs 250 and naphtha 550. Take the yields of @fig:crk-feeds-and-yields, but 5.5 percent of hydrogen for ethane.

- *(a)* What are the products of one tonne of ethane worth, and those of one tonne of naphtha?
- *(b)* How much is left for each tonne of *ethene*, after the feed is paid?
- *(c)* The price of ethene falls to 600, and all the others stay. Who closes first?
- *(d)* Propene climbs to 1500 while ethene is at 600. Who gains more from this?
:::

::: exercise exr:crk-missing-propene {level=3 kind=estimation}
Suppose crackers that make 50 million tonnes of ethene a year change from naphtha to ethane. The 50 million are invented.

- *(a)* How much propene did they make before, and how much do they make after it?
- *(b)* How much propane would one need to make up for the missing propene, if 80 percent of it became propene?
- *(c)* What else is missing, besides propene?
:::

::: exercise exr:crk-rate-of-the-soot {level=3 kind=data}
In this chapter the rate of the soot is invented. How would one measure it? Somebody sends pure ethene through a hot tube of glass in a laboratory, thinned with much helium. These data are invented:

| Time in s | 0 | 0.10 | 0.20 | 0.30 | 0.40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ethene left at 800 °C, in percent | 100 | 97.1 | 94.3 | 91.5 | 88.9 |
| Ethene left at 850 °C, in percent | 100 | 92.3 | 85.2 | 78.7 | 72.6 |

- *(a)* Is the loss of the first order? Show it with a number or a drawing.
- *(b)* Find both rate constants, and the hill $E_\mathrm{a}$.
- *(c)* Is the hill higher or lower than the 272 kJ/mol of ethane? What follows for a plant that can choose its temperature?
- *(d)* In a tube of *steel* the numbers come out larger. What do you suspect?
:::
