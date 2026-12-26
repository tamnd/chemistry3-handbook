---
title: From lithium to stone
---

What would the world look like if electrons did not mind? Let them have the plus sign for the length of one page, and keep all else as it is: the charge, the mass and the laws of motion.

## The lithium that could be {#sec:spi-lithium-that-could-be}

All three electrons of lithium now go into 1s. They push each other, so each one feels a little less than the full nucleus. Chapter 8 shows how to find the best cloud for helium, and the same calculation works for any number of electrons in one orbital. We only use its result. With $N$ electrons in one 1s function around the charge $Z$,
$$ \zeta = Z - \tfrac{5}{16}(N - 1), \qquad E = -N\zeta^2 \times \qty{13.606}{}\ \mathrm{eV} . $$ {#eq:spi-all-in-1s}
The number $\zeta$ is the charge that the cloud seems to feel, and the hill of the cloud is at $52.9\ \mathrm{pm}/\zeta$.

::: example ex:spi-lithium-that-could-be (Three in 1s)
For lithium $\zeta = 3 - 0.625 = 2.375$, and $E = -3 \times 2.375^2 \times 13.606 = -230.2$ eV. The hill lies at 22 pm. Take one electron away. For two electrons $\zeta = 2.6875$ and $E = -196.5$ eV. So the first electron costs $230.2 - 196.5 = 33.7$ eV.

Measured are 5.39 eV for the first electron and 203.49 eV for all three together [@kramida2024]. Try the same formula where all electrons *are* in 1s: for helium it gives 77.5 eV, and 79.0 eV are measured. So the formula is good to 2 % where it may be used. For lithium it is wrong by 13 % in the sum and by a factor of six in the first electron (@fig:spi-two-lithiums).
:::

::: figure fig:spi-two-lithiums {fig=q1-06-two-lithiums width=1}
The lithium that could be and the real one. Left: the price of the first electron, computed for electrons with the plus sign and measured. Right: the shapes of the clouds, to one scale. Each ball holds nine tenths of its cloud. The 1s cloud and the 2s cloud are schematic functions with one exponent each.
:::

There is more in the sum than a misfit. In Chapter 7 you will see that a guessed function never gives an energy below the true one. If the electrons of lithium could share 1s, the true energy would have to be at $-230.2$ eV or *below*. It is measured at $-203.5$ eV. So they cannot.

## A table without rows {#sec:spi-table-without-rows}

Go on along the elements, and always put all electrons into 1s. The first electron costs 13.6 eV for hydrogen, 23.1 for helium, 33.7 for lithium, 45.5 for beryllium, and so on up to 333 eV for argon. The hill moves inward, from 53 pm to 4 pm. Each atom is smaller than the one before and holds its electrons tighter (@fig:spi-table-without-pauli). Nothing repeats. No atom has an outer electron that is easy to take, and none has a free place that waits for one. So there are no groups and no rows, no metals and no salts. There is only one kind of element, eighteen times, each a little tighter than the last.

::: figure fig:spi-table-without-pauli {fig=q1-06-table-without-pauli width=1}
The first 18 elements of a world where electrons do not mind. The number is the price of the first electron in eV, from @eq:spi-all-in-1s. The circle shows the size of the cloud. The places are those of our table, but nothing repeats.
:::

Now look at the measured prices (@fig:spi-ionization-in-a-row). They rise, and then they fall, after helium, after neon and after argon (its fall is not in the picture). Each fall is an electron that finds all the cheap states taken and has to begin a new level farther out. The level $n$ has $n^2$ orbitals (Chapter 5) and each takes two electrons. So there are 2 places with $n = 1$ and 8 with $n = 2$. The first two rows of the table have the lengths 2 and 8.

::: figure fig:spi-ionization-in-a-row {fig=q1-06-ionization-in-a-row width=1}
The first ionization energies from hydrogen to argon. Dots: measured [@kramida2024]. Broken line: electrons with the plus sign, computed. The two agree for the first two elements and then never again.
:::

The third row has 8 elements and not 18. The sign by itself does not explain that; you also need to know that 3d costs more than 4s in the atoms after argon. In P1 this is the ladder of the levels (@sec:pul-ladder), and in P5 it gets its reasons.

## Why the stone is hard {#sec:spi-stone}

Press your hand on a table. It does not go in. The charges by themselves do not explain this. Take two helium atoms, for example. At room temperature real ones pass each other and make no molecule. We computed what they would do if all four electrons could share one orbital around both nuclei, as the two of hydrogen do. They would bind each other with about 25 eV, five times as strongly as two hydrogen atoms, and the nuclei would be only 44 pm apart. A bigger crowd would sink together even further.

They do not, because the clouds cannot simply lie over each other. In helium, or in an ion of a salt, the states near the nucleus are full. When two full clouds are pushed into one room, the room has too many electrons for its lowest state, and some must climb to a higher one (@fig:spi-squeezed-stone). Your hand would have to pay for that.

::: figure fig:spi-squeezed-stone {fig=q1-06-squeezed-stone width=1}
Two full rooms are pushed into one. Four electrons do not fit into the lowest state, so two of them climb. The levels are those of a flat box of 0.3 nm, computed.
:::

A box gives the size of the price. Take two rooms of 0.3 nm, about the size of an atom, with two electrons in the lowest level of each. In such a room the lowest level is $0.376/0.3^2 = 4.18$ eV. In all, the four have $4 \times 4.18 = 17$ eV. Now put all four into *one* such room. Two stay in level 1 and two must go to level 2, which costs four times as much: $(2 \times 1 + 2 \times 4) \times 4.18 = 42$ eV. The bill is 25 eV. A bond pays 2 to 5 eV. This is a model with one direction and hard walls, and in a real atom the clouds overlap only at their edges when you press. But it shows why the push begins so suddenly. A little more overlap, and the price is far above everything that chemistry has to offer.

So a stone is hard for two reasons, and you need both. The pull of the charges holds its atoms together. The sign keeps them from sinking into each other.

## More electrons, more room {#sec:spi-more-room}

One stone is one thing, and a mountain is another. Take $N$ electrons in the *same* box. Without the rule all of them sit in level 1 and the energy is $N$ times $E_1$. With the rule they fill the levels in pairs, and the sum of the squares gives
$$ E = 2\,(1^2 + 2^2 + \ldots)\,E_1 = \frac{N(N + 1)(N + 2)}{12}\,E_1 \qquad (N \text{ even}). $$ {#eq:spi-many-in-a-box}
Check it: for $N = 2$ it is $2E_1$, and for $N = 4$ it is $10E_1$, as in the squeezed room. For ten electrons it is $110E_1$ in place of $10E_1$ (@fig:spi-energy-grows-faster).

::: figure fig:spi-energy-grows-faster {fig=q1-06-energy-grows-faster width=0.9}
The energy of $N$ electrons without charge in one flat box, with the rule and without it. Computed.
:::

If you want to keep the energy for each electron low, you must give the electrons a larger box when there are more of them. Matter does so. Two litres of water take twice the room of one litre, and you have never wondered about it. For electrons with the plus sign it would not be so. The more you bring together, the tighter all of them would be bound. This has been proved for whole crowds of nuclei and electrons, first by Dyson and Lenard in 1967 and 1968, and later more simply by Lieb and Thirring in 1975 [@wikipediastabilityofmatter2026]. The proofs are long, and we only name them.

One sign, then: it keeps two electrons of equal spin apart, it gives the table its rows, and it gives a stone its size.

::: check chk:spi-stone
1. An element has the ionization energies 8.3, 25.2, 37.9, 259 and 340 eV. How many electrons are outside the 1s orbital? Which element is it?
2. What stops your hand on the table, if you had to say it in two sentences (@fig:spi-check-stone)? The word "solid" is not allowed.
3. Six electrons are in a box in the lowest state. How large is the energy, in $E_1$? How large would it be without the rule?
4. Would helium be different in a world where electrons do not mind?
:::

::: figure fig:spi-check-stone {fig=q1-06-check-stone width=0.85}
For question 2. One finger of the hand, the table, and an enlarged view of the place where they touch.
:::
