---
title: Two Lengths from Two Combs
---

With two atoms all is easy: one number in, one number out. Now take three atoms in a row, oxygen, carbon and sulfur. The molecule $\ce{OCS}$ is straight and has a dipole, so it has a comb as clean as that of carbon monoxide. (Carbonyl sulfide is a poisonous gas that burns. We need only its numbers.)

## One number for two questions {#sec:rgd-one-for-two}

The comb of $\ce{^{16}O^{12}C^{32}S}$ gives $B$ = 6081.492 MHz [@nisttriatomic]. So we know its moment of inertia. But there are two bonds, O-C and C-S. One equation cannot give two unknown lengths (@fig:rgd-ocs-unknown).

::: figure fig:rgd-ocs-unknown {fig=p5-03-ocs-one-comb-two-lengths width=1}
Three atoms in a row, two unknown lengths, and one number that is known. The mark is the middle of mass, 52 pm from the carbon. Drawn with one scale for the distances.
:::

How does the moment depend on the two lengths? For atoms in a row there is a formula without the middle of mass. Take each *pair* of atoms, multiply the two masses with the square of their distance, add, and divide by the whole mass $M$:
$$ I = \frac{m_\mathrm{O}m_\mathrm{C}\,r_1^2 + m_\mathrm{C}m_\mathrm{S}\,r_2^2 + m_\mathrm{O}m_\mathrm{S}\,(r_1+r_2)^2}{M} . $$ {#eq:rgd-three-in-a-row}
Test it with two atoms. There is only one pair, and $m_1m_2r^2/(m_1+m_2)$ is $m_\mathrm{r}r^2$, as it must be.

If $I$ is fixed, a longer O-C must be paid with a shorter C-S. All the pairs that are allowed lie on a curve. The true molecule is one point of it, and one comb cannot say which.

## Change an atom and not the bond {#sec:rgd-change-an-atom}

A few in a hundred sulfur atoms are ³⁴S. In a molecule with this atom the electrons are the same, so both bonds have the same length. But the moment is different. That gives a second curve, and the two curves cross (@fig:rgd-crossing).

::: figure fig:rgd-crossing {fig=p5-03-crossing-lines-of-ocs width=1}
Each isotope gives one curve of possible pairs. Left, the curves of the common molecule and of the one with ³⁴S lie on top of each other. Right, one curve minus the other, much enlarged: they cross at 116.3 pm for O-C, and that is 156.0 pm for C-S. The slopes are nearly the same, so a small shift of one curve moves the crossing far. Calculated from measured constants [@nisttriatomic].
:::

You can find the crossing with a pencil. There is a short way that shows more than the crossing itself: an exchange asks *one atom* where it stands.

Let the exchanged atom stand at the distance $z$ from the middle of mass, and let its mass grow by $\Delta m$. The middle moves a little towards it. The moment grows by
$$ \Delta I = \frac{M\,\Delta m}{M + \Delta m}\,z^2 . $$ {#eq:rgd-where-is-it}
This is again a pair with a reduced mass: the old molecule, all in its middle, and the small extra mass at the distance $z$.

::: example ex:rgd-ocs-two-lengths (Both bonds of OCS)
The common molecule has $B$ = 6081.492 MHz. With ³⁴S it is 5932.838 MHz [@nisttriatomic]. How long are the two bonds?

A guess first. A carbon-oxygen double bond in carbon dioxide has 116 pm. Sulfur is larger than oxygen.

*The moments.* In atomic mass units, picometres and megahertz, $I = 5.053790\times 10^{9}/B$. So the two moments are 831,011 and 851,834 u pm², and $\Delta I$ = 20,822 u pm².

*Where is the sulfur?* $M$ = 59.967 u and $\Delta m$ = 1.99580 u, so the reduced mass of the extra piece is 1.93151 u. Then $z_\mathrm{S}^2 = 20{,}822/1.93151 = 10{,}780$, and $z_\mathrm{S}$ = 103.83 pm.

*Where are the other two?* They stand on the other side, and they must hold the balance and bring the rest of the moment:
$$ \qty{15.9949}{}\,z_\mathrm{O} + 12\,z_\mathrm{C} = \qty{31.9721}{} \times \qty{103.83}{} = \qty{3319.6}{}, $$
$$ \qty{15.9949}{}\,z_\mathrm{O}^2 + 12\,z_\mathrm{C}^2 = \qty{831011}{} - \qty{31.9721}{} \times \qty{10780}{} = \qty{486350}{} . $$
Take $z_\mathrm{O}$ from the first equation and put it into the second. The answer is $z_\mathrm{C}$ = 52.1 pm and $z_\mathrm{O}$ = 168.4 pm.

*The bonds:* O-C is $168.4 - 52.1 = 116.3$ pm, and C-S is $52.1 + 103.8 = 156.0$ pm, when you carry one digit more.

*What this means:* two radio lines and three masses give both lengths. The equation with the squares has a second answer, with a negative length, and we throw it away.
:::

This trick is the daily work of the people who measure the shapes of molecules. For each atom that you want to find, you need one exchange.

## Why another pair says something else {#sec:rgd-pairs-disagree}

Now the test. Take the same common molecule, but exchange another atom.

| Exchanged atom | $B$, MHz [@nisttriatomic] | O-C, pm | C-S, pm |
| --- | ---: | ---: | ---: |
| ³⁴S for ³²S | 5932.838 | 116.29 | 155.96 |
| ¹³C for ¹²C | 6061.925 | 116.29 | 155.96 |
| ³³S for ³²S | 6004.922 | 116.31 | 155.95 |
| ¹⁸O for ¹⁶O | 5704.861 | 115.51 | 156.59 |

The first three agree within 0.02 pm. The last one is off by 0.8 pm. The frequencies are good to seven digits or more, so it is no fault of the machine (@fig:rgd-crossings).

::: figure fig:rgd-crossings {fig=p5-03-crossings-that-miss width=1}
The crossings, much enlarged. The level line is the curve of the common molecule, and the other four are drawn as their distance from it, in thousandths of a picometre. They do not cross it at one point. The whole picture is 2 pm wide. Calculated from measured constants [@nisttriatomic].
:::

The fault is in the sentence "both bonds have the same length". The *valley* is the same, for the electrons do not care about a neutron. But the atoms shake in the valley, and a heavier molecule shakes less. It sits deeper, where the valley is less lopsided, and its mean length is a little shorter (@fig:rgd-deeper). In carbon monoxide this was 0.006 pm.

::: figure fig:rgd-deeper {fig=p5-03-why-the-crossings-miss width=1}
One valley, two molecules. The heavier one sits deeper, and the middle of its motion lies a little farther to the left. The difference is drawn much too large.
:::

Is this enough for 0.8 pm? It is, because our way of computing makes a small thing large. We get the places from the small *difference* of two large moments. If only one part in 20,000 is added to the moment of the molecule with ¹⁸O, the answer moves from 115.51 to 115.74 pm. Do the same with ³⁴S, and O-C moves by a whole picometre.

So what is "the length of the bond"? For each molecule there is a mean length of its lowest state, and the means differ in the fifth or sixth digit. Under them all there is one lowest point of the valley. A length with six digits means nothing until somebody says which one it is.

::: check chk:rgd-which-isotope
@fig:rgd-check-isotope shows an invented straight molecule with three atoms, X, Y and Z. The middle of mass is marked.

1. For which atom does an exchange change the comb most?
2. For which atom does an exchange tell you next to nothing about the lengths, and why?
3. Somebody exchanges Y, and $B$ does not change at all within the last digit. Where does Y stand?
:::

::: figure fig:rgd-check-isotope {fig=p5-03-check-which-isotope width=1}
For @chk:rgd-which-isotope. A straight molecule with three atoms and the distances of its atoms from the middle of mass. All numbers are invented.
:::
