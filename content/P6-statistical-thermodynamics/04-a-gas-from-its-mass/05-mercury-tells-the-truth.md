---
title: Mercury tells the truth
---

A test needs two roads that share no number. Mercury has them. It is a metal, so people have measured its heats from the cold up. And its vapour consists of single atoms, so you can compute its entropy from the mass.

## Two roads to one liquid {#sec:mon-two-roads}

We ask for the entropy of liquid mercury at −38.88 °C. This is its melting point.

*The road up* uses a heater only. Somebody cools solid mercury to 3 K and measures its heat capacity on the way up. The area under $C/T$ gives the entropy of the solid at the melting point. Then the metal melts and takes in the heat of melting. This is the road of P3 (@def:low-standard-entropy).

*The road down* starts in the vapour, above the boiling point. There the formula gives the entropy of the gas. Then the vapour becomes liquid, and the entropy falls by the heat divided by the temperature. Then the liquid cools to the melting point, and the entropy falls once more.

::: figure fig:mon-two-roads {fig=p6-04-two-roads-to-mercury width=1}
Two roads to the same liquid. From below: heats of the solid, and the heat of melting. From above: the formula for the vapour, the heat of vaporization, and the cooling of the liquid.
:::

In 1951 Douglas, Ball and Ginnings at the National Bureau of Standards measured the heats of liquid mercury and put all this together [@douglas1951]. The numbers in this section are theirs. (They used the calorie. We changed it with 4.184 J.)

One step needs care, or the test is empty. From where do you know the heat of vaporization? If somebody computed it with the formula for the gas, you would again compare the formula with itself. So take it from a pressure gauge. Three people had measured at which temperature mercury boils under different pressures, from 349 to 362 °C. The authors took their equation and trust the pressure at the boiling point to 0.03 %. The rule of Clapeyron turns its slope into a heat (@der:ice-clapeyron), and there is no $h$ in this rule.

::: example ex:mon-mercury (The road down)
*The gas.* Mercury boils at $\qty{629.73}{K}$ under one atmosphere. An atom has 200.59 u. With @eq:mon-wavelength $\Lambda = \qty{4.91}{pm}$, and
$$ S_\mathrm{gas} = \qty{8.3145}{J/(mol.K)}\times\left(\ln(\qty{7.24}{}\times10^{8}) + \qty{2.5}{}\right) = \qty{190.4}{J/(mol.K)}. $$

*The jump.* Near the boiling point the vapour pressure grows by 13.68 mmHg for each kelvin. For an ideal vapour the entropy of vaporization is
$$ \frac{\Delta H}{T} = \frac{RT}{p}\,\frac{\mathrm{d}p}{\mathrm{d}T} = \qty{8.3145}{J/(mol.K)}\times\frac{\qty{629.73}{K}}{\qty{760}{mmHg}}\times\qty{13.68}{mmHg/K} = \qty{94.2}{J/(mol.K)}. $$
The authors corrected it for the liquid, which has a volume too, and for the vapour, which is not ideal. They got 94.10.

*The cooling.* From 356.58 °C to −38.88 °C the liquid gives away 27.24 J/(K mol). This is an area under measured heat capacities.

*The liquid.* $190.40 - 94.10 - 27.24 = 69.06$ J/(K mol).

*Look back.* Nothing from below the melting point went in. No heater was in the first line, and no $h$ in the other two.
:::

And the road up? The heats of solid mercury give 60.0 J/(K mol), and the melting adds 10.0. Together these are 69.96 J/(K mol).

::: figure fig:mon-mercury-table {fig=p6-04-mercury-in-numbers width=1}
The two roads line by line, in J/(K mol). They meet within 0.9.
:::

*The mass of an atom and Planck's constant, against a heater in the cold: 69.1 and 70.0.* The difference is one part in two hundred of the entropy of the gas. Think of what goes wrong with a wrong count. If the atoms of the gas had names, and the crystal still counted as one way, the road down would miss by more than 400. If the cell of the gas were twice as large, it would miss by 5.8. The heats see this at once.

## Who is wrong by one? {#sec:mon-who-is-wrong}

The two numbers do not agree fully. Do not hide this. Look for the weak place.

::: figure fig:mon-who-is-wrong {fig=p6-04-who-is-wrong-by-one width=1}
The gap between the two roads, beside the changes that single errors would make. The size of the error in each case is our choice, only the first one is an estimate of the authors.
:::

@fig:mon-who-is-wrong has the candidates. The authors say that their result is not off by more than a few hundredths of a calorie, *if* the equation for the vapour pressure is as good as its makers say. The slope of the vapour pressure would have to be wrong by one percent. The road up goes through heats from 3 K to 234 K, measured by several people. The authors think that the error is more likely there, in the heats at low temperature. *We cannot decide it.* A later paper on the heats of mercury from 15 K on exists [@busey1953], but we know only its title. @lab:mon-mercury-two-roads gives you the numbers, and you can turn each screw yourself.

With the two roads tied together, the formula can also do what no gauge could do in 1951. The liquid at −38.88 °C has a known entropy, and so has the vapour at each pressure. In balance the heat of vaporization joins the two. This gives the pressure over the metal in the cold thermometer: 0.0003 Pa, with $9\times10^{10}$ atoms in each cubic centimetre. They are two thousandths of a millimetre apart. This is the thin vapour of the first pages. Now you see that it was *computed*, and that it can be no test.

::: check chk:mon-another-metal
You want to do the same test with zinc, whose vapour consists of single atoms too. Which cards of @fig:mon-check-zinc do you need for the road down, and which for the road up? Which cards do you not need?
:::

::: figure fig:mon-check-zinc {fig=p6-04-check-vapour-of-another-metal width=1}
Eight cards with things that you can find in a library. Some of them are not needed.
:::

## Where the count fails {#sec:mon-where-it-fails}

The formula has one weak place, and we put it in with open eyes: $q/N$ must be large. What makes it small? A light atom, a low temperature and a crowd.

::: example ex:mon-where-it-fails (Helium gets cold)
Helium at 1 atm. The quotient $q/N = kT/(p\Lambda^3)$ grows as $T^{5/2}$.

| Temperature in K | 300 | 100 | 20 | 4.22 |
| --------------------- | ------: | ------: | ------: | ------: |
| $q/N$ of helium | 320,000 | 20,500 | 367 | 7.5 |

The last column is the boiling point. An atom has only seven or eight states there. Its wave has 425 pm, and by the gas law the next atom is 830 pm away.

*Look back.* Compare argon at *its* boiling point, 87.30 K. It has 460,000 states for each atom. So argon never gets into trouble as a gas. It becomes a liquid long before.
:::

::: figure fig:mon-fails {fig=p6-04-where-the-count-fails width=1}
The number of states for each atom or molecule against the temperature, for four gases at 1 atm. Each line begins at the boiling point. The rule asks for a hundred or more.
:::

::: figure fig:mon-crowd {fig=p6-04-crowd-of-waves width=1}
Argon at 87 K and helium at 4.2 K, each at 1 atm. Each atom is drawn with a disc as wide as its thermal wavelength, on one scale. The places are invented.
:::

In @fig:mon-crowd the waves of helium are half as wide as the way to the next atom. Then it matters what two atoms do when they meet on one state. This is the place where the two rules for boxes part. For helium and hydrogen it is a small correction to the gas. (A larger one is that cold atoms pull at each other. Chapter 10 has it.)

There is a gas that fails at once, even in the heat. The electrons in a piece of copper are free to move, and there are $8.5\times10^{22}$ in each cubic centimetre (@ex:met-electrons-in-a-gram). But an electron is 73,000 times lighter than an atom of argon. Its wave at 25 °C has 4.3 nm. For each electron there are only 0.0003 states below $kT$. Two electrons never share a state. So they have to go up to states with an energy much larger than $kT$, and there they sit. @exr:mon-electrons looks at them.

And the formula fails in one more case, for another reason. A molecule does more than fly. It turns and it shakes. For $\ce{N2}$ the formula gives 150.4 J/(K mol), and tables have 191.6. The missing 41 are the next chapter.
