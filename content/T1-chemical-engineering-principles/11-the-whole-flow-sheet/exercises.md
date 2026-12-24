---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. Keep one or two digits more in your tables than you want in the answer. All numbers are ours.

## First steps

::: exercise exr:wfs-bakery {level=1 kind=context}
A biscuit bakery has six boxes.

| Box | What it does | It needs what comes from |
| --------- | ---------------------------- | ------------------ |
| A weigh | flour, sugar and butter for an hour | outside |
| B mix | makes the dough | A and D |
| C roll | rolls it flat | B |
| D cut | cuts biscuits, and sends the scraps back to B | C |
| E bake | bakes with warm air | D and F |
| F cool | cools the biscuits with air, and sends the warmed air back to E | E |

- *(a)* Find the order. Which boxes hang together?
- *(b)* Box A sends 100 kg an hour. A quarter of the dough that reaches D goes back as scraps. Begin with no scraps, and find how much is in the mixer after one, two, three and four rounds.
- *(c)* Where does it end?
- *(d)* One day the baker does not send the scraps back but throws them away. How many kilograms of ingredients does he need now for the same biscuits?
:::

::: exercise exr:wfs-one-round {level=1 kind=computation}
Take the ammonia loop of @ex:wfs-rounds, and guess 200 mol of reactants and 20 mol of argon for the recycle.

- *(a)* Go one round. What comes back, and how much ammonia is made?
- *(b)* Which of the two numbers has changed more?
- *(c)* Which of the two is further away from its end, in percent of the end?
- *(d)* What do *(b)* and *(c)* say together?
:::

::: exercise exr:wfs-finished-or-not {level=1 kind=data}
Three tables, each with its last four rounds.

| Table | Round 7 | Round 8 | Round 9 | Round 10 |
| --- | ---: | ---: | ---: | ---: |
| P | 61.00 | 62.00 | 62.50 | 62.75 |
| Q | 61.00 | 62.00 | 62.90 | 63.71 |
| S | 61.00 | 60.00 | 60.90 | 60.09 |

- *(a)* Find the factor $s$ for each table.
- *(b)* Where do P and Q end?
- *(c)* In S the factor is below zero. Go through the few lines under @thm:wfs-rest once more. Does any of them need a positive $s$? Where does S end?
- *(d)* Somebody stops each table when the change is below 1. How large is the error in each case?
:::

::: exercise exr:wfs-fewest-guesses {level=1 kind=context}
A laundry sends its water round. Stream 1 runs from the washing machine to a sieve and has water, soap, dirt and lint. Behind the sieve stream 2 has no lint any more. A fine filter then takes the dirt out, and stream 3 has water and the rest of the soap. In the last box somebody adds fresh water and soap and warms it. This is stream 4, and it runs into the machine.

- *(a)* How many numbers do you have to guess at each of the four places? For stream 4 the temperature counts as well, because the heater needs it.
- *(b)* Where do you cut?
- *(c)* A friend cuts streams 1 and 3. Is this wrong?
- *(d)* What must be thrown out of this loop, so that nothing piles up? Which stream do you have to add?
:::

## Two ideas

::: exercise exr:wfs-thirty-percent {level=2 kind=computation}
A new catalyst: 30 percent of the reactants react in each pass. All the rest of the ammonia loop stays as it was.

- *(a)* Write the rule for one round for the reactants and for the argon.
- *(b)* Go three rounds from an empty loop.
- *(c)* Where do the reactants end, and how much ammonia does the plant make?
- *(d)* After how many rounds are the reactants within 1 percent of their end? Compare with 20 percent for one pass.
- *(e)* What happens to the argon?
:::

::: exercise exr:wfs-three-staircases {level=2 kind=data views=true}
@fig:wfs-problem-three-staircases has the lines of three plants. Each line has its slope and its height at the start.

::: figure fig:wfs-problem-three-staircases {fig=t1-11-problem-three-staircases width=1}
For @exr:wfs-three-staircases. The dashed line is where both numbers are equal. The staircases are missing.
:::

- *(a)* Read the slope and the height of each line, and write each plant as a formula.
- *(b)* Draw the staircase from the guess 0 into each picture, and make a table of the first three rounds.
- *(c)* Where do the plants A and B end? Which of them needs more rounds?
- *(d)* Use the jump for C. What number comes out, and what does it mean?
:::

::: exercise exr:wfs-solvent-loop {level=2 kind=computation}
An oil mill washes the last oil out of pressed seeds with a solvent (@fig:wfs-problem-solvent-loop). Then a still takes the oil out of the solvent, and the solvent goes back. In each hour 500 kg of solvent go round, and 4.0 kg of oil come in with the seeds.

::: figure fig:wfs-problem-solvent-loop {fig=t1-11-problem-solvent-loop width=1}
For @exr:wfs-solvent-loop. The solvent goes round and meets the seeds again and again.
:::

- *(a)* The still takes out 90 percent of the oil that reaches it. Go three rounds from clean solvent. How much oil comes back with the solvent?
- *(b)* Where does it end?
- *(c)* The still gets old and takes out only 25 percent. Where does it end now, and how many rounds does it take until 1 percent of the error is left?
- *(d)* In both cases the same amount of oil leaves the still in an hour once all is steady. How much, and why?
- *(e)* 1 percent of the solvent is lost in each round. How much new solvent does the mill need in an hour?
:::

::: exercise exr:wfs-jump-of-the-bottle {level=2 kind=computation}
In the bottle of @ex:rec-salt-loop there are 8.0 g of salt after the first round and 14.4 g after the second one.

- *(a)* Where does the salt end? Use the jump.
- *(b)* Another bottle starts with 100 g of salt. After one round it has 88 g, and after two rounds 78.4 g. Jump again.
- *(c)* A pocket scale shows full grams only, 8 and 14. Where does the jump land now?
- *(d)* What do you do if you have only this scale?
:::

::: exercise exr:wfs-one-screw-three-answers {level=2 kind=data}
Here is our ammonia plant with three catalysts.

| Share of one pass, percent | Ammonia, mol | Recycle, mol | Purge, mol |
| ---: | ---: | ---: | ---: |
| 10 | 40.4 | 748 | 19.2 |
| 20 | 45.0 | 390 | 10.0 |
| 30 | 46.8 | 252 | 6.5 |

- *(a)* Draw the three columns against the share of one pass, each as a share of its value at 20 percent.
- *(b)* A catalyst gets old and falls from 30 to 20 percent within a year. Which meter shows it first?
- *(c)* What would the plant do with 100 percent? Calculate it.
- *(d)* An engineer says: "The recycle has doubled, so somebody has opened a valve." What else can it be, and what do you ask?
:::

::: exercise exr:wfs-two-loops-one-cut {level=2 kind=context}
Four boxes and two loops are in @fig:wfs-problem-plant-with-two-loops.

::: figure fig:wfs-problem-plant-with-two-loops {fig=t1-11-problem-plant-with-two-loops width=1}
For @exr:wfs-two-loops-one-cut. Four boxes. Each arrow without a beginning comes from outside, and it is known.
:::

- *(a)* Write each loop as a list of its arrows.
- *(b)* Where is one cut enough? In which order do you calculate the boxes behind it?
- *(c)* A friend cuts the two arrows that run back. In which order can she calculate the boxes? What does her way cost?
- *(d)* A new pipe runs from S to P. How many loops are there now, and is one cut still enough?
:::

::: exercise exr:wfs-table-to-staircase {level=2 kind=data views=true}
Somebody has lost the rule of a plant, but the table of the rounds is still there: 0, 30.0, 51.0, 65.7, 76.0.

- *(a)* Draw the points (guess, what comes back) on squared paper. There are four of them. What do they lie on?
- *(b)* Read the slope and the height at the start, and write the rule.
- *(c)* Draw the line of equal numbers and the staircase. Where do the lines cross?
- *(d)* Find the same end with @eq:wfs-rest from the last two changes.
:::

## Longer thoughts

::: exercise exr:wfs-derive-rest {level=3 kind=derivation}
In the text we found what is left after the last change with a short trick. Now find it as a sum.

- *(a)* The last change was $d$, and each change is $s$ times the one before it. Write down the next three changes.
- *(b)* What is left is the sum of all changes that are still to come. Find it with the geometric series of Volume F1.
- *(c)* Compare with @eq:wfs-rest.
- *(d)* What does the sum do for $s = 1$? Which loop is this?
:::

::: exercise exr:wfs-derive-jump {level=3 kind=derivation}
A plant has a straight rule, $g(x) = c + qx$, with $q$ not equal to 1.

- *(a)* Find its fixed point with one line of algebra.
- *(b)* Put $g_0 = c + q x_0$ and $g_1 = c + q x_1$ into @eq:wfs-jump, and show that the same comes out.
- *(c)* Where in your lines did you need that $x_0$ and $x_1$ are different?
- *(d)* Somebody jumps from the fixed point itself, $x_1 = x^*$. What comes out?
:::

::: exercise exr:wfs-hours-after-a-start {level=3 kind=estimation}
A plant with the numbers of our ammonia loop is started with an empty loop. After how many hours may you take the sample that tells you the argon of the steady plant? You have to assume one number yourself: how long the gas needs for one round.

- *(a)* Choose a time for one round, and say why you find it reasonable. Give a smallest and a largest value.
- *(b)* How many rounds do the reactants and the argon need until 1 percent of the error is left?
- *(c)* How many hours is this?
- *(d)* Somebody halves the purge. Use the slope from @sec:wfs-one-valve. How long do you wait now?
:::

::: exercise exr:wfs-too-good {level=3 kind=context}
A program calculates our loop with a tiny purge and writes: "Used by the plant: 99.98 percent of the reactants." The boss is happy. Can it be true?

- *(a)* How much of the reactants leaves with the purge, and how large is the purge?
- *(b)* What is the share of argon in it?
- *(c)* How large is the recycle, if a fifth of the reactants still reacts in each pass?
- *(d)* All balances close. So what is wrong with the plant in the program?
:::

::: exercise exr:wfs-steady-and-wrong {level=3 kind=data}
A table for our ammonia loop has come to rest. In each round the same numbers appear, in moles:

| Place | Reactants | Argon |
| ------------------------------ | ---: | ---: |
| fresh gas | 99.00 | 1.000 |
| recycle | 342.96 | 32.33 |
| before the reactor | 441.96 | 33.33 |
| behind the reactor, without the ammonia | 353.57 | 33.33 |
| purge | 8.84 | 0.833 |

The table says that 44.20 mol of ammonia are made.

- *(a)* Which test did the person make who stopped here?
- *(b)* Draw the line round the whole plant. What comes in, and what goes out?
- *(c)* Now test each box. Which one does not close?
- *(d)* How much of the gas behind the reactor goes back in this table? What did somebody type?
- *(e)* Would ten more rounds have shown the mistake?
:::
