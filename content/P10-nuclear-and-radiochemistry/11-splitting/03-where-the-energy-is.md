---
title: Where the Energy Is
---

A neutron walks in with the energy of a molecule in warm air. Then two pieces fly apart with seven thousand million times as much. *Who has paid?* Not the neutron. This section does the accounts, twice.

::: figure fig:spt-slow-guest {fig=p10-11-slow-guest-loud-party width=1}
The guest and the party. Left, the energy of motion of a slow neutron, 0.025 eV. Right, that of the two pieces, about 170 million eV. Each step of the scale is a factor of ten.
:::

## From masses {#sec:spt-from-masses}

You know the rule: masses before minus masses after (@law:nls-released). For a split it reads

$$Q = \big(m_\mathrm{U} + m_\mathrm{n} - m_1 - m_2 - k\,m_\mathrm{n}\big)\,c^2.$$ {#eq:spt-released}

Here $m_1$ and $m_2$ are the masses of the two new atoms, and $k$ is the number of free neutrons. All are masses of whole atoms. The 92 electrons are on both sides, since $Z_1 + Z_2 = 92$.

One of the ways in which uranium-235 parts is

$$\ce{^{235}_{92}U + ^{1}_{0}n -> ^{144}_{56}Ba + ^{89}_{36}Kr + 3 ^{1}_{0}n}.$$

Count first. Above: $235 + 1 = 236$ and $144 + 89 + 3 = 236$. Below: $92 = 56 + 36$. *Not one particle is missing.*

::: example ex:spt-one-split (The energy of one split)
*The question.* How much energy does this split set free, for one atom and for one mole?

*Guess first.* Burning one mole of carbon gives 394 kJ. Is it a thousand times as much, a million times, or more?

*The masses* [@wang2021b], in u:

| Before | | After | |
| :--- | ---: | :--- | ---: |
| uranium-235 | 235.043928 | barium-144 | 143.922955 |
| neutron | 1.008665 | krypton-89 | 88.917835 |
| | | 3 neutrons | 3.025995 |
| sum | 236.052593 | sum | 235.866785 |

*The steps.* The difference is 0.185808 u. Times 931.494 MeV/u this is $Q = 173.1$ MeV. In joules it is $173.1 \times 1.602 \times 10^{-13}\ \mathrm{J} = 2.77 \times 10^{-11}$ J. For one mole of splits, multiply by $N_\mathrm{A}$: $1.67 \times 10^{10}$ kJ/mol.

*Look back.* That is 42 million times as much as a mole of carbon gives. The mass that is missing is 0.079 percent of the whole. And a single split has $2.8 \times 10^{-11}$ J. This would lift a fine grain of sand, one microgram, by three millimetres. *One atom* could do that.
:::

Where does the energy come from? All particles are still there. But in the two pieces they are *more tightly bound* than they were in uranium. On the curve of the binding energy each of them goes up by nearly one MeV.

::: figure fig:spt-binding {fig=p10-11-binding-curve-from-the-right width=1}
The right-hand side of the binding curve [@wang2021b], with the way from uranium-235 to barium-144 and krypton-89. The scale does not begin at zero.
:::

$$144 \times \qty{8.265}{} + 89 \times \qty{8.615}{} - 235 \times \qty{7.591}{} = \qty{1190.2}{} + \qty{766.7}{} - \qty{1783.9}{} = \qty{173.0}{}\ \mathrm{MeV}.$$

It is the same number, apart from the rounding. It must be, since the binding energies were made from the masses.

## From the push of two charges {#sec:spt-two-charges}

A sum that is made twice from the same table is no check. So here is one from a different corner, the one that Meitner and Frisch did on the tree trunk. It needs no mass, only a charge and a size.

Think of the first moment after the drop has parted. Two balls with $Z_1$ and $Z_2$ protons touch each other. From here on only the electric push acts, and all its energy turns into motion.

::: derivation der:spt-two-charges (The energy of two touching balls)
For two charges $Z_1 e$ and $Z_2 e$ whose centres are at the distance $d$, Coulomb's law gives the energy $Z_1 Z_2 e^2/(4\pi\varepsilon_0 d)$. Put in the constants for $d = 1$ fm:
$$\frac{(\qty{1.602}{} \times 10^{-19}\ \mathrm{C})^2}{4\pi \times \qty{8.854}{} \times 10^{-12}\ \mathrm{F/m} \times 10^{-15}\ \mathrm{m}} = \qty{2.307}{} \times 10^{-13}\ \mathrm{J} = \qty{1.44}{}\ \mathrm{MeV}.$$
So with $d$ in femtometres
$$E = \qty{1.44}{}\ \mathrm{MeV} \times \frac{Z_1 Z_2}{d/\mathrm{fm}}.$$ {#eq:spt-two-charges}
A ball of charge acts on the outside as if all its charge sat in the centre. If the two balls touch, $d$ is the sum of their radii.
:::

::: example ex:spt-rough-check (A rough check)
*The question.* With what energy do a barium-144 and a krypton-89 push each other apart, if they start as two balls that touch?

*Work.* The radius of a nucleus is about $1.2\ \mathrm{fm} \times M^{1/3}$. This is 6.3 fm for barium and 5.4 fm for krypton, so $d = 11.7$ fm. Then
$$E = \qty{1.44}{} \times \frac{56 \times 36}{\qty{11.65}{}}\ \mathrm{MeV} = 249\ \mathrm{MeV}.$$

*Look back.* The size is right: some hundred MeV, not one and not a million. But it is *too much*, by nearly a half. The masses allow 173 MeV and no more. So the picture of two round balls must be wrong. The pieces are not round when they part. They are still pulled long, their centres are further from each other, and the push is weaker. With $d = 17$ fm the sum comes out right. *A check that fails by a half can teach more than one that fits.*
:::

Meitner and Frisch found about 200 MeV in this way, and they saw at once that the masses gave about the same [@meitnerfrisch1939]. Two ways that know nothing of each other met in one number. After that nobody had to believe them. Everybody could compute it.

## In which form it leaves {#sec:spt-forms}

The number 173 MeV belongs to one pair of pieces, and only to the first moment. There are hundreds of pairs, and the pieces go on to change for a long time. As a mean over all splits of uranium-235 by slow neutrons, tables give this [@wikipediauraniumtwothirtyfive2026].

| Form | MeV | When |
| :--- | ---: | :--- |
| motion of the two pieces | 169.1 | at once |
| motion of the free neutrons | 4.8 | at once |
| gamma rays | 7.0 | at once |
| betas of the pieces | 6.5 | later |
| gamma rays of the pieces | 6.3 | later |
| antineutrinos | 8.8 | later |
| together | 202.5 | |

::: figure fig:spt-forms {fig=p10-11-where-the-energy-goes width=1}
Where 202.5 MeV go, in MeV for one split. Full bars at once, striped bars later, from the decays of the pieces.
:::

Five sixths are motion of the two pieces. They run into the atoms around them, get slow, and what is left is *heat*. The antineutrinos meet hardly anything. They fly out, through the walls, the Earth and you, and nobody gets their share back.

Do our two pieces fit? Barium-144 goes on to neodymium-144, and krypton-89 to yttrium-89. The masses say that this gives another 12.0 and 11.2 MeV. So 173.1 MeV come at once and 23.2 later, 196 together. The mean of the table is 181 at once and 22 later. It fits well for one pair out of hundreds.

::: example ex:spt-gram-and-coal (One gram and two tonnes)
*The question.* Think that each atom in one gram of uranium-235 had split. How much coal gives the same heat, if one kilogram of coal gives 30 MJ?

*Work.* One gram has $6.022 \times 10^{23}/235.04 = 2.56 \times 10^{21}$ atoms. With 173.1 MeV for each, the first pieces of our pair, this makes $2.56 \times 10^{21} \times 2.77 \times 10^{-11}\ \mathrm{J} = 7.1 \times 10^{10}$ J, or 71 GJ. Coal: $71\,000\ \mathrm{MJ}/30\ \mathrm{MJ/kg} = 2400$ kg.

*Look back.* One gram against 2.4 tonnes. This is a sum about atoms, not a description of any machine. The 30 MJ/kg are a round number that we have chosen for a good coal.
:::

::: figure fig:spt-gram-coal {fig=p10-11-gram-and-coal width=1}
One gram beside 2.4 tonnes. The heap of coal is drawn to the scale of the person, and the gram of metal is not: it would be a grain of four millimetres.
:::

::: figure fig:spt-check-neutrons {fig=p10-11-check-count-the-neutrons width=1}
For @chk:spt-count. Three splits of uranium-235 with one neutron. Each line has one gap.
:::

::: check chk:spt-count
Look at @fig:spt-check-neutrons.

1. Fill the three gaps.
2. How many particles are there before and after, in each line?
3. Somebody says: "Mass has become energy, so some particles must have vanished." What do your counts say?
4. In which form does most of the energy leave, and what is it in the end?
:::

*A look back.* The energy was not in the guest. It was in the push of 92 protons, held back by the skin of the drop. And it is some thirty times what an alpha decay gives. Only one question was too easy so far: we have talked about *one* pair. Which pairs are there?
