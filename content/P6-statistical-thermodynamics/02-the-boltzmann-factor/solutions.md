---
title: Solutions
---

## Check yourself

::: answer chk:bol-next-bar
The bars are 400, 240 and 144 players. Each has 0.6 of the one before it, so the fourth has $0.6\times144 = 86$. With one square for each player the factor is about one half (@ex:bol-small-and-large-store). Here it is larger, so the table is richer. It has $0.6/0.4 = 1.5$ squares for each player.
:::

::: answer chk:bol-count-five
There are two distributions. All five on level 1 have the energy 5, and this is one way. One molecule on level 3 leaves two units, so two are on level 1 and two on level 0: $5!/(2!\,2!\,1!) = 30$ ways. Two molecules on level 3 would need 6 units. So there are 31 ways in all, and two of the ladders stay empty.
:::

::: answer chk:bol-which-is-hotter
Sample B is hotter. Its bars fall more slowly, so each step keeps more. In A each step keeps 0.3, and in B 0.6. To say how hot it is, you must know the size of a step. With the step in kelvin, $T$ is the step divided by $\ln(1/0.6)$. The picture gives you the quotient of the two temperatures without any step: $\ln(1/0.3)/\ln(1/0.6) = 2.4$.
:::

::: answer chk:bol-is-it-the-top
Move two molecules from the middle to the outside. A has 20, 6 and 4: the factor is $6\times5/(21\times5) = 0.29$, so this move is bad. The move back brings one from 0 and one from 2 to the middle, with the factor $20\times4/(7\times8) = 1.43$. So A is not at the top. B has 19, 8 and 3: the outward move gives $8\times7/(20\times4) = 0.70$ and the inward one $19\times3/(9\times10) = 0.63$. Both are below one, so B is at the top. C has 14, 18 and 0: the outward move gives $18\times17/(15\times1) = 20$, far from the top. A and B are the same crowd with the same energy, 14 units for 30 molecules. C is another crowd.
:::

::: answer chk:bol-read-temperature
The first two bars are 0.55 and 0.25, so $T = 200/\ln(0.55/0.25) = 254$ K. Bars 1 and 3 are two steps apart: $T = 400/\ln(0.55/0.111) = 250$ K. The two agree as well as you can read the bars. If they did not, the sample would not be at rest.
:::

::: answer chk:bol-which-fails
*(a)* Yes. A gas at rest has a large store, and shaking hardly feels the other molecules. *(b)* No. The laser is pumped, so the sample is not at rest: the second question stops you. *(c)* No. In a liquid the energy of one molecule depends on its neighbours: the third question. Take a larger thing, in the end the whole sample.
:::

## First steps

::: solution exr:bol-three-and-four
*(a)* The other two share 4, 3, 2, 1 and 0 squares, and that is 5, 4, 3, 2 and 1 ways.

*(b)* 15.

*(c)* Each player is empty in 5 of 15 ways, so $3\times\tfrac5{15} = 1$ player.

*(d)* As even as it can be is 2, 1, 1. The player with two can be any of the three, so there are 3 ways of 15.
:::

::: solution exr:bol-short-ladder
*(a)* The numbers go as $1 : \tfrac12 : \tfrac14$, and the sum is $\tfrac74$. The shares are 57.1, 28.6 and 14.3 %.

*(b)* $0.286\times1 + 0.143\times2 = 0.571$ steps.

*(c)* In a hot store all three are equally full, so the mean goes to one step. It never gets above. The crowd with 30 units for 30 molecules in @ex:bol-climb has just this energy.
:::

::: solution exr:bol-match
*(a)* The steepest curve belongs to the ladder with most molecules at the bottom. Sample 1 has the middle curve, sample 2 the steepest and sample 3 the flattest.

*(b)* 2, 1, 3.

*(c)* When $kT$ is one step, each level has 37 % of the one below. This is sample 1. Its curve goes through 0.37 at the first step.
:::

::: solution exr:bol-one-kj
*(a)* $1000/(8.314\times300) = 0.401$ and $\mathrm{e}^{-0.401} = 0.670$, so 67.

*(b)* $T = 1000/(8.314\times\ln2) = 174$ K.

*(c)* Twice the gap costs the share twice: $0.670^2 = 0.449$, so 45.
:::

## Two ideas at once

::: solution exr:bol-zero-two-three
*(a)* With nobody on level 3, three molecules are on level 2: (3, 3, 0) with 20 ways. With two on level 3, nobody is on level 2: (4, 0, 2) with 15 ways. One molecule on level 3 leaves three units, and the level 2 cannot make three. Together there are 35 ways.

*(b)* Level 0: $(20\times3 + 15\times4)/35 = 3.43$. Level 2: $60/35 = 1.71$. Level 3: $30/35 = 0.86$.

*(c)* Three molecules leave the level 2 with six units. Two of them go to level 3, and one goes to level 0. The condition is $n_2^3 = n_0n_3^2$.

*(d)* From 0 to 2 it is two units: $\sqrt{25.2/58.3} = 0.657$. From 2 to 3 it is one: $16.5/25.2 = 0.655$. The condition: $0.252^3 = 0.0160$ and $0.583\times0.165^2 = 0.0159$.
:::

::: solution exr:bol-iodine-lines
*(a)* $306.9/\ln(1000/410) = 344$ K. Over four steps it is $4\times306.9/\ln(1000/28) = 343$ K.

*(b)* The first pair gives 344 K again. The second pair gives $306.9/\ln(410/300) = 982$ K.

*(c)* "This sample has no temperature for its shaking." The level 2 has too many molecules. Something fills it, such as light or a reaction, or a line of another molecule lies at the same place. The value 344 K from the first pair would be a trap.
:::

::: solution exr:bol-mountain
*(a)* $Mgh = 0.02897\times9.81\times8800 = 2.50$ kJ/mol. $RT$ is 2.27 kJ/mol, so it is 1.10 $RT$.

*(b)* $\mathrm{e}^{-1.10} = 0.33$.

*(c)* The air is colder at the top. A colder gas falls faster, so the true density at the top would be smaller by this. But the air below is often warmer than 273 K, and this works the other way. Winds mix the air all the time, so it is not at rest. For this one you cannot tell the sign without a calculation.
:::

::: solution exr:bol-double-grain
*(a)* The mass goes as $r^3$, so it is 8 times as large, and so is the exponent. $\mathrm{e}^{-8a} = (\mathrm{e}^{-a})^8 = 0.549^8 = 0.0083$.

*(b)* The single grains: $30\times\ln2/\ln(1/0.549) = 34.7$ µm. The double ones have an eighth of this, 4.3 µm.

*(c)* In a mixture the large grains lie near the floor and the small ones far up. The logarithm of the whole number is then no straight line, and no single mass belongs to it. A small error in the radius already spoils the result, since it enters with the third power.
:::

::: solution exr:bol-add-constant
*(a)* $\mathrm{e}^{-(\varepsilon_i+c)/(kT)} = \mathrm{e}^{-c/(kT)}\,\mathrm{e}^{-\varepsilon_i/(kT)}$. The first factor is the same for each state. It cancels when you divide by the sum.

*(b)* For your friend the whole has the energy $E + c$. The store has $E + c - (\varepsilon_i + c) = E - \varepsilon_i$, and that is the same as before. Its ways do not know from where you measure.

*(c)* No. All gaps become larger, and the bars fall faster. It is as if the temperature were divided by this number.
:::

::: solution exr:bol-town
*(a)* When things are passed on at random and nothing is lost, most ways have uneven piles.

*(b)* For example: people work and make new goods, so the sum is not fixed. They choose with whom they trade. They cannot be forced to give the same amount whatever they own. They pay taxes and they help each other. A person with nothing cannot wait for the next draw.

*(c)* The game says nothing about persons. It says that *some* piles are large, and each player has them at times. And a rule that somebody made can be made in another way. A model of molecules is no order to people.
:::

::: solution exr:bol-one-or-ten
*(a)* Set A. Count the moments at zero: there are 9. In the other sets the first bar is 2 and 20.

*(b)* $9/40 = 0.225$. This is near 0.23. With so few moments the good agreement is partly luck.

*(c)* The player started this part of the line with few squares. Moments that follow each other are alike, so 40 moments are not 40 independent looks. The mean of a much longer line goes to 3.

*(d)* When the one player had time to go through all fortunes many times, and when the table is at rest.
:::

## An evening each

::: hint exr:bol-two-kinds
A packet of B is two units, so a place in B keeps $x^2$ for each packet. Then multiply the packets by two to get units.
:::

::: answer exr:bol-two-kinds
*(a)* A step in B keeps $x^2$, so a place in B has $x^2/(1-x^2)$ packets.

*(b)* In units a pair of places has $\frac{x}{1-x} + \frac{2x^2}{1-x^2} = 2$. Multiply by $1 - x^2$: $x(1+x) + 2x^2 = 2 - 2x^2$. This is $5x^2 + x - 2 = 0$.

*(c)* $x = (\sqrt{41}-1)/10 = 0.540$. A has $100\times0.540/0.460 = 118$ units, and B has $200\times0.292/0.708 = 82$. The count of whole packets says 118 and 82 too.

*(d)* A has more. Equal temperature means that one unit costs both the same share of ways. How many units a solid has at this price depends on its ladder.
:::

::: hint exr:bol-four-levels
For (a) take two molecules from one level, or one molecule each from two levels. For (b) each molecule on level 0 lacks one unit, one on level 2 has one too many, and one on level 3 has two too many.
:::

::: answer exr:bol-four-levels
*(a)* Two from level 1 go to 0 and 2: $n_1^2 = n_0n_2$. Two from level 2 go to 1 and 3: $n_2^2 = n_1n_3$. So $n_1/n_0 = n_2/n_1 = n_3/n_2$.

*(b)* What is lacking must be equal to what is too much: $n_0 = n_2 + 2n_3$. Divide by $n_0$: $1 = x^2 + 2x^3$.

*(c)* $x = 0.65$ gives 0.972 and $x = 0.66$ gives 1.011. At 0.657 it is 0.999. The numbers go as 1, 0.657, 0.432 and 0.284, and the shares are 42.1, 27.7, 18.2 and 12.0 %.

*(d)* A molecule on level 1 has just the mean energy. It does not appear in the balance of (b), so it makes no difference if the level exists. The price of a unit is the same, and only the shares are different.
:::

::: hint exr:bol-how-many-draws
For (a) count the pairs of numbers in which this player appears once. For (b) in about a fifth of these draws the giver is empty.
:::

::: answer exr:bol-how-many-draws
*(a)* There are 100 pairs. The player gives in 9 and takes in 9, so the chance is 18 %.

*(b)* Some draws fail, so take 14 %. The player must make about $3.1^2 = 10$ moves, and this takes $10/0.14 = 70$ draws. After two or three times this number the start is forgotten. The lab uses 200 draws, and many games of a program say that this is enough.

*(c)* A given player is now drawn ten times more rarely. So it takes ten times as many draws, about 2000. For each player the number of moves is the same. A real gas has the same feature. A collision mixes two molecules, and all collisions go on at the same time, so a large sample does not need longer than a small one.

*(d)* On average it comes back after 211,915,132 draws. That is 212 million minutes, or 403 years.
:::

::: hint exr:bol-a-zero
The first two heights give a factor. Use it once more.
:::

::: answer exr:bol-a-zero
*(a)* $\ln0$ has no value. The point would lie infinitely far down.

*(b)* The zero is a measurement: fifty looks and not one grain. Leave it out, and you throw away just the looks that say "few". If somebody leaves out zeros and keeps ones and twos, the line becomes too flat.

*(c)* $9^2/40 = 2.0$ grains. The chance of none is $\mathrm{e}^{-2.0} = 0.13$. So a zero comes in one of seven or eight such series, and it does not speak against the factor.

*(d)* Take more looks at the upper height, for example 500 in place of 50. Then about 20 grains are expected. Or compare *counts* with *expected counts*, and not logarithms with a line. Then a zero is a number like all others.
:::

::: hint exr:bol-upside-down
For (b) an energy of 8 units means that 8 of the ten molecules are in state 1.
:::

::: answer exr:bol-upside-down
*(a)* The logarithm of $n_i/n_j$ is negative, so $T$ is negative too.

*(b)* $\binom{10}{8} = 45$ ways and $\binom{10}{9} = 10$ ways. More energy means *fewer* ways. So the slope of $\ln W$ is negative, and by the definition $T$ is negative.

*(c)* When the crowd gives energy away, it gains ways. The normal store gains ways when it takes energy. Both gain, so energy flows from the crowd to the store. It gives heat to every store, also to the hottest one. "Hotter than hot" is the right picture. The number for $1/T$ shows it better than the number for $T$: from cold to hot $1/T$ falls to zero, and then it goes on below zero.

*(d)* On an endless ladder more energy always opens more ways, since there is always a higher step. The slope stays positive. Only a ladder with a top can be filled from above. And a crowd that is upside down is not at rest with its surroundings. The laser must be pumped all the time.
:::
