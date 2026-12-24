---
title: Problems
---

You need $F = \qty{96485}{C/mol}$, 1 eV for one particle is 96.485 kJ/mol, and a packet of light with the wavelength $\lambda$ has $1239.84/\lambda$ eV, with $\lambda$ in nm. If nothing else is said, take 25 °C and $E_\mathrm{abs} = \qty{4.44}{V}$. All work here is on paper.

## Short ones {#sec:abs-short-ones}

::: exercise exr:abs-other-units {level=1 kind=computation}
Write 4.44 eV in kJ/mol. Write −1104.5 kJ/mol in eV for one particle. A program computes energies with an error of 0.05 eV. How many kJ/mol is this?
:::

::: exercise exr:abs-level-and-back {level=1 kind=computation}
Silver has the potential +0.799 V and lead −0.126 V. At which levels do their electrons lie, counted from rest outside the water? A couple has its level at −4.00 eV. What is its potential, and between which two couples of @ex:abs-levels does it stand?
:::

::: exercise exr:abs-zinc-and-silver {level=1 kind=computation}
Compute the absolute potentials of zinc (−0.762 V) and silver (+0.799 V), once with 4.44 V and once with 4.28 V. Compute the voltage of the cell of both, twice. What do you see?
:::

::: exercise exr:abs-forty-millivolts {level=1 kind=computation}
Two sources differ by 0.04 V. How many kJ/mol are between them? How many percent of the energy of the proton in water is it? By which factor would an equilibrium constant change if this were a real difference for one electron?
:::

::: exercise exr:abs-light-on-potassium {level=1 kind=computation}
Potassium has a work function of 2.29 eV. Which is the longest wave that can free an electron? How much energy does the fastest electron keep in green light of 520 nm? And in red light of 650 nm?
:::

## Two ideas in each {#sec:abs-two-ideas}

::: exercise exr:abs-two-metals-in-empty-space {level=2 kind=computation}
A plate of aluminium (4.06 eV) and a plate of silver whose face has 4.74 eV stand in empty space, 0.10 mm apart. A wire joins them. Which plate has the higher potential just outside, and by how much? How strong is the field in the gap? You put a battery into the wire until the field is gone. What voltage does it have, and which plate does it make higher? What changes if the silver shows its face with 4.52 eV?
:::

::: exercise exr:abs-split-a-salt {level=2 kind=computation}
For one mole at 1 bar and 25 °C the Gibbs energies of formation are: $\ce{H+(g)}$ with its electron waiting outside, 1517.0 kJ; $\ce{Cl-(g)}$, with the electron taken from outside, −239.5 kJ; $\ce{H+}$ and $\ce{Cl-}$ together in water, −131.3 kJ. What do the two ions gain together when they go into water? Split it with −1104.5 kJ for the proton, and then with −1088.4 kJ. Which of your numbers would change if somebody found a third value for the proton?
:::

::: exercise exr:abs-solid-for-water {level=2 kind=data}
@fig:abs-light-splits-water shows three invented solids beside the two couples of water. For each one say whether its electrons can make hydrogen and whether its holes can make oxygen. Which one can do both? How long may the wave of the light be for it? By how much could the step at its face move its edges, up or down, before it fails? Then look at Y and Z. Could they do together what neither can do by itself?
:::

::: figure fig:abs-light-splits-water {fig=p7-14-light-splits-water width=0.8}
Three invented solids, for the problem above. Each has full levels below and empty ones above. The dashed lines are the two couples of water in acid of 1 mol/L.
:::

::: exercise exr:abs-two-peoples {level=2 kind=computation views=true}
On a far planet hydrogen is rare, and the people there use copper as their zero. Draw one line for the energy of electrons and put zinc, hydrogen, copper and silver on it. Then write three columns of numbers beside it: volts against hydrogen, volts against copper, and electronvolts below rest outside. Which column has the same numbers on both planets? Which differences are the same in all three? What must both peoples agree on before they can compare the last column?
:::

::: exercise exr:abs-quick-and-slow {level=2 kind=computation}
An electron in water has the potential −2.88 V, and light needs 3.7 eV to take it out. What is the longest wave of this light? How much energy goes into the turned water, for one electron and for one mole? What would the potential be, if somebody read it from the light and forgot the water? Which couple of the tables would then be close to it, and why would this be a bad mistake?
:::

::: exercise exr:abs-waiting-gas {level=2 kind=computation}
Let the electron not rest, but be a part of an ideal gas of electrons at 1 bar. At 25 °C one mole of it has $H = \tfrac52RT$ and $S = \qty{20.98}{J/(K.mol)}$. Compute its Gibbs energy. By how much does $E_\mathrm{abs}$ of hydrogen change with this rule? Do it again for 60 °C, where the entropy is larger by $\tfrac52R\ln(333.15/298.15)$. Is the agreement at 25 °C a law or luck?
:::

## Longer ones {#sec:abs-longer-ones}

::: exercise exr:abs-voltmeter-from-levels {level=3 kind=derivation}
Start only from levels. Couple 1 has $E_1$ and couple 2 has $E_2$. Two metals stand in them, each at rest with its couple, and from each one runs a wire of copper. The copper in the left wire is level with metal 1, and that in the right wire with metal 2. Show that the outer potentials of the two pieces of copper differ by $E_2 - E_1$. Where does $E_\mathrm{abs}$ drop out? Where do the work functions of the two metals drop out?
:::

::: exercise exr:abs-second-metal {level=3 kind=derivation}
Go round the same trip with a metal M that forms $\ce{M+}$: make a gas of atoms, take one electron from each, put the ions into water. Show that
$$ \alpha(\ce{M+}) - \alpha(\ce{H+}) = F E^\circ(\ce{M+},\text{M}) - \Delta G(\text{M}) + \Delta G(\text{H}), $$
where $\Delta G(\text{M})$ stands for the first two steps of M, and $\Delta G(\text{H})$ for those of hydrogen. Which of the quantities at the right need an assumption? What does this say about differences between ions of the same charge? And what about the difference between $\ce{H+}$ and $\ce{Cl-}$?
:::

::: exercise exr:abs-skin-of-alcohol {level=3 kind=derivation}
A little alcohol is added to the water of a hydrogen electrode. It sits in the skin, and we suppose that the inside stays as it was. Let the step $\chi$ of the skin fall by 0.30 V (an invented number). What happens to the level of the electrons in the platinum, counted from inside the water? What happens to $E_\mathrm{abs}$? What happens to the voltage of a cell with silver chloride that dips into the same water? Name an instrument that would notice the alcohol.
:::

::: exercise exr:abs-an-honest-paragraph {level=3 kind=context}
You wrote this in a report: "The absolute potential of our copper electrode is 4.78 V. This proves that the literature value of 4.44 V is right. Our solid, with a work function of 4.5 eV, will therefore give its electrons to copper ions." You had measured one thing: 0.34 V against a hydrogen electrode. Find three faults. Then write a paragraph of at most six sentences that is honest. Mark each number in it as measured, agreed or assumed.
:::
