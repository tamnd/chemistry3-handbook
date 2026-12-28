---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. Unless a problem says otherwise, the reaction is of first order, the vessel with the catalyst is a tube, and the activity falls by @eq:fgt-fading. All plants and all cells are invented. These are problems for paper.

## First steps

::: exercise exr:fgt-two-half-lives {level=1 kind=computation}
A tube starts with $k\tau = 4.0$. The half-life of its catalyst is 60 days.

- *(a)* What is the conversion on the first day, and what is it after two half-lives?
- *(b)* On which day does it fall below 0.90?
- *(c)* A plant with $k\tau = 2.0$ gets the same catalyst. What does it have after one half-life? Compare with (a).
:::

::: exercise exr:fgt-name-the-death {level=1 kind=context}
Four short reports. Name the death that fits best, or say what is missing.

- *(a)* "The grains came out black. After a day with a little air they did nearly as much as new ones."
- *(b)* "The first 30 cm of the bed do nothing. Behind them everything is as on the first day. The laboratory found sulfur in the first part."
- *(c)* "The cooling failed for one night. Since then the middle of the bed is weak. There is nothing on the grains, but the pieces of metal are three times as wide."
- *(d)* "99 percent on the first day and 99 percent after 200 hours. The catalyst does not die."
:::

::: exercise exr:fgt-cells-for-a-flow {level=1 kind=computation}
A tank holds 500 L. Its cells are those of @ex:fgt-last-flow, with 10 g/L of food in the feed. The flow is 150 L/h.

- *(a)* How large is the dilution rate?
- *(b)* How much food is left, and how many cells are in a litre?
- *(c)* How many grams of cells leave the tank in an hour?
- *(d)* At which flow is the tank washed out?
:::

::: exercise exr:fgt-read-a-depth {level=1 kind=data views=true}
@fig:fgt-problem-read-a-depth shows how the light of a lamp gets weaker in a solution.

- *(a)* Read the depth at which half of the light is left. At which depth is it a quarter, and at which an eighth?
- *(b)* At which depth is nine tenths of the light gone? Compute it from (a), and check it in the picture.
- *(c)* The solution has 2.0 mmol/L. How large is $\varepsilon$?
- *(d)* Draw the layer in three views: what you see from the side when the product is yellow, what the molecules do near the window and far from it, and the formula.
:::

::: figure fig:fgt-problem-read-a-depth {fig=t6-13-problem-read-a-depth width=1}
The share of the light that is left, against the depth in the liquid. An invented solution, for @exr:fgt-read-a-depth.
:::

## Two ideas

::: exercise exr:fgt-hold-a-year {level=2 kind=computation}
A plant must have a conversion of at least 0.80 on each of the 365 days of a year.

- *(a)* Read in @fig:fgt-fall-of-x how long each of the three plants holds 0.80. Check the two that hold it at all by a sum.
- *(b)* The half-life is 100 days. Which $k\tau$ does the plant need on the first day? How many times is this what a fresh catalyst would need?
- *(c)* A supplier offers a catalyst with the same rate and a half-life of 200 days. What do you need now?
- *(d)* A second plan: keep the old catalyst, and change the filling once, in the middle of the year. How much catalyst is this in the year? What would you compare before you choose?
:::

::: exercise exr:fgt-temperature-to-hold {level=2 kind=computation}
A bed works at 520 K. The barrier is 110 kJ/mol.

- *(a)* Estimate with $RT^2/E_\mathrm{a}$ how many degrees one half-life costs.
- *(b)* The activity is down to 0.60. Which temperature holds the product?
- *(c)* 540 K is the limit. At which activity is it reached? On which day, if the half-life is 200 days and does not depend on the temperature?
- *(d)* The death has a barrier of 180 kJ/mol. Will the limit come earlier or later than in (c)? Say why, without a sum.
:::

::: exercise exr:fgt-photons-for-a-mole {level=2 kind=estimation}
Somebody wants to make 1 kg of a substance with 150 g/mol by light of 450 nm. The quantum yield is 0.50.

- *(a)* Guess first: is the light for it worth a cup of tea, an hour of a hair dryer or a day of an oven?
- *(b)* How many moles of packets are needed?
- *(c)* How much energy is this, in kilowatt hours? One mole of packets of 450 nm has 266 kJ.
- *(d)* A lamp gives 100 W of light. How long does it take? What if it turns only half of its electricity into light?
- *(e)* Compare with (a). Which of the numbers would you doubt first?
:::

::: exercise exr:fgt-plant-with-a-jump {level=2 kind=data}
@fig:fgt-problem-plant-with-a-jump shows the conversion of a plant that runs at one temperature and one flow. Between day 90 and day 100 it stood still.

- *(a)* Read the conversions of day 0 and day 90. Compute $a\,k\tau$ for both, and from them the half-life.
- *(b)* What was done in the ten days? Which death fits, and which two do not?
- *(c)* On day 100 the conversion is 0.933. Which part of the fresh activity came back?
- *(d)* The plant stops when it gets below 0.70. How long is the first run, and how long is the second?
- *(e)* Each cleaning brings back 90 percent of what the last one brought. What does the plant start with after five cleanings? What would you tell the owner?
:::

::: figure fig:fgt-problem-plant-with-a-jump {fig=t6-13-problem-plant-with-a-jump width=1}
The conversion of an invented plant, measured every 30 days, for @exr:fgt-plant-with-a-jump.
:::

::: exercise exr:fgt-two-tanks {level=2 kind=computation views=true}
Two equal tanks stand in a row. All that leaves the first goes into the second. The cells and the feed are those of @ex:fgt-last-flow. Each tank, taken by itself, has a dilution rate of 0.45 1/h.

- *(a)* What is in the first tank?
- *(b)* In the second tank 0.009 g/L of food is left. How many cells does it have? How fast do they grow there? Use @eq:fgt-monod.
- *(c)* That is far below 0.45 1/h. Why is the second tank not washed out?
- *(d)* One tank of double size would get the same flow. What would be left in it? Compare the food with (b).
- *(e)* Now the flow rises, so that each small tank has 0.60 1/h. What happens to the two tanks, and what to the one of double size?
- *(f)* Show the second tank in three views: the tank, a cell in it, and the account of the cells.
:::

::: exercise exr:fgt-check-a-sentence {level=2 kind=context}
*Check a sentence.* A sheet for the owners of a plant says: "The catalyst is not consumed in the reaction, so we never have to buy it again." We invented the sentence.

- *(a)* Which part of it is true?
- *(b)* Name three things that can happen to the grains in a year, and one sign for each.
- *(c)* The plant has shown 96 percent in each month. The owner takes this as proof. Which number do you ask for?
- *(d)* Write a sentence that is true and not longer.
:::

## An evening each

::: exercise exr:fgt-last-flow-from-growth {level=3 kind=derivation}
Where does the last flow come from, and how does one measure the growth rate with a washout?

- *(a)* Start from @eq:fgt-food and @eq:fgt-crowd. Set $c_\mathrm{X} = 0$, and derive @eq:fgt-last-flow.
- *(b)* Look at a tank with hardly any cells, far above the last flow. The food is then $c_\mathrm{F}$ everywhere. Solve @eq:fgt-cells for this case, and show that $\ln c_\mathrm{X}$ falls on a straight line. What is its slope?
- *(c)* @fig:fgt-problem-washout-line shows such a tank after the flow was set to 0.80 1/h. Read the slope of the later hours, and find the growth rate. The feed has 4.0 g/L of food, and $K_\mathrm{S}$ is 0.40 g/L. How large is $\mu_\mathrm{max}$?
- *(d)* Lay a ruler on the later points and draw the line back to the start. The first points do not lie on it. Say why, with the food. The tank had run at a slow flow before.
- *(e)* Cells that stick to the wall are not carried off. What would the points look like after a long time?
:::

::: figure fig:fgt-problem-washout-line {fig=t6-13-problem-washout-line width=1}
Cells in a tank after the flow was set to 0.80 1/h, on an axis where each step is a factor of ten. Computed with other cells than those of the chapter, for @exr:fgt-last-flow-from-growth.
:::

::: exercise exr:fgt-best-flow {level=3 kind=derivation views=true}
At which flow does a tank make the most cells?

- *(a)* Write $D_\mathrm{dil}\,c_\mathrm{X}$ with @eq:fgt-food and @eq:fgt-crowd.
- *(b)* Find the flow with the largest output, and show that
$$ D_\mathrm{best} = \mu_\mathrm{max}\left(1 - \sqrt{\frac{K_\mathrm{S}}{K_\mathrm{S} + c_\mathrm{F}}}\right) . $$
- *(c)* Put in the numbers of @ex:fgt-last-flow. How far is it from the last flow?
- *(d)* What happens to the distance between the best and the last flow when the feed gets poorer? Try 0.30 g/L.
- *(e)* Show the best point in three views: in the picture of growth against food, in the picture of the output, and in words for somebody who runs the tank.
:::

::: exercise exr:fgt-dead-shell {level=3 kind=derivation}
A poison is caught in the outer shell of a grain. How much of the work is left? Take the slab of @der:pel-slab, open on both sides, with half the thickness $L$ and the modulus $\varphi$. The outer part of it, a share $s$ of the depth, is dead. Behind it all is fresh.

- *(a)* The reactant must first cross the dead layer of thickness $sL$, and nothing reacts there. Then it meets a fresh slab with half the thickness $(1-s)L$. Write the flux through the dead layer, and the flux into the fresh slab.
- *(b)* The two are equal. Find from this the concentration at the border. Then show that the part of the work that is left is
$$ F = \frac{\tanh[\varphi(1-s)]}{\tanh\varphi}\cdot\frac{1}{1 + s\varphi\tanh[\varphi(1-s)]} . $$
- *(c)* What is $F$ for a tiny modulus, and what is it for a large one? Explain both without a formula.
- *(d)* @fig:fgt-problem-which-bead shows two beads with the same amount of poison. Which one works better in a fast reaction, and which in a slow one? Treat both as slabs with $s = 0.1$, and take $\varphi = 0.1$ and 10.
- *(e)* A laboratory reports: "A tenth of the places is dead, and half of the activity is gone." Somebody says that this cannot be. What do you say?
:::

::: figure fig:fgt-problem-which-bead {fig=t6-13-problem-which-bead width=1}
Two beads, G and H, cut in half. In G the poison sits in the outer shell. In H as many places are dead, but they are spread through the whole bead.
:::

::: exercise exr:fgt-spread-in-a-row {level=3 kind=derivation}
Living chains grow in $N$ equal tanks in a row. All chains start in the first tank, and they take up $\nu$ units on average until they leave the last one. The concentration of units is kept the same in all tanks.

- *(a)* Let a chain stay for the time $t$. Its number of added units is spread as in a batch, with the mean $kt$, and with a scatter whose square is also $kt$. Show that the square of the whole scatter is the mean of $kt$ plus the square of the scatter of $kt$.
- *(b)* For $N$ tanks the square of the scatter of the time is $\tau^2/N$ (@def:sel-tanks-in-series). Show that the square of the scatter of the units is $\nu + \nu^2/N$.
- *(c)* The dispersity is one plus the square of the scatter, divided by the square of the mean (@eq:avg-scatter). Derive @eq:fgt-tanks-spread.
- *(d)* How many tanks bring the dispersity below 1.10 for $\nu = 100$? Which value can no number of tanks beat?
- *(e)* What does the result say for short chains, with $\nu = 5$? Is the vessel still the main cause of the spread?
:::

::: exercise exr:fgt-swap-or-circle {level=3 kind=data}
A bed with a fresh filling earns 10 coins a day. The income falls in step with the activity. A new filling costs 30 coins, and each swap stops the plant for 3 days. The half-life is 20 days. The table gives the mean income for each day, with filling and stop taken off, if one swaps after $t$ days of work.

| $t$, days | 10 | 15 | 20 | 25 | 30 | 40 | 60 |
| :--- | --: | --: | --: | --: | --: | --: | --: |
| coins a day | 4.19 | 4.83 | ? | 4.90 | 4.74 | 4.33 | 3.53 |

- *(a)* Show that the income of a whole run is $10\,(1 - e^{-k_\mathrm{d}t})/k_\mathrm{d}$. Fill in the missing number.
- *(b)* When would you swap? How much does it cost to be a week late?
- *(c)* Show that at the best time the income of the day is equal to the mean income of the whole round, with all costs. Check it with (a).
- *(d)* A circle replaces a part of the grains each day and never stops. A grain stays for $\tau_\mathrm{g}$ days on average, so new grains cost $30/\tau_\mathrm{g}$ coins a day. Use @eq:fgt-circle, and find the best $\tau_\mathrm{g}$ among 5, 10, 14, 20 and 30 days. Is the circle better than the swap?
- *(e)* Another catalyst has a half-life of 200 days, and a filling costs 300 coins. The best swap comes after 160 days, with 5.7 coins a day. How much do the 3 days of stop cost now? Where in @fig:fgt-ways-by-life would you put this plant?
:::
