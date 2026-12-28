---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, the water has 25 °C, $RT = 2.48$ kJ/mol, a ball has 60 members, the tail has a volume of 0.350 nm³, and *our guide* is sodium dodecyl sulfate with a cmc of 8.2 mmol/L and $\beta = 0.69$. A number without a source is our own round number. All glasses here are on paper.

## First steps

::: exercise exr:mcl-six-molecules {level=1 kind=context}
Six molecules stand in a row.

::: figure fig:mcl-problem-six {fig=p8-08-problem-six-molecules width=1}
For @exr:mcl-six-molecules. Red is what water holds well, and yellow is a chain of carbon and hydrogen.
:::

- *(a)* Which two are no surfactants, and what is each of them missing?
- *(b)* Give each of the other four its family.
- *(c)* Which two would you not put into one bottle?
- *(d)* Which one suffers most from the calcium of hard water (@sec:soa-one-takes-two)?
- *(e)* The balls of which one begin at the lowest amount? Give your reason with @sec:mcl-no-charge.
:::

::: exercise exr:mcl-bend-of-a-current {level=1 kind=data}
Somebody measured how well a soap solution carries current. The numbers are invented, in a unit that does not matter here.

| Soap, mmol/L | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 61 | 119 | 181 | 239 | 283 | 305 | 355 | 401 | 451 |

::: figure fig:mcl-problem-graph {fig=p8-08-problem-cmc-graph width=0.9}
For @exr:mcl-bend-of-a-current. The nine points of the table.
:::

- *(a)* Lay a line through the first four points and one through the last four. Where do they meet?
- *(b)* The point at 5 lies on neither line. Is it a mistake?
- *(c)* How much current does one more mmol/L bring before the bend, and how much after it? What is the quotient?
- *(d)* Say in one sentence where the rest has gone.
:::

::: exercise exr:mcl-two-totals {level=1 kind=computation}
You have two solutions of our guide, one with 6 and one with 20 mmol/L.

- *(a)* How many singles and how many balls are in one litre of each? Use the simple picture, in which no more than 8.2 stay single.
- *(b)* How many singles come to each ball in the second one?
- *(c)* You pour one litre of each together. What do you have now?
- *(d)* The mass action of @sec:mcl-big-equilibrium gives 8.05 mmol/L of singles at a total of 20. How wrong was the simple picture?
:::

::: exercise exr:mcl-soaps-in-a-row {level=1 kind=data}
These are sodium salts of fatty acids at 25 °C, so real soaps [@mukerjee1971]. The number counts all carbons, with the one in the head.

| Carbons | 10 | 12 | 14 |
| --- | ---: | ---: | ---: |
| cmc, mmol/L | 94.0 | 24.4 | 6.9 |

- *(a)* By which factor does the cmc fall for one carbon more?
- *(b)* What do you expect for 13 carbons?
- *(c)* What does the line say for 18 carbons, the soap of tallow?
- *(d)* Would you trust *(c)* for a glass of cold water?
:::

## Two ideas at once

::: exercise exr:mcl-hot-and-long {level=2 kind=computation views=true}
Sodium tetradecyl sulfate has two carbons more than our guide. Its cmc is 2.05 mmol/L at 25 °C and 3.50 at 75 °C [@mukerjee1971].

- *(a)* *With a picture.* Draw two glasses, one at each temperature, with the same 3 mmol/L in it. What do you draw in each?
- *(b)* *With molecules.* In hot water the hydrogen bonds are loose, also beside a tail. Say why less is gained when two tails meet there.
- *(c)* *With a formula.* Compute $\Delta G^\circ$ at both temperatures with @eq:mcl-energy. Take $\beta = 0.69$ for both.
- *(d)* The place in the ball is worth more kilojoules at 75 °C, and still the cmc is higher. How can both be true?
:::

::: exercise exr:mcl-rinse-the-cup {level=2 kind=computation}
A cup has soap water with 40 mmol/L of our guide in it. You pour out half and fill it up with clean water, again and again.

::: figure fig:mcl-problem-rinse {fig=p8-08-problem-rinse width=1}
For @exr:mcl-rinse-the-cup. The total in the cup after each round, and the line of the cmc.
:::

- *(a)* After how many rounds is the total below the cmc?
- *(b)* How many balls are in a litre at the start and after each round? Use the simple picture.
- *(c)* The balls held a little oil. Where is it after the third round?
- *(d)* How many rounds does it take to come below 0.1 mmol/L?
- *(e)* Your friend pours the cup *out*, so that only one hundredth stays in it, and then fills it. How many rounds does she need?
:::

::: exercise exr:mcl-five-numbers {level=2 kind=data}
These are five of the six ways of @sec:mcl-three-rooms to the cmc of our guide: 6.5 ± 1.1 from the tension, 8.4 ± 1.1 from the current, 8.8 ± 0.1 from the density, 9.2 ± 0.8 from a dye and 8.6 ± 0.2 from the speed of sound, all in mmol/L [@perinelli2020].

- *(a)* The tension and the dye differ by 2.7. The error of a difference is the root of the sum of the two squares. Is the difference large?
- *(b)* Compute the mean of the four without the tension. Give each the weight $1/s^2$, where $s$ is its error. Which two numbers decide?
- *(c)* What could be a reason, not a mistake, that the tension gives a smaller number? Look at @fig:mcl-where-first.
- *(d)* Write one sentence for a table that gives the cmc honestly.
:::

::: exercise exr:mcl-missing-pressure {level=2 kind=computation views=true}
This is the puzzle from the first page: 40 mmol/L of our guide.

::: figure fig:mcl-problem-pressures {fig=p8-08-problem-two-pressures width=1}
For @exr:mcl-missing-pressure. On the left all are single. On the right there are balls, and most of the sodium goes with them.
:::

- *(a)* *With a picture.* In @fig:mcl-problem-pressures count the pieces that swim for themselves on each side. A ball with its sodium counts as one.
- *(b)* *With molecules.* Why does the wall not feel that a ball is heavy?
- *(c)* *With a formula.* Use $\Pi = cRT$ (@eq:osm-van-t-hoff). First as if all were single, and then with 8.2 mmol/L of singles, balls of 60 and 31 percent of their sodium free.
- *(d)* Which measurement would tell you $N_\mathrm{agg}$ better, one just above the cmc or one far above it? Why is it hard in both cases?
:::

::: exercise exr:mcl-in-the-sea {level=2 kind=estimation}
Sea water has about 480 mmol/L of sodium, and 53 mmol/L of magnesium and 10 of calcium.

- *(a)* Estimate the cmc of our guide in a solution with 480 mmol/L of table salt. (Start with @eq:mcl-salt, and neglect the soap beside the salt.)
- *(b)* A sailor concludes: "At sea I need less soap, since the balls come early." What does he forget? Give two things.
- *(c)* Which family of heads would you choose for him, and why?
:::

::: exercise exr:mcl-where-does-the-dose-go {level=2 kind=estimation}
A bottle says: 4 mL for 5 L of water. It has 15 percent of surfactants by mass, with some 350 g/mol. The water is hard, with 2 mmol/L of calcium.

- *(a)* How much surfactant is in the sink, in mmol and in mmol/L?
- *(b)* Twenty plates have a film of fat of 2 m² in all. How much surfactant covers it, at 0.5 nm² for each molecule?
- *(c)* How much calcium is in the sink? Compare it with *(a)*.
- *(d)* What would you tell somebody who takes three doses "to be sure"?
- *(e)* Do *(a)* once more with the numbers on a pack in your home, if it has them. Read the pack, and leave it closed.
:::

::: exercise exr:mcl-fat-inside {level=2 kind=estimation}
Somebody claims that soap cleans a pan because the fat goes into the balls. Test it for a strong solution with 10 g/L of our guide (288 g/mol).

- *(a)* How many mmol/L are in balls?
- *(b)* How many cubic centimetres do their tails take up in one litre?
- *(c)* Let the balls take a fifth of this volume in fat. How many grams are that? (Fat has 0.9 g/cm³.)
- *(d)* A pan has 10 g of fat. Is the claim right? What does the rest?
:::

::: exercise exr:mcl-which-window {level=2 kind=context}
Three straight lines of this chapter, and three people who use them. Which of them may do so?

::: figure fig:mcl-problem-windows {fig=p8-08-problem-three-windows width=1}
For @exr:mcl-which-window. Full: the piece with measured points. Dashed: the line, drawn on.
:::

- *(a)* Ann reads the tension at 1 mmol/L from the left line of @ex:mcl-kink, $\gamma = 75.9 - 39.3\log_{10}c$. What does she get, and how do you see at once that something is wrong?
- *(b)* Ben takes the line for salt in @fig:mcl-cmc-with-salt. Between 30 and 400 mmol/L it is nearly straight: the cmc falls as $c_\mathrm s^{-0.60}$, from 3.12 at 30. He draws it on to 1 mmol/L. What does he get? What does @eq:mcl-salt say?
- *(c)* Chi takes the line of the tails and reads the cmc for 11 carbons. The points stand at 8, 10, 12, 14 and 16.
- *(d)* Write a rule for all three in one sentence.
:::

::: exercise exr:mcl-ball-that-needs-no-soap {level=2 kind=context}
A shop sells a plastic ball for the washing machine. The pack says: "Changes the structure of the water. Washes without surfactants."

- *(a)* If the ball gave the water what a surfactant gives, which number would have to change? How would you measure it?
- *(b)* A buyer washes a shirt with the ball, and the shirt is cleaner. Why does that prove nothing? Name the test that is missing.
- *(c)* Plan a test with twelve pieces of the same dirty cloth. Which groups do you make, and who judges the result?
- *(d)* What would you have to see to change your mind?
:::

## A long evening

::: exercise exr:mcl-how-flat {level=3 kind=derivation}
How flat is "flat"? The soap in balls is $c_\mathrm b = c_0(c_1/c_0)^N$, and the total is $c = c_1 + c_\mathrm b$.

- *(a)* Show that a small relative step of $c_1$ makes an $N$ times larger relative step of $c_\mathrm b$.
- *(b)* Show that
$$ \frac{\mathrm dc_1}{\mathrm dc} = \frac{1}{1 + N\,c_\mathrm b/c_1} . $$
- *(c)* What is this at a total of $2c_0$, for $N = 60$ and for $N = 5$?
- *(d)* What is it far below the cmc? So how do you see the bend in this formula?
:::

::: exercise exr:mcl-two-soaps-in-a-bottle {level=3 kind=derivation views=true}
A bottle has two surfactants, and in the ball they do not mind each other. Of the soap a share $\alpha$ is the first one. By itself it begins at $c_\mathrm A$, the other one at $c_\mathrm B$.

::: figure fig:mcl-problem-shampoo {fig=p8-08-problem-shampoo width=1}
For @exr:mcl-two-soaps-in-a-bottle. The cmc of the mixture against the share of the second soap.
:::

- *(a)* *With a picture.* In @fig:mcl-problem-shampoo a small share of the second soap moves the cmc far down. Read the cmc at a share of 25 percent.
- *(b)* *With molecules.* Which of the two is found more often in the first balls than in the bottle, and why?
- *(c)* *With a formula.* In a ball with the share $y$ of the first soap, its singles need only $y\,c_\mathrm A$ to be in balance. Show that
$$ \frac{1}{c_\mathrm{cmc}} = \frac{\alpha}{c_\mathrm A} + \frac{1-\alpha}{c_\mathrm B} . $$
- *(d)* Compute it for 75 percent of our guide and 25 percent of a sugar soap with 0.19 mmol/L. What is the share of the sugar soap in the first balls?
- *(e)* Why must you not write the cmc of our guide on a bottle that has our guide in it?
:::

::: exercise exr:mcl-heat-from-a-valley {level=3 kind=data}
The cmc of our guide is 8.67 mmol/L at 10 °C, 8.25 at 20, 9.18 at 50 and 10.16 at 60 °C [@mukerjee1971].

- *(a)* Start from @law:keq-vant-hoff and @eq:mcl-energy. Show that $\Delta H^\circ \approx -(1+\beta)RT^2\,\dfrac{\ln(c_2/c_1)}{T_2 - T_1}$, where $T$ is the middle of the two temperatures.
- *(b)* Compute $\Delta H^\circ$ at 15 and at 55 °C.
- *(c)* From the two get the change of the heat capacity. Compare its sign with @sec:wat-proof.
- *(d)* One cmc is wrong by 1 percent. By how much does this move $\Delta H^\circ$? What does it mean for a value of 0.4 kJ/mol at 25 °C?
:::

::: exercise exr:mcl-ten-is-no-switch {level=3 kind=computation}
Why are ten molecules not enough? Take $N = 10$ and $c_0 = 8$ mmol/L.

::: figure fig:mcl-problem-ten {fig=p8-08-problem-ten width=0.95}
For @exr:mcl-ten-is-no-switch. The share of the soap that is in balls, for groups of 10 and of 60.
:::

- *(a)* Compute the soap in balls for $c_1 = 6$, 7, 8 and 9 mmol/L, and the total for each.
- *(b)* Find $c_1$ at a total of 12 by trying.
- *(c)* From 5 to 50 percent in balls, how far does the total go for $N = 10$ and how far for $N = 60$? Read it in @fig:mcl-problem-ten.
- *(d)* Three laboratories measure the "cmc" of a substance that makes groups of ten. Why will they quarrel?
:::

::: exercise exr:mcl-round-for-each-tail {level=3 kind=derivation}
A tail with $n_\mathrm C$ carbons has about the volume $v = 0.0274 + 0.0269\,n_\mathrm C$ in nm³ and the length $l = 0.15 + 0.1265\,n_\mathrm C$ in nm.

- *(a)* How many tails fill a round ball with the radius $l$? Compute it for 8, 12 and 16 carbons.
- *(b)* Show that each head then has the area $3v/l$, and that the number of members does not matter for it.
- *(c)* Compute this area for the three tails. What strikes you?
- *(d)* A head takes only 0.50 nm² of room. Can the ball be round and have no hole?
- *(e)* Measurements show that the number of members grows by about 16 for each carbon [@oliver2013]. Compare with *(a)*.
:::
