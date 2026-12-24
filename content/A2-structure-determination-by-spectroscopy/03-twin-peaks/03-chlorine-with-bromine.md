---
title: Chlorine With Bromine
---

Many molecules have both halogens. Do you now need a new theory? No, you need a table with two different sides.

## Two different bags {#sec:twp-two-bags}

The first draw comes from the bag of chlorine and the second one from the bag of bromine. The four fields have the masses 114, 116, 116 and 118 (@fig:twp-mixed-table). Again two fields share a peak, but now they are *not* equal: light chlorine with heavy bromine is common, and heavy chlorine with light bromine is rare.

::: figure fig:twp-mixed-table {fig=a2-03-mixed-table width=1}
One chlorine and one bromine atom. The two sides of the table are different now. The fields on the slanted line have the same mass, and you add them. Computed from the shares of the isotopes [@nistisotopes2015].
:::

::: example ex:twp-one-of-each (One of each, and a piece of a fire gas)
Multiply the shares:

| | ³⁵Cl, 0.7576 | ³⁷Cl, 0.2424 |
| --- | --- | --- |
| ⁷⁹Br, 0.5069 | 0.3840 | 0.1229 |
| ⁸¹Br, 0.4931 | 0.3736 | 0.1195 |

The middle peak is the sum of 0.1229 and 0.3736, and with all digits this is 0.4964. Set it to 100, and the pattern is $77.4 : 100 : 24.1$. This is neither the pattern of two bromine atoms nor that of two chlorine atoms, and nobody mixes it up with them.

Bromochlorodifluoromethane, $\ce{CBrClF2}$, has one atom of each. Its record has a group at 145, 147 and 149 with the heights 6.81, 8.81 and 2.12 [@empaei2025]. Divided by the tallest, that is $77.3 : 100 : 24.1$, and this fits within 0.1. Such a good fit is partly luck.

But the molecule weighs 164, not 145. Its molecular ion is not in the record. The group at 145 is the ion that has lost a fluorine atom, 19 u. It still has both halogens with a signature.
:::

You could have seen the loss without the name of the gas. The first question is always: which atoms are *still* in this ion? @fig:twp-halon goes down the spectrum, and at each group one signature is gone.

::: figure fig:twp-halon {fig=a2-03-halon-measured width=1}
Four groups of one gas, $\ce{CBrClF2}$. From the right: both halogens, bromine only, chlorine only, and the bromine ion without the rest. Each group has its own scale, because their heights differ by more than ten. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__H_1211 of MassBank, CC BY; we drew the bars again from the list.
:::

- 145, 147, 149 with 77 : 100 : 24. Chlorine and bromine are in.
- 129 and 131 with 98 : 100. Bromine is in, and chlorine has gone. The distance is $164 - 129 = 35$.
- 85 and 87 with 100 : 32. Chlorine is in, and bromine has gone, $164 - 85 = 79$.
- 79 and 81 with 100 : 100. This is the bromine atom itself as an ion.

You have taken a molecule apart with two signatures and three subtractions. You know that it has one chlorine and one bromine atom, and that each of them can leave without the other. The rest, 50 u, has no pattern at all. That fits with carbon and two atoms of fluorine, the element with one isotope.

This gas was filled into fire extinguishers under the name halon 1211. It hurts the ozone layer [@epaods2026], and most countries have not made any new one since 1994 [@wikipediahalon2026]. It can make you drowsy and can hurt organs [@pubchem2026]. The laboratory at Empa keeps watch for such gases in the air.

## The family {#sec:twp-family}

With more atoms you do the same thing step by step. Take the pattern that you have, and let one more atom join. Each peak splits into a light and a heavy part, two units apart, and what falls on the same place is added. A computer does this in no time. @fig:twp-family shows twelve members of the family.

::: figure fig:twp-family {fig=a2-03-family-of-patterns width=1}
The family of patterns. Go to the right for one more bromine atom, and down for one more chlorine atom. Find the two patterns in which the first two bars are nearly equal. Computed from the shares of the isotopes [@nistisotopes2015].
:::

::: figure fig:twp-builder {fig=a2-03-pattern-builder width=1 interactive=halogen-patterns}
A pattern to build yourself. You set the number of chlorine and bromine atoms, and the bars follow. The paper shows the pattern with two chlorine atoms and one bromine atom. Computed from the shares of the isotopes [@nistisotopes2015].
:::

And back from a pattern to the atoms? Two rules do most of the work.

1. *Count the peaks* that are two units apart. With $a$ chlorine and $b$ bromine atoms there are $a + b + 1$. The last one can be too small to see, so this is the least number of halogen atoms.
2. *Look at the first step.* M+2 has the height
$$ \qty{32.0}{}\,a + \qty{97.3}{}\,b \quad\text{in percent of M}. $$ {#eq:twp-first-step}

The second rule is exact, and you can see why. To get from the lightest ion to M+2, *one* atom must be heavy. Any one of the $a$ chlorine atoms can do it, or any one of the $b$ bromine atoms, and the ways add. Take the measured group 77 : 100 : 24. The step is $100/77.3 = 1.294$, or 129 percent. The formula gives $32.0 + 97.3 = 129.3$ for one of each. But four chlorine atoms give 128.0! Count the peaks: three visible peaks here, and five for $\ce{Cl4}$, of which four are easy to see. So use *both* rules, and you are safe.

::: check chk:twp-family
1. A pattern begins with 100 : 161. There are four peaks. Which halogen atoms are in the ion?
2. An ion has two bromine atoms and one chlorine atom. What is its M+2 in percent of M?
3. Someone finds 100 : 97 : 1. The last bar could be noise. Why can there not be three chlorine atoms?
:::
