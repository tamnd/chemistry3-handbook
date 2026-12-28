---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Unless a problem says otherwise, the volume and the flow stay as they are and the tracer moves as the water does. All numbers without a source are invented.

## First steps

::: exercise exr:rtd-half-a-space-time {level=1 kind=computation}
Four vessels have the space time of 40 minutes: a stirred tank, two equal tanks in a row, an ideal tube, and a pipe with a slow flow in layers.

- *(a)* Which share of the water has left each of them after 20 minutes?
- *(b)* After how many minutes has half of the water left the tank?
- *(c)* And after how many has half left the pipe with the layers?
- *(d)* The mean is 40 minutes in all four. In which of them do half of the molecules stay for longer than the mean?
:::

::: exercise exr:rtd-small-table {level=1 kind=computation}
A pulse of 104 g of salt goes into a vessel of 10 L through which 4 L of water run in a minute. The outlet shows:

| $t$, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| $c$, g/L | 0 | 6 | 9 | 6 | 3 | 1 | 0 |

- *(a)* How large is the area, and how much of the salt was found?
- *(b)* Compute the mean, and compare it with the space time.
- *(c)* How large is $E(t)$ at two minutes, and how large is $F(t)$?
- *(d)* Somebody says: "36 percent of the salt come out at two minutes." Correct the sentence.
:::

::: exercise exr:rtd-name-the-vessel {level=1 kind=data views=true}
Use @fig:rtd-known-faces.

- *Symbols:* four tests gave for $\sigma^2/\bar t^{\,2}$ the numbers 0.02, 0.50, 1.0 and 1.6. Give each vessel a name, or say what may be wrong in it.
- *Curve:* sketch $F(t)$ for the first and for the third of these vessels, in one picture and with one space time.
- *Particles:* draw a tank and a tube, each with ten coloured molecules that came in together. The time is half a space time. Which of them are still inside, and where?
:::

::: exercise exr:rtd-mean-too-long {level=1 kind=context}
A tank holds 60 L, and the meter shows 5.0 L/min. A test with salt gives a mean of 15 minutes.

- *(a)* Which of these can be the reason: a dead corner, a short cut, a record that ended too early, a meter that shows too much, a tracer that sticks to the wall?
- *(b)* If it is the meter, how large is the true flow?
- *(c)* How much of the salt will you then think you have found?
- *(d)* How can this number tell you whether it was the meter or the wall?
:::

## Two ideas at once

::: exercise exr:rtd-spread-of-a-table {level=2 kind=computation}
A probe was read every two minutes at first, and later less often.

| $t$, min | 0 | 2 | 4 | 6 | 8 | 10 | 14 | 18 | 24 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $c$, mg/L | 0 | 1 | 5 | 8 | 8 | 6 | 3 | 1 | 0 |

- *(a)* Why is the plain sum of $c$ of no use here?
- *(b)* Make strips, each with its width, its mean height and its middle time. Compute the area and the mean.
- *(c)* Compute $\sigma$ and $\sigma^2/\bar t^{\,2}$. Which row of tanks looks like this?
- *(d)* A colleague stopped at 14 minutes. How much of the area does he miss, and what does he find for the mean and for the number of tanks?
:::

::: exercise exr:rtd-a-wall-in-the-basin {level=2 kind=computation}
A basin of 600 m³ gets 200 m³ of water in an hour. It works like one stirred tank.

- *(a)* After how many minutes has the first tenth left?
- *(b)* A wall with an opening at one end cuts the basin into two halves, and each half is mixed well. What is the time now? The curve of two equal tanks is in @ex:rtd-first-tenth.
- *(c)* The builder can put the wall only so that it cuts off a quarter. For two tanks with the space times $\tau_1$ and $\tau_2$
$$ F(t) = 1-\frac{\tau_1\,\mathrm{e}^{-t/\tau_1}-\tau_2\,\mathrm{e}^{-t/\tau_2}}{\tau_1-\tau_2} . $$ {#eq:rtd-two-unequal}
Find the time of the first tenth by trying.
- *(d)* Does it matter whether the small part comes first or last?
- *(e)* Read from @fig:rtd-first-tenth how long the first tenth would stay in eighteen small basins of the same volume in all.
:::

::: exercise exr:rtd-a-door-in-the-museum {level=2 kind=context}
A museum counts 150 visitors in an hour and has 300 people in its rooms, all day long. Now the shop gets a new door to the street. One third of the visitors walk through it five minutes after they came in, because they only want a card.

- *(a)* How long is the mean stay?
- *(b)* How long do the others stay on average?
- *(c)* The director says: "Our visitors stay for two hours, as they always did." What is true in this sentence, and what does it hide?
- *(d)* Which test, with nothing but slips of paper, would show the door in the curve?
:::

::: exercise exr:rtd-stopped-at-eighty {level=2 kind=data}
A vessel holds 50 L and gets 2.5 L/min. From time zero on the feed is coloured. After half an hour the test is stopped, because the colour for the feed is used up.

| $t$, min | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| $F(t)$ | 0 | 0.16 | 0.37 | 0.52 | 0.64 | 0.73 | 0.80 |

- *(a)* Compute the area above $F(t)$ up to 30 minutes (compare @fig:rtd-e-and-f). Why is the mean longer than this?
- *(b)* Compute $-\ln(1-F)$ for each time and look at the steps. What do you see from ten minutes on?
- *(c)* Use *(b)* to estimate the area that is missing, and the mean.
- *(d)* Is all of the vessel in use?
- *(e)* What did you have to assume, and in which vessel would it be wrong?
:::

::: exercise exr:rtd-how-much-salt {level=2 kind=estimation}
A basin for cooling water holds 50 m³ and is stirred. A probe for salt can tell a change of 0.02 g/L in this water. A lamp and a detector for a permitted dye can tell 1 µg/L.

- *(a)* After three space times one twentieth of the first height is left, and you still want to see it. How many kilograms of salt must the pulse have?
- *(b)* How many grams of dye?
- *(c)* Name two reasons against the salt that have nothing to do with its price.
- *(d)* What must you find out about the water behind the basin before anybody pours in either of them?
:::

::: exercise exr:rtd-two-hours {level=2 kind=context}
*Check a sentence.* A town gets a new basin for its drinking water. On the page of the builder it says (the page is invented):

"(1) The basin holds 400 m³, and at 200 m³ per hour the space time is two hours. (2) So each litre has two hours of contact with the chlorine. (3) After two hours all the water in it is new. (4) With guiding walls the mean contact time becomes longer. (5) With guiding walls the first tenth of the water stays for longer."

- *(a)* Say for each sentence whether it is right, wrong or half right.
- *(b)* Compute with the factors of @sec:rtd-walls how long the first tenth stays, without walls and with a winding way.
- *(c)* Write sentence 2 again, so that it is true.
:::

## An evening each

::: exercise exr:rtd-the-age-inside {level=3 kind=derivation}
A vessel has the distribution $E(t)$ and the mean $\bar t = \tau$.

- *(a)* Show that $\int_0^\infty(1-F)\,\mathrm{d}t = \int_0^\infty tE\,\mathrm{d}t$, by parts. Which property of $1-F$ do you need at late times?
- *(b)* Show in the same way that $\int_0^\infty t\,(1-F)\,\mathrm{d}t = \tfrac12\left(\bar t^{\,2}+\sigma^2\right)$.
- *(c)* Now look *into* the vessel. The *age* of a molecule is the time since it came in. Show that the share of the content with an age between $t$ and $t+\mathrm{d}t$ is $(1-F)\,\mathrm{d}t/\tau$.
- *(d)* So the mean age inside is $\left(\bar t^{\,2}+\sigma^2\right)/(2\bar t\,)$. Compute it for an ideal tube and for an ideal tank. Why is it *half* of $\tau$ in one of them?
- *(e)* Buses come every ten minutes on average, but not evenly. You arrive at any moment. Why can your mean wait be longer than five minutes?
:::

::: exercise exr:rtd-between-two-plates {level=3 kind=derivation views=true}
Water flows slowly and in smooth layers between two wide plates. In the middle between them the speed is 1.5 times the mean speed, $u = \tfrac32\bar u\,(1-y^2/h^2)$, with $y$ from $-h$ to $h$.

- *Symbols:* show that for $t\ge\tfrac23\tau$
$$ F(t) = \tfrac32 s - \tfrac12 s^3 , \qquad s = \sqrt{1-\frac{2\tau}{3t}} . $$ {#eq:rtd-plates}
- *Curve:* compute $F(t)$ at 0.7, 0.8, 1, 2 and 3 $\tau$ and draw it beside the curve of the pipe from @eq:rtd-layered. When does the first molecule leave, and when has half left?
- *Particles:* draw a slice of colour as in @fig:rtd-slow-pipe, once for the pipe and once for the plates, at the moment when the tip reaches the outlet.
- *(d)* A flat channel or a round pipe: which one gives the crowd a narrower spread of times at the start of the curve? Compare the times of the first tenth, too.
:::

::: exercise exr:rtd-a-dead-fifth {level=3 kind=derivation}
A stirred tank has the volume $V$ and the flow $\dot V$. One fifth of the volume is a corner that is mixed in itself. Between the corner and the rest a small stream $q$ goes to and fro. A pulse goes into the main part.

- *(a)* Write the balance of the tracer for the main part, $c_1$, and for the corner, $c_2$.
- *(b)* Integrate the balance of the corner from zero to infinity. What follows for the areas under $c_1$ and $c_2$?
- *(c)* Multiply both balances by $t$ and integrate again. Show that the mean of the outlet is $V/\dot V$, for each $q$ that is not zero.
- *(d)* For $q = \dot V/20$ the curve is a sum of two falling parts, with the times $0.75\,\tau$ and $4.2\,\tau$. The slow part holds 7.1 percent of the area. Which mean does a record give that ends after $3\,\tau$? (@fig:rtd-cut-tail shows this sum for one falling part.)
- *(e)* An engineer reads this record and reports the dead part of @eq:rtd-two-faults. Which number does she write down, and what should she add?
:::

::: exercise exr:rtd-slopes-that-tremble {level=3 kind=data}
A step test gave this table. Each reading can be wrong by 0.02.

| $t$, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $F(t)$ | 0 | 0.16 | 0.36 | 0.60 | 0.77 | 0.83 | 0.92 | 0.94 | 0.98 | 0.97 | 1.00 |

- *(a)* Compute $E(t)$ as the slope from minute to minute and draw it. Where does it say something impossible?
- *(b)* How large can the error of one slope be? Compare it with $E(t)$ at two and at eight minutes.
- *(c)* Do it again with steps of two minutes. What do you gain, and what do you lose?
- *(d)* Compute the mean from the area above $F(t)$. Leave out one reading and compute it again. Why does the mean stay calm while the slope trembles?
- *(e)* The table was made from two equal tanks in a row with 3.0 minutes in all, and errors were added. Draw the true $E(t) = (t/2.25)\,\mathrm{e}^{-t/1.5}$ into your picture. Which of your two curves is closer?
:::

::: exercise exr:rtd-two-in-a-row {level=3 kind=derivation}
A molecule stays for the time $t_1$ in the first vessel and for $t_2$ in the second one. The second vessel does not know how long it was in the first.

- *(a)* Show that the means add: $\bar t = \bar t_1+\bar t_2$.
- *(b)* Show that the squares of the spreads add: $\sigma^2 = \sigma_1^2+\sigma_2^2$. At which step do you need that the second vessel knows nothing of the first?
- *(c)* Take $N$ equal stirred tanks. Show that $\sigma^2/\bar t^{\,2} = 1/N$.
- *(d)* A stirred tank with 2 minutes stands before an ideal tube with 3 minutes. Compute $\sigma^2/\bar t^{\,2}$. How many tanks in a row would you guess from this number? Draw both curves. Are they alike?
- *(e)* What does *(d)* tell you about a vessel of which you know only the mean and the spread?
:::

::: figure fig:rtd-problem-two-ponds {fig=t6-07-problem-two-ponds width=1}
Two ponds side by side. The stream splits into two equal arms and comes together again behind them.
:::

::: exercise exr:rtd-ponds-and-wind {level=3 kind=context}
A village lets its used water run through two ponds, where living things clean it (@fig:rtd-problem-two-ponds). Each pond is mixed well by the wind.

- *(a)* How long is the mean stay in each arm, and how long for the whole crowd? Compare it with the volume of both ponds divided by the whole stream.
- *(b)* Compute $F(t)$ at 20 hours. What would it be in one mixed pond of 800 m³?
- *(c)* Compute $\sigma^2/\bar t^{\,2}$ for the whole. In which row of the table in @sec:rtd-two-faults would you look?
- *(d)* A board in the ditch can share the stream in another way. Which share makes the two ponds look like a single one? Do you have to build anything?
- *(e)* On a still summer day the sun warms the surface, and the large pond is no longer mixed. The inlet and the outlet both lie at the surface. What happens to the crowd? Write a plan of one page: which test on a day with wind and which on a day without, what you measure, for how long, and who downstream must know about it first.
:::
