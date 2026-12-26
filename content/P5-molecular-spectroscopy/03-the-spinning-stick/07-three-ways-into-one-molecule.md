---
title: Three Ways into One Molecule
---

**Not yet tested by a person.** The constants are measured. Our own lengths at the end are computed. No reader has done this lab for us yet.

## The question

How long are the two bonds of carbonyl sulfide? You have five radio constants with seven digits or more. Three exchanges lead to an answer. Do all three lead to the same one?

Write down a guess first. The three answers will agree to within ______ pm.

::: lab lab:rgd-ocs-from-isotopes (Five constants and two bonds) {kind=data data=ocs-constants}

You need a pencil and a calculator with a memory. The work takes about an hour and a half. Carbonyl sulfide is poisonous and burns, and nothing in this lab needs the gas.

::: figure fig:rgd-data-table {fig=p5-03-data-ocs-table width=1}
Five kinds of carbonyl sulfide. The constants $B$ for the lowest state are measured [@nisttriatomic]. The first line stands at $2B$, and we computed it from there. The marked atom is the exchanged one.
:::

The masses in u: ¹⁶O 15.99491, ¹⁸O 17.99916, ¹²C 12 exactly, ¹³C 13.00335, ³²S 31.97207, ³⁴S 33.96787.

1. **Moments.** Compute $I = 5.053790\times 10^{9}/B$ for the common molecule and for those with ³⁴S, ¹³C and ¹⁸O. With $B$ in megahertz, $I$ is in u pm². Keep seven digits, because you will need differences.
2. **Differences.** Subtract the moment of the common molecule from each of the other three.
3. **Three questions to three atoms.** With @eq:rgd-where-is-it compute $z_\mathrm{S}$, $z_\mathrm{C}$ and $z_\mathrm{O}$. The mass $M$ of the common molecule is 59.96699 u.
4. **First answer.** The oxygen and the carbon stand on one side of the middle of mass and the sulfur on the other side. Compute O-C as $z_\mathrm{O} - z_\mathrm{C}$ and C-S as $z_\mathrm{C} + z_\mathrm{S}$.
5. **A test.** Does the balance hold? Compute $m_\mathrm{O}z_\mathrm{O} + m_\mathrm{C}z_\mathrm{C}$ and $m_\mathrm{S}z_\mathrm{S}$.
6. **Second answer.** Take only $z_\mathrm{S}$, and get the other two from the balance and the moment, as in @ex:rgd-ocs-two-lengths.
7. **Third answer.** Take only $z_\mathrm{O}$. The balance is $m_\mathrm{S}z_\mathrm{S} - m_\mathrm{C}z_\mathrm{C} = m_\mathrm{O}z_\mathrm{O}$. The rest of the moment is $m_\mathrm{S}z_\mathrm{S}^2 + m_\mathrm{C}z_\mathrm{C}^2 = I - m_\mathrm{O}z_\mathrm{O}^2$.
8. **Compare.** Write the three pairs of lengths in one table. In which digit do they part? Which sentence about the bond must be wrong?

:::

## What we found

Do your own work first.

| Exchange | $\Delta I$, u pm² | $z$, pm |
| --- | ---: | ---: |
| ³⁴S | 20,822.0 | 103.83 |
| ¹³C | 2682.4 | 52.14 |
| ¹⁸O | 54,862.9 | 168.19 |

| Way | O-C, pm | C-S, pm |
| --- | ---: | ---: |
| all three places | 116.05 | 155.96 |
| only the place of the sulfur | 116.29 | 155.96 |
| only the place of the oxygen | 115.51 | 156.59 |

*The balance.* It gives 3315.8 on one side and 3319.6 on the other. For a stiff molecule both would be equal. The difference is one part in a thousand, and the constants are a thousand times better than that.

**What the data say.** O-C is 116 pm and C-S is 156 pm, whichever way you go. The next digit depends on the way. The frequencies are not to blame. We assumed that an exchange leaves the bond as it is, and this is true for the valley and not for the mean length of a shaking molecule (@sec:rgd-pairs-disagree).

**What the data do not say.** You cannot find out from these numbers which of the three pairs is the best. For the lowest point of the valley one needs the combs of molecules that shake more strongly.

**A trap.** A calculator that shows five digits gives nonsense here. In the difference $\Delta I$ for ¹³C the first two of seven digits cancel. Try it once with moments rounded to four digits.

**Change one thing.** The table has a fifth constant, for ³³S. Compute $z_\mathrm{S}$ from it. Is the sulfur at the same place as before? (We get 103.83 pm again, the same within 0.003 pm.)
