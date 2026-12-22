---
title: Two numbers
---

A bottle closes 500 metres under a ship. The water in it has 7 °C and a high pressure on it. An hour later it stands on a table in a warm laboratory. You want to know the pH that it had down there, and the carbonate. How would you do it?

You could put a pH meter into the bottle. But heat moves an equilibrium, and pressure does too. The water on the table has another pH than the water down there, though not one atom went in or out. You need something that stays the same on the way up.

What stays the same is a *count*. Two counts are enough.

**The total carbon.** A closed machine in the laboratory adds strong acid to the water. All carbonate and hydrogencarbonate turn into carbon dioxide. A stream of gas that has none carries it out, and the machine catches it and counts it. It counts with an electric current, one electron for each molecule, and it can tell 2000 from 2002. What you get is
$$ C_\mathrm{T} = [\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}]. $$ {#eq:sea-total-carbon}
Heat can turn one form into another. It cannot change the sum.

**The alkalinity.** A chemist takes a second portion, and acid drops into it slowly from a burette, until all the bases have what they can take. This time the count is of protons. Hydrogencarbonate takes one, carbonate takes two, borate one and hydroxide one:

::: definition def:sea-alkalinity (Alkalinity) {lean="none: a definition, with nothing to prove"}
The **alkalinity** of a sea water is the amount of protons that its bases can take, for one kilogram, until all its carbon is $\ce{CO2}$ and all its boron is $\ce{B(OH)3}$. The free protons that are there already count against it:
$$ A_\mathrm{T} = [\ce{HCO3-}] + 2[\ce{CO3^2-}] + [\ce{B(OH)4-}] + [\ce{OH-}] - [\ce{H+}]. $$ {#eq:sea-alkalinity}
:::

(The full definition has a few more members, such as phosphate and silicate [@dickson2007]. In the surface water of the open sea they are small, and we leave them out.)

Look at the right side. You have met it before. It is the sum of the ions that fill the small gap of @sec:sea-small-gap. The big ions fix the gap, so they fix the alkalinity. This is why it stays the same when the bottle warms up, and also when carbon dioxide goes in or out. @fig:sea-alkalinity-as-charge puts the two counts side by side.

::: figure fig:sea-alkalinity-as-charge {fig=p2-13-alkalinity-as-charge width=1}
The same kilogram of water, counted twice. The numbers are micromoles, for the mean of the last ten cruises of the record. The two counts do not see the same things, and this is why both of them are needed.
:::

## From two numbers to all of them {#sec:sea-solve}

The two counts have no pH in them and no carbonate. How do they come out? We have seven unknown amounts, three of carbon, two of boron, $\ce{OH-}$ and $\ce{H+}$. So we need seven equations. Here they are.

::: derivation der:sea-carbonate-system (From the two counts to the pH)
Write $h$ for $[\ce{H+}]$. Each amount is a pure number here, in moles for one kilogram. In sea water at a known temperature and salinity four equilibria hold, with constants that are in the tables:
$$ K_1 = \frac{h\,[\ce{HCO3-}]}{[\ce{CO2}]}, \quad K_2 = \frac{h\,[\ce{CO3^2-}]}{[\ce{HCO3-}]}, \quad K_\mathrm{B} = \frac{h\,[\ce{B(OH)4-}]}{[\ce{B(OH)3}]}, \quad K_\mathrm{W} = h\,[\ce{OH-}]. $$
The total boron $B_\mathrm{T}$ follows from the salinity, because boron is part of the one recipe.

1. *Express all carbon by one form.* The first two equations give $[\ce{HCO3-}] = K_1[\ce{CO2}]/h$ and $[\ce{CO3^2-}] = K_1K_2[\ce{CO2}]/h^2$. Put them into @eq:sea-total-carbon and solve for $[\ce{CO2}]$. Then go back, and you have
$$ [\ce{HCO3-}] = C_\mathrm{T}\,\frac{K_1 h}{h^2 + K_1 h + K_1K_2}, \qquad [\ce{CO3^2-}] = C_\mathrm{T}\,\frac{K_1K_2}{h^2 + K_1 h + K_1K_2}. $$ {#eq:sea-shares}
2. *Do the same with boron.* It has two forms only, so $[\ce{B(OH)4-}] = B_\mathrm{T}K_\mathrm{B}/(K_\mathrm{B} + h)$.
3. *Put all of it into the alkalinity.* Only $h$ is left:
$$ A_\mathrm{T} = C_\mathrm{T}\,\frac{K_1 h + 2K_1K_2}{h^2 + K_1 h + K_1K_2} + \frac{B_\mathrm{T}K_\mathrm{B}}{K_\mathrm{B} + h} + \frac{K_\mathrm{W}}{h} - h. $$ {#eq:sea-balance}
4. *There is one answer and not two.* Let $h$ grow at fixed $C_\mathrm{T}$. More protons in the water means that each base holds more of them and can take fewer. So the right side falls, all the way from a huge number to below zero. It passes the measured value once.
:::

::: lean der:sea-carbonate-system
**A computer checked this.** Lean took the four equilibria, the two sums and the alkalinity, and checked @eq:sea-balance. Then it checked step 4: for each total carbon and each alkalinity there is exactly one $h$ above zero, and not two. It took the constants as given, and it knows nothing of phosphate and silicate, which we left out.
:::

It is the same plan as for a weak acid in @sec:pro-one-root: nothing is lost, the charges add up, the equilibria hold. The equation is longer. But step 4 says that you do not need a formula for its answer. You can *hunt* it.

## The hunt {#sec:sea-hunt}

::: example ex:sea-two-numbers (The sea near Hawaii in 2023)
The mean of the last ten cruises is $C_\mathrm{T} = 2002.2$ and $A_\mathrm{T} = 2304.7$, both in µmol/kg, at 25.75 °C and salinity 35.00. For this water the guide [@dickson2007] gives $\mathrm{p}K_1 = 5.841$, $\mathrm{p}K_2 = 8.954$, $\mathrm{p}K_\mathrm{B} = 8.589$, $\mathrm{p}K_\mathrm{W} = 13.188$ and $B_\mathrm{T} = 415.8$ µmol/kg.

The pH surely is between 7 and 9. Try the middle. At pH 8.0 the right side of @eq:sea-balance is 2281. That is less than the measured 2305, so the pH must be higher. Now it lies between 8 and 9. Try 8.5, and so on:

| step | the pH lies between | try | charge, µmol/kg | so the pH is |
| --- | --- | --- | --- | --- |
| 1 | 7 and 9 | 8.000 | 2281 | higher |
| 2 | 8 and 9 | 8.500 | 2726 | lower |
| 3 | 8 and 8.5 | 8.250 | 2467 | lower |
| 4 | 8 and 8.25 | 8.125 | 2366 | lower |
| 5 | 8 and 8.125 | 8.063 | 2321 | lower |
| 6 | 8 and 8.063 | 8.031 | 2300 | higher |

Each step cuts the space in half, as you see on the right of @fig:sea-solver-steps. After 12 steps it is 0.0005 wide, and in it lies pH = 8.038. With this $h$, @eq:sea-shares gives 1776 of hydrogencarbonate, 215 of carbonate and 11 of carbon dioxide, in µmol/kg.
:::

::: figure fig:sea-solver-steps {fig=p2-13-solver-steps width=1}
The hunt for the pH. Left: the curve is the right side of @eq:sea-balance, and the dots are steps 1 to 4 of the table. Right: the space that is left before each step.
:::

Is the result true? One can test it. On 244 of the cruises somebody also measured the pH in a second way, with a dye that changes its colour. The people who keep the record also computed the pH from the two counts, and the mean difference between their two values is 0.0003. With the constants of this chapter it is 0.0013. A single pair differs by 0.007, as a rule. So two different ways end at the same place.

## What if you forget something? {#sec:sea-forget}

Boron is a rare element in the sea. There is 0.4 mmol of it in a kilogram. Can we leave it out and save some work? @fig:sea-other-weak-acids shows what comes out.

::: figure fig:sea-other-weak-acids {fig=p2-13-other-weak-acids width=1}
The same two measured numbers, solved three times. In the last row the borate is left out too, and the constants are those of pure water at 25 °C, 6.35, 10.33 and 14.00.
:::

Without borate we charge the 91 µmol of its protons to the carbonate, and the pH and the carbonate come out too high. The carbonate is wrong by 39 percent. A small part of the sum can be a large part of what you look for. With the constants of pure water the pH is off by one and a half units. This is the usual way in which a correct method gives a wrong number.

## Two knobs {#sec:sea-two-knobs}

Once you think in the two counts, the sea becomes simple. Whatever happens to its carbon is a step on a map (@fig:sea-two-knobs).

::: figure fig:sea-two-knobs {fig=p2-13-two-knobs width=1 interactive=sea-map}
The pH as a map, at 25.75 °C and salinity 35. Along each slanting line the pH is the same. The arrows are 50 µmol/kg of carbon long, much more than one year brings. Computed from @eq:sea-balance.
:::

*Gas goes in.* The total carbon rises, and the alkalinity stays. You walk to the right, and the pH falls.

*A shell dissolves.* Each $\ce{CaCO3}$ brings one carbon and one carbonate, which can take *two* protons. So you walk one step to the right and two steps up. The pH rises.

*A shell is made.* You walk back the same way, and the pH falls. Does this surprise you? An animal that builds a shell makes the water around it a little more acid, because it takes a base out:
$$ \ce{Ca^2+ + 2HCO3- -> CaCO3 + CO2 + H2O}. $$

You see on the map that the three arrows are not parallel. So a person with both numbers can say *what* happened to the water, and not only that something did. With the pH as the only number you could not tell a new shell from a gas that went in.

::: simulation sim:sea-glass-of-sea (Your own glass of sea) {sim=glass-of-sea}
The program does the hunt for you. Give it two of the four numbers, the alkalinity, the total carbon, the pH and the carbon dioxide of the air, and it prints all the others. Without any it takes the sea near Hawaii.

- Cool the closed bottle to 7 °C with `-t 7`. The two counts stay. What does the pH do?
- Put the water below air with 800 millionths of an atmosphere of carbon dioxide, with `-alkalinity 2304.7 -air 800`. How much of the 215 µmol/kg of carbonate is left?
- Forget the borate with `-borate=false`, or take the wrong constants with `-pure -t 25`, and compare with @fig:sea-other-weak-acids.
:::

::: check chk:two-numbers
1. A glass of sea water warms up in the sun. No gas goes in or out. Which of these change: the pH, the total carbon, the alkalinity, the carbonate?
2. You add 10 µmol of $\ce{NaHCO3}$ to a kilogram of sea water. By how much do the total carbon and the alkalinity grow?
3. In the hunt, how many steps do you need until the space is smaller than 0.01, if it starts with a width of 2?
4. After a storm the total carbon of a bay is higher by 30 and the alkalinity by 60 µmol/kg. What may have happened?
:::
