---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it. In an estimate, a factor of three either way is a good result. Numbers marked as invented are made up for this page. All of this is work on paper.

This is history and chemistry. Questions about a medicine belong to a doctor or a pharmacist.

## First steps

::: exercise exr:inh-apparent-km {level=1 kind=computation}
An enzyme has $K_\mathrm{M}$ = 2.0 mmol/L and $r_\mathrm{max}$ = 90 µmol/(L min). The tube also holds 1.5 mmol/L of the inhibitor "I", which sits on the same seat and has $K_\mathrm{I}$ = 0.5 mmol/L. (Invented.)

- *(a)* How large is the apparent $K_\mathrm{M}$?
- *(b)* How fast is the enzyme at 8 mmol/L of substrate, without I and with it?
- *(c)* How much substrate brings the rate back to the value without I?
- *(d)* Suppose that I sits on another seat, with the same $K_\mathrm{I}$. How fast is the enzyme now at 8 mmol/L?
:::

::: figure fig:inh-problem-unknown {fig=b1-09-problem-unknown-brake width=0.97}
*Left,* for @exr:inh-kind-from-curves: an enzyme without a brake (grey) and with three brakes, *P*, *Q* and *R*. *Right,* for @exr:inh-unknown-brake: five rates without a brake (open rings) and five with it (full dots). All numbers are invented.
:::

::: exercise exr:inh-kind-from-curves {level=1 kind=data}
Look at the left side of @fig:inh-problem-unknown.

- *(a)* Read the highest rate and the substrate at half of it for each of the four curves. A table with two columns is enough.
- *(b)* Where does each of the three brakes sit? Two of them are easy. For the third one, look at @fig:inh-other-place.
- *(c)* Which of the three brakes does the enzyme hardly notice when there is little substrate?
:::

::: exercise exr:inh-arrows {level=1 kind=context views=true}
The acetyl group sits on the oxygen of the serine. Now suppose that a water molecule could reach it. On another enzyme, chymotrypsin, this happens all the time.

- *(a)* Cover @fig:inh-acetyl and draw its first step from memory, with the arrows. How many partners has the carbon of the C=O group in the middle?
- *(b)* Draw the same two steps with water in place of the serine. Which molecule leaves, and what is the serine afterwards?
- *(c)* Somebody has put a label on the CH₃ of the acetyl group. Where was the label before the water came, and where is it now?
- *(d)* What would a person with a tube and a clock see, after the free aspirin has been washed away?
:::

::: exercise exr:inh-at-km {level=1 kind=computation}
The substrate is at $K_\mathrm{M}$. With 3 mmol/L of an inhibitor the rate falls to half of what it was. (Invented.)

- *(a)* What is $K_\mathrm{I}$ if the brake sits on the seat of the substrate?
- *(b)* What is it if the brake sits on another seat?
- *(c)* You may make one more tube, with ten times as much substrate and the same amount of brake. What share of the highest rate do you expect in each case?
:::

## Two ideas at once

::: exercise exr:inh-ki-four-curves {level=2 kind=data}
One enzyme, one inhibitor in four amounts, five amounts of substrate. The rates are in µmol/(L min) (computed from invented numbers).

| Substrate, mmol/L | 1 | 3 | 6 | 12 | 30 |
| ------------------ | ---- | ---- | ---- | ---- | ---- |
| no inhibitor | 12.5 | 25.0 | 33.3 | 40.0 | 45.5 |
| 2 mmol/L of it | 9.6 | 20.8 | 29.4 | 37.0 | 43.9 |
| 5 mmol/L of it | 7.1 | 16.7 | 25.0 | 33.3 | 41.7 |
| 10 mmol/L of it | 5.0 | 12.5 | 20.0 | 28.6 | 38.5 |

- *(a)* The highest rate is 50 in the first row. Find $K_\mathrm{M}$ there.
- *(b)* Is it a brake on the same seat? Test it at the right end, and with one rate from each row.
- *(c)* Find the apparent $K_\mathrm{M}$ for each amount of the inhibitor, and draw the line of @fig:inh-line.
- *(d)* Read $K_\mathrm{I}$ from your line.
:::

::: exercise exr:inh-unknown-brake {level=2 kind=data}
Look at the right side of @fig:inh-problem-unknown. Here are the numbers. There were 3.0 mmol/L of the brake in the second row (invented, with a small error in each rate).

| Substrate, mmol/L | 1 | 2 | 5 | 10 | 20 |
| ------------------------------ | ---- | ---- | ---- | ---- | ---- |
| Rate without it, µmol/(L min) | 4.1 | 6.6 | 11.0 | 14.4 | 16.6 |
| Rate with it, µmol/(L min) | 1.6 | 2.7 | 4.5 | 5.6 | 6.7 |

- *(a)* Divide each rate without the brake by the one with it. Is there an order in the five numbers?
- *(b)* Where does the brake sit? Give the reason in one sentence, and compute $K_\mathrm{I}$.
- *(c)* All rates were measured five minutes after the brake was added. Could the brake be one that makes a bond? Which two further tubes would tell you?
:::

::: exercise exr:inh-ripe-fruit {level=2 kind=computation}
A ripe fruit has invertase too. In the juice of one cell there are 100 mmol/L of sucrose, 300 mmol/L of glucose and 300 mmol/L of fructose. (Invented. Take the constants of yeast: $K_\mathrm{M}$ = 16.7, and $K_\mathrm{I}$ = 91 for glucose and 58.8 for fructose, all in mmol/L. The enzyme of a fruit has others.)

- *(a)* Write the law of the same seat for *two* inhibitors at once. What stands in the bracket?
- *(b)* What share of the highest rate does the enzyme reach? What would it be without the two products?
- *(c)* Which of the three sugars holds the most pockets? Give the four shares, with the empty pockets.
:::

::: exercise exr:inh-after-a-week {level=2 kind=computation}
All cells of a kind have lost an enzyme to an inhibitor that makes a bond. The inhibitor is gone. The cells have no nucleus. (Invented.)

- *(a)* Each day 12 percent of all cells are replaced, by chance. What share of the cells has the enzyme after 7 days? After how many days is it one half?
- *(b)* Now each cell lives for exactly 9 days, and the oldest go first. What share has the enzyme after 7 days?
- *(c)* You can measure the share on one day only. Which day tells the two pictures apart best?
- *(d)* In a third kind of cell there is a nucleus, and the cell makes half of its enzyme new in 6 hours. Does the age of the cells matter now?
:::

::: exercise exr:inh-copied-part {level=2 kind=context views=true}
Sucrose is a glucose and a fructose, joined by one oxygen. The pocket of invertase has room for both halves.

- *(a)* Draw the pocket as two hollows side by side. Put sucrose into one drawing, a glucose into the second, and a fructose into the third. Which part of the substrate does each product copy?
- *(b)* What does each drawing mean for a sucrose that comes to the door?
- *(c)* The law of this chapter says that glucose *or* fructose is in the pocket. Your drawing has room for both at once. Write down the sum of all states with this extra one, if the two do not disturb each other.
- *(d)* Take little sugar, so that the empty pockets count as in $1 + [\mathrm{G}]/K_\mathrm{I} + [\mathrm{F}]/K_\mathrm{I}'$. By which factor do 83.3 mmol/L of each slow the enzyme, with the extra state and without it? What tube would you make?
:::

::: exercise exr:inh-one-atom {level=2 kind=context views=true}
**Change one atom.** Serine and alanine differ by one oxygen atom: CH₂OH against CH₃. Think of a cyclooxygenase that has an alanine at place 530. (This is a change on paper.)

- *(a)* Draw the end of both side chains beside an aspirin. What is missing for the first arrow?
- *(b)* Can aspirin still sit down in the channel? Which of the three kinds of @fig:inh-three-kinds is it now?
- *(c)* Sketch the rate against the time for both enzymes. The aspirin comes at the start and is washed away after 20 minutes.
- *(d)* Somebody makes the same change in chymotrypsin, at the serine that takes the piece of the substrate. Why is the result there much worse for the enzyme itself?
:::

::: exercise exr:inh-two-reasons {level=2 kind=computation}
A run slows down because the substrate gets less *and* because the product is a brake. Take $[\mathrm{S}]_0$ = 40 mmol/L, $K_\mathrm{M}$ = 10 mmol/L, $r_\mathrm{max}$ = 2.0 mmol/(L min) and $a$ = 0.1 L/mmol for a product on the same seat. (Invented.)

- *(a)* Compute the rate when 0, 10, 20 and 30 mmol/L of product have been made, first as if the product did nothing, and then with the brake.
- *(b)* By which factor does the rate fall between 0 and 30 mmol/L? Split it into a factor for each of the two reasons.
- *(c)* Do the same for a product on another seat, with the same $a$. Which of the two kinds gives the lower rate, and where in the run is the difference largest, as a factor?
- *(d)* You see only the run. How would you find out how much each reason does?
:::

## An evening's work

::: exercise exr:inh-general {level=3 kind=derivation}
A brake can sit beside a full pocket and beside an empty one, and not equally well. Let $K_\mathrm{I}$ be its constant on the enzyme with an empty pocket, and $K_\mathrm{I}'$ on the enzyme with the substrate. An enzyme that carries a brake does no work.

- *(a)* Draw the four states. Count the shares, and derive
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{K_\mathrm{M}\left(1 + [\mathrm{I}]/K_\mathrm{I}\right) + [\mathrm{S}]\left(1 + [\mathrm{I}]/K_\mathrm{I}'\right)}. $$
- *(b)* Which values of the two constants give the three cases of this chapter?
- *(c)* Show that the apparent $K_\mathrm{M}$ stays the same only if both constants are equal.
- *(d)* For the brake that fits only beside a substrate, show that both numbers of the law fall by the same factor. What do you see at little substrate?
- *(e)* Take $K_\mathrm{I}$ = 2, $K_\mathrm{I}'$ = 6 and $[\mathrm{I}]$ = 6 mmol/L. What happens to the two numbers of the law?
:::

::: exercise exr:inh-shield {level=3 kind=derivation}
An invented inhibitor "I" makes a bond, and it can do so only in an *empty* pocket. There the rate constant of the loss is $k$ = 0.1 per minute.

- *(a)* The substrate is at $s$ times $K_\mathrm{M}$. Show that the enzyme is lost with the constant $k/(1 + s)$.
- *(b)* What is the half life of the loss without substrate, and with $s = 4$?
- *(c)* What share of the enzyme still works after 20 minutes in each case?
- *(d)* A friend adds the substrate only after 20 minutes. How fast is the enzyme then, as a share of $r_\mathrm{max}$? Compare with the tube that had the substrate from the start.
- *(e)* What did the people of 1975 learn when the natural substrate slowed down the uptake of the label (@sec:inh-washing)?
:::

::: exercise exr:inh-jam-pot {level=3 kind=estimation}
**How many?** A pot holds 240 g of sucrose and so much water that the volume is 0.3 L. Somebody adds a little invertase. Take the numbers of 1913 for it: $K_\mathrm{M}$ = 16.4 mmol/L and $a$ = 0.028 L/mmol.

- *(a)* First guess. The enzyme gets slower while glucose and fructose pile up. When it has fallen to half of its highest rate, how many molecules of the two products are there for each molecule of sucrose that is left? One, five, or fifty?
- *(b)* How many mmol/L of sucrose are there at the start? How many times $K_\mathrm{M}$ is this?
- *(c)* How much sucrose has been split when the rate is half of $r_\mathrm{max}$? Compute the number of *(a)*.
- *(d)* In plain sugar water without a brake, how much sucrose would be left when the rate has fallen to half?
- *(e)* The authors trusted their law up to about 0.4 mol/L of sucrose. What does this do to your answer?
:::

::: exercise exr:inh-ring-opener {level=3 kind=estimation}
Some bacteria have an enzyme that takes penicillin as its *substrate*. It opens the ring of four, and water carries the product away. Suppose that an amount of penicillin works on a wall as long as there is more than one eighth of the start. Without this enzyme its half life in the water is 60 minutes, with the enzyme it is 10 minutes. (All numbers are invented.)

- *(a)* Sketch both curves. When does the work on the wall end in each case?
- *(b)* What share is left after one hour in each case?
- *(c)* This enzyme makes a bond with penicillin too, by a serine, as the wall enzyme does. What is different afterwards? Use the words of @sec:inh-ring.
- *(d)* When may one speak of a *half life* for a substrate of an enzyme at all? Use @eq:mmk-law.

Whether and how long somebody takes an antibiotic is a question for the doctor. No curve on this page answers it.
:::
