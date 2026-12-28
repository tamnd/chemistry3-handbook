---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with the question "what is on both sides?". If nothing else is said, the temperature is 25 °C, $RT$ is 2.48 kJ/mol, the sea has 35 g/L and 26 bar, and 1 kWh is 3.6 MJ. The text says which numbers are invented.

## First steps

::: exercise exr:mbr-parts {level=1 kind=computation}
An ideal mixture is split into pure parts. How much work does one mole of it take at least?

- *(a)* Two substances with equal parts.
- *(b)* Three substances with equal parts.
- *(c)* 90 percent of one and 10 percent of another.
- *(d)* Which of the three is the dearest, and why is it not (c)?
:::

::: exercise exr:mbr-three-pressures {level=1 kind=computation}
The water of a salty well has 5 g/L of salt and an osmotic pressure of 4 bar. A membrane for such water has $A$ = 3.0 L/(m² h bar) and $B$ = 0.20 L/(m² h). The numbers are invented.

- *(a)* How much water comes through each square metre at 3, 8 and 14 bar? What does the first answer mean?
- *(b)* How much salt is in the fresh water at 8 and at 14 bar? Leave out the salt on the fresh side, as in @ex:mbr-flux.
- *(c)* How many square metres do you need for 600 L in an hour at 14 bar?
- *(d)* Draw the line of the flow. Where does it cross zero, and how does it differ from the line of the sea in @fig:mbr-push-against-the-salt?
:::

::: exercise exr:mbr-read-exit {level=1 kind=data views=true}
@fig:mbr-problem-front shows the exit of a bed of 1.5 m. The curve is invented.

- *(a)* *Curve:* When is the exit at 5 percent of the entry, when at half, and when at 95 percent?
- *(b)* *Symbols:* How fast does the middle of the front walk? How long is the front, from 5 to 95 percent?
- *(c)* Which share of the bed is used if you change at 5 percent?
- *(d)* *Particles:* Draw a row of seats for the bed at 24 hours. Mark the full ones, the empty ones and the part between them.
:::

::: figure fig:mbr-problem-front {fig=t2-12-problem-front width=1}
For @exr:mbr-read-exit. The concentration at the exit of a bed of 1.5 m, as a share of the one at the entry.
:::

::: exercise exr:mbr-well {level=1 kind=computation}
A litre of water from another well has 3.0 g of table salt in it, and nothing else. Table salt has 58.44 g/mol.

- *(a)* How many moles of particles are in the litre?
- *(b)* How large is $\Pi$, if the solution is ideal?
- *(c)* How much work does the first cubic metre of fresh water take at least, in kWh?
- *(d)* How many times less is this than for the sea?
:::

::: exercise exr:mbr-how-much-holds {level=1 kind=computation}
A bed has 500 kg of the zeolite from @fig:mbr-loading-curves. A dry gas at 21 °C has carbon dioxide with a pressure of 0.12 bar. Leave out the nitrogen that sits down as well.

- *(a)* How many moles of carbon dioxide does the full bed hold? How many kilograms is this? The zeolite holds 2.83 mol/kg at this pressure.
- *(b)* Then the bed is warmed to 100 °C, and pure carbon dioxide leaves it at 1 bar. The zeolite then still holds 1.90 mol/kg. How much has come out?
- *(c)* What share of the full load comes back?
- *(d)* What could you change to get more back?
:::

## Two ideas at once

::: exercise exr:mbr-top-of-the-curve {level=2 kind=derivation}
For two substances the least work is $W = RT\left(x\ln\frac1x + (1-x)\ln\frac1{1-x}\right)$. @fig:mbr-least-work-curve shows it.

- *(a)* Take the derivative with respect to $x$, and show that the curve has its top at $x = \frac12$.
- *(b)* Divide $W$ by $x$. What does the result mean?
- *(c)* Show that for a small $x$ the price of (b) is close to $RT\left(\ln\frac1x + 1\right)$. How well does this fit for 1 percent?
- *(d)* @eq:mbr-first-drop has no "+ 1". Where does it come from?
:::

::: exercise exr:mbr-half-the-film {level=2 kind=computation}
*Which resistance?* A plant wants 40 L/(m² h) from the sea. The membrane has $A$ = 1.0 L/(m² h bar), and the film has $k$ = 86.4 L/(m² h).

- *(a)* How high is the pile factor $\mathrm e^{J/k}$, and what is the osmotic pressure at the wall?
- *(b)* Which pressure does the plant need?
- *(c)* A better net makes the film half as thick. Which pressure is needed now?
- *(d)* In place of the net you buy a membrane with $A$ = 2.0. Which pressure is needed now?
- *(e)* Which of the two is the better buy at this flow, and at which kind of flow would the answer turn round?
:::

::: exercise exr:mbr-two-temperatures {level=2 kind=data views=true}
The table shows how much carbon dioxide a zeolite holds, in mol/kg. The row for 21 °C is computed from equations that were fitted to measurements [@buchner2026], and the row for 100 °C is a model.

| Pressure in bar | 0.1 | 0.5 | 1 | 2 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 21 °C | 2.71 | 3.76 | 4.23 | 4.66 | 5.05 |
| 100 °C | 0.41 | 1.34 | 1.90 | 2.44 | 3.06 |

- *(a)* *Curve:* Draw both rows into one picture.
- *(b)* How much comes back if you go from 2 bar to 0.1 bar at 21 °C? And at 100 °C?
- *(c)* How much comes back if you warm the bed from 21 °C to 100 °C at 1 bar? And if you also go down to 0.1 bar?
- *(d)* *Symbols:* The simplest equation for such a curve is $q = q_\mathrm m\,bp/(1 + bp)$. What do $q_\mathrm m$ and $b$ say about the solid? Which of the two changes when it gets warm?
- *(e)* *Particles:* In (b) the warm bed holds less and gives back a little more. Say why, with seats and people.
:::

::: exercise exr:mbr-one-person {level=2 kind=estimation}
A person at home uses about 100 L of fresh water in a day. This is our round number, and in some countries it is more than twice as much.

- *(a)* How much electricity does a plant for sea water need for this person in a year?
- *(b)* Turn it into a constant power in watts. Which thing at home needs about as much?
- *(c)* How much heat would it take to boil all this water away once?
- *(d)* What does your number leave out?
:::

::: exercise exr:mbr-one-long-two-short {level=2 kind=context}
You have solid for 2 m of bed. A front is 0.4 m long and walks 0.18 m in a day.

- *(a)* You build one bed of 2 m. After how many days is the first trace there, and which share is used?
- *(b)* You build two beds of 1 m, and you use one after the other, each by itself. How many days do you get from both?
- *(c)* You put the two beds of 1 m in a row, and a sampling point between them. You change the first one only when its exit is as strong as its entry. Then the second one becomes the first. Which share of each bed is used in this way?
- *(d)* A bed must never let the substance through, not for an hour. Which of the three would you choose, and why? What is its price?
:::

::: exercise exr:mbr-why-purer {level=2 kind=derivation}
Take @eq:mbr-two-fluxes, and let the salt at the wall be $c_\mathrm w$.

- *(a)* The fresh water is made only of what comes through, so $c_\mathrm p = J_\mathrm s/J_\mathrm w$. Show that $c_\mathrm p = Bc_\mathrm w/(J_\mathrm w + B)$.
- *(b)* What does the formula give when $J_\mathrm w$ grows without limit, and what when it goes to zero? Does the second one make sense?
- *(c)* Now add the pile: for a good membrane $c_\mathrm w\approx c_\mathrm b\,\mathrm e^{J/k}$. Then $c_\mathrm p\approx Bc_\mathrm b\,\mathrm e^{J/k}/J$. At which flow is the water purest?
- *(d)* What does this say about the sentence "more push, purer water"?
:::

## An evening each

::: exercise exr:mbr-a-cut {level=3 kind=derivation}
A mole of an ideal mixture with the share $x$ is split into two products with the shares $y$ and $z$ of the same substance. Write $h(x) = x\ln\frac1x + (1-x)\ln\frac1{1-x}$.

- *(a)* The first product gets the part $\theta$ of all moles. Find $\theta$ from a balance.
- *(b)* Show that the least work is $RT\,[h(x) - \theta h(y) - (1-\theta)h(z)]$.
- *(c)* Test it with the column of @ex:mbr-least-work.
- *(d)* A gas from a chimney has 12 percent carbon dioxide. A machine takes 90 percent of it out as a pure gas. Compute the least work for a mole and for a tonne of carbon dioxide.
:::

::: exercise exr:mbr-two-in-a-row {level=3 kind=derivation}
In front of a membrane with the coefficient $A$ lies a film with the coefficient $k$. The stream has the osmotic pressure $\Pi$. Leave out the salt in the fresh water.

- *(a)* Show that the flow $J$ needs the pressure $\Delta p = J/A + \Pi\,\mathrm e^{J/k}$.
- *(b)* Take the derivative and turn it over. Show that one more bar gives $1/(1/A + (\Pi/k)\,\mathrm e^{J/k})$ more flow.
- *(c)* Read (b) as two resistances in a row. Which one is the membrane, and which one the film?
- *(d)* Compute both for $A$ = 1.0 L/(m² h bar), $k$ = 86.4 L/(m² h) and 26 bar, at a flow close to zero and at 65 L/(m² h).
- *(e)* At which flow are the two equal?
:::

::: exercise exr:mbr-speed-of-a-point {level=3 kind=derivation}
In @thm:mbr-front-speed the whole front has one speed. Now give each concentration its own. The gas flows with $u$, in volume for each square metre of the bed and second. It has the concentration $c$, and the solid beside it holds $q(c)$.

- *(a)* Look at a slice of the bed between two points of the front with $c$ and $c + \mathrm dc$. Show that the point with the concentration $c$ walks with $u/(\rho_\mathrm b\,\mathrm dq/\mathrm dc)$. Leave out the gas between the grains.
- *(b)* A loading curve is steep at the start and flat at the end. Which points walk faster, those with a small or those with a large concentration? What happens to the front when the bed is filled?
- *(c)* What happens to it when the same bed is emptied with clean gas?
- *(d)* Which loading curve gives all points the same speed?
- *(e)* In the bed of @ex:mbr-front a cubic metre holds 2300 mol on the solid. In the gas between the grains there are about 7 mol. Was it right to leave this out?
:::

::: exercise exr:mbr-last-tenth {level=3 kind=computation}
From the air you can catch half of the carbon dioxide, or 90 percent, or all of it. The least work for each tonne that is caught is 126, 133 and 137 kWh.

- *(a)* Compute the least work for the *last tenth*, from 90 to 100 percent, for each tonne of it.
- *(b)* The gas is caught at walls. Each metre of the way takes the same share of what is left. A way of length $L$ takes half. How long must the way be for 90, 99 and 99.9 percent?
- *(c)* How many cubic metres of air at 25 °C and 1.013 bar must go through the machine for one tonne, at 50 and at 90 percent? The air has 425 parts in a million.
- *(d)* Real machines for air do not try to catch everything. Say why, with (a), (b) and (c).
:::

::: exercise exr:mbr-hand-pump {level=3 kind=context}
*Can it be true?* On the internet somebody offers a small pump for the hand. "It has a membrane and presses with 3 bar. It turns sea water into drinking water, for sailors and for the beach."

- *(a)* What does the membrane do with sea water at 3 bar? Compute the flow for $A$ = 1.0 L/(m² h bar).
- *(b)* Somebody has tried it, and water *did* come out. What must be true of the membrane?
- *(c)* What is the largest amount of salt in a water that 3 bar can still press through at all? The osmotic pressure goes with the salt.
- *(d)* Water comes out of such a pump, and it looks clear. What would you have to know before anybody drinks it, and who can find it out?
:::

::: exercise exr:mbr-break-it {level=3 kind=data}
*Break it.* The rule $\Pi = cRT$ is for thin solutions. Here are osmotic coefficients $\varphi$ of table salt at 25 °C [@pitzer1984]. With them the osmotic pressure is close to $24.7\times2b\varphi$ in bar, where $b$ is the salt in mol for each kilogram of water.

| $b$ in mol/kg | 0.5 | 1 | 2 | 3 | 4 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\varphi$ | 0.922 | 0.935 | 0.984 | 1.045 | 1.114 | 1.272 |

- *(a)* Compute the ideal and the real osmotic pressure for each column.
- *(b)* The sea is close to the first column. A brine from which half of the water was taken is close to the second. Is the ideal rule too high or too low there?
- *(c)* Between which two columns is the ideal rule right by chance? What are the two effects that cancel there?
- *(d)* A plant wants to take so much water that the brine reaches 6 mol/kg, close to the point where salt falls out. By how much does the ideal rule mislead it? What does this mean for a membrane?
:::
