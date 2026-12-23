---
title: Where the Rules End
---

A rule from the last section makes a clear statement about table salt: more salt, smaller $\gamma$. Let us see how long the salt agrees.

## The curve that turns {#sec:act-turns}

In 1972 Walter Hamer and Yung-Chi Wu, again at the National Bureau of Standards, collected what many laboratories had measured on salts with single charges, and made one table for each of them [@hamer1972]. @fig:act-turns has their numbers for table salt, up to the solution that takes no more salt.

::: figure fig:act-turns {fig=a1-06-salt-turns-round width=0.98}
The mean activity coefficient of table salt at 25 °C, with 30 values from the table, and two other substances as thin lines. Data: [@hamer1972].
:::

The curve goes down as it should, gets flat, and has its lowest point at 1.2 mol/kg with a value of 0.655. Then it goes up again. In the full solution $\gamma_\pm$ is 1.004. The crowd is as dense as it can be, and each ion counts as if it had no neighbours!

Look at the two other lines as well. All three substances have ions with single charges. Up to 0.01 mol/kg you can hardly tell them apart. At 1 mol/kg hydrochloric acid has 0.811, table salt 0.657 and potassium nitrate 0.444. The simple picture sees only charges, so it must give one curve for all three. Beyond about 0.1 it does not matter how well you compute with this picture: it leaves out what makes the three different.

## Water gets scarce {#sec:act-scarce}

What pushes the curve up? Count the water. One kilogram has 55.5 mol of it. In the full solution there are 6.14 mol of salt, so there are nine water molecules for one sodium ion and one chloride ion together (@fig:act-scarce). The ions hold on to the water next to them. When nearly all of the water stands next to an ion, there is little free water left, and the ions behave as if they were in a smaller vessel. They are more eager to leave than their number tells.

::: figure fig:act-scarce {fig=a1-06-water-gets-scarce width=1}
The water for one pair of ions, at 0.1, 1 and 6.1 mol/kg. On the left each blue spot stands for ten molecules, in the other two for one. A drawing with counted molecules.
:::

There is also a simpler effect: ions have a size. Two of them cannot be in the same place, and at 6 mol/kg this matters. Both effects push up, and the cloud pulls down. At 1.2 mol/kg they are in balance for a moment, and this makes the lowest point. For potassium nitrate the pull goes on. People explain it with ions that hold their water less tightly and come together as pairs. These are stories in words. They tell you a direction, and they give you no number.

## Three rules against the data {#sec:act-three-rules}

In @fig:act-rules three rules try to follow the salt. The limiting law leaves it first. The rule in the middle has only the first correction, the $1 + \sqrt I$. It follows longer, and then it runs away downwards, because nothing in it can turn. The rule of Davies turns. But it turns too early, at 0.4 mol/L, and then it shoots up. At 2 mol/L it says 1.02 where the salt has 0.67, and at 6 it says 3.6.

::: figure fig:act-rules {fig=a1-06-rules-and-data width=0.98}
Three rules and the measured values of table salt. Each rule leaves the data at another place. Data: [@hamer1972]; the lines are computed.
:::

| Rule | 1 percent wrong at | 5 percent wrong at | 20 percent wrong at |
| --- | --- | --- | --- |
| limiting law | 0.006 | 0.04 | 0.21 |
| with $1 + \sqrt I$ only | 0.02 | 0.19 | 1.5 |
| Davies | 0.15 | 0.38 | 0.98 |

The table is for table salt, in mol/kg, and the numbers are read between the measured values. For potassium nitrate, Davies is wrong by 5 percent at 0.08 already, and for hydrochloric acid only at 3.4. So 0.98 is not "the limit of Davies". It is his limit for one salt.

You could think that a better rule must exist. There are better ones, but they are not short. The program PHREEQC, with which people compute river water and mine water, takes the rule of Davies when it knows nothing better about an ion with a charge. For brines it has another model, called Pitzer's [@parkhurst2013]. It needs its own numbers for sodium with chloride, for sodium with sulfate, and so on, and each of these numbers comes from measurements. No theory with three numbers in it does the work.

## A map for your next solution {#sec:act-map}

@fig:act-map puts all this on one page. Go along the bottom to your ionic strength, and read what you may use.

::: figure fig:act-map {fig=a1-06-map-of-rules width=1}
Which rule for which solution? The shades say how far a rule is off for table salt. The names above stand at the ionic strengths of @fig:act-bars. For ions with two or three charges each rule ends earlier, because its error in the logarithm counts four or nine times. Near the brine the first row gets pale again by chance: there the measured value passes 1.
:::

- *Below 0.001 mol/L*, like the Amazon: for ions with one charge, forget the crowd. You lose less than 4 percent.
- *Up to 0.01 mol/L*: the limiting law will do.
- *Up to about 0.2 mol/L*, like blood and most buffers: Davies. Expect a larger error for two and three charges.
- *Above 0.5 mol/L*, like sea water: no short rule. Look for constants that somebody measured in this water. For sea water such tables exist. For the sauce on your table they do not.

There is a second way out, and it is the one of most laboratories. Do not correct the crowd: make it the same everywhere. If all your solutions have the same large amount of a salt that takes no part, $\gamma$ is the same in the standard and in the sample, and it drops out of the comparison. This is why some recipes ask for a salt that seems to do nothing. You will use the trick with the electrode in Chapter 12.

::: check chk:act-which-rule
@fig:act-check-rule has three liquids on the line of the ionic strength.

1. For which of them may you use Davies for the ions with one charge?
2. In which one would a table for "0.1 mol/L" be a good choice without any correction?
3. The rule of Davies gives $\gamma = 1.0$ for table salt at about 2 mol/L. Why is this no reason to say that the ions have no crowd there?
:::

::: figure fig:act-check-rule {fig=a1-06-check-which-rule width=1}
For the check. Blood, sea water and a salty sauce. The value for the sauce is computed for 17 g of salt in 100 mL.
:::
