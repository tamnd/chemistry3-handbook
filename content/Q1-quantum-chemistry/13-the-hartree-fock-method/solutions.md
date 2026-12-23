---
title: Solutions
---

## Check yourself

::: answer chk:scf-circle
1. Step 2. There the push of the average cloud takes the place of the push of the electrons. Guess, solving and comparing only cost rounds or decimals.
2. After round 5. From round 3 to 4 the energy still changes by 0.0010 $E_\mathrm{h}$, and from round 4 to 5 by less than 0.0001. So round 4 was good enough already, but you know it only one round later. The electrons change by 0.003 from round 4 to 5 and by 0.0002 from round 5 to 6. For the cloud you need round 6.
3. None. There is no other electron, so the push is not there and the first matrix is the last one.
4. Yes. The cloud went from 0.3 too many to 0.1 too few. It swings, but each swing is smaller, by a factor of three.
:::

::: answer chk:scf-terms
1. Four electrons make six pairs, so six $J$. The three electrons with spin ↑ make three pairs with equal spins, so three $K$.
2. $\varepsilon_2 = h_2 + J_{22} + 2J_{12} - K_{12} = -1.5890 + 0.3432 + 0.9618 - 0.0254 = -0.3094$. The table has 0.309 as the price.
3. $J$ and $K$ become zero, since both are a push. $h$ has the motion and the pull of the nucleus and stays.
4. The sum of the levels has the push of the two electrons twice. The energy is −2.86, and this fits the measured price: 0.92 for the first electron and 1.94 for the second one, which nobody pushes any more, if the orbitals stay as they are.
:::

::: answer chk:scf-bells
1. $P = (1.5 \cdot 0 + 0.5 \cdot 2)/2 = 0.5$ bohr, near the narrow bell. Its exponent is 2. In the figure this is place A.
2. By $\mathrm{e}^{-3} = 0.050$. The overlap goes from $\mathrm{e}^{-1}$ to $\mathrm{e}^{-4}$.
3. The pull always is. The motion between two centres can be: with @eq:scf-kinetic it is negative as soon as $2\mu R^2$ is larger than 3. Overlap and push of two bells are positive.
4. $p = 4$ and $q = 2$, so $2\sqrt{2/\pi} = 1.596$. With $g$ = 0.5 it was 0.798. Four times the exponent makes the bell half as wide and the push twice as large, as for two charges at half the distance.
:::

::: answer chk:scf-card
1. $(21|22) = (22|12) = 0.3118$. $(22|11) = (11|22) = 0.6057$. $(21|12) = (12|12) = 0.1773$.
2. Four: $(11|12)$, $(11|21)$, $(12|11)$ and $(21|11)$.
3. $S$ stays, because it only knows the width *compared with* the distance. The push $(11|11)$ becomes twice as large, since all distances are half as long.
4. Six products, and $6 \cdot 7/2 = 21$ pushes.
:::

::: answer chk:scf-rounds
1. The count of the electrons. $P_{11} + 2P_{12}S + P_{22} = 1.334 + 2 \cdot 0.200 \cdot 0.4508 + 0.517 = 2.03$ and not 2. $P_{12}$ and $P_{22}$ have changed places.
2. $\tfrac12P_{11}(11|11)$, with 1.13. It is the push of the other electron at the helium.
3. Two functions give two orbitals. The upper one belongs to an electron that comes from outside, and you need it in Chapter 14, where the ground state gets a little of it.
4. The push of the two nuclei, 1.3669. The molecule has −2.8607.
:::

::: answer chk:scf-limit
1. Both. The functions first: from the smallest set to a good one the energy falls by 0.09. Then one determinant stays 0.045 above the other way, and no larger set changes this. So for 0.01 $E_\mathrm{h}$ you need a good set *and* a better method.
2. Longer. The computed bonds of the table in @sec:scf-molecules are all too short.
3. The missing 0.4 percent are 13.8 eV, more than any bond has. What counts is how much of it is *the same* in the atoms and in the molecule, and the share does not say this.
4. The last line but one. In place of `2*c1*c1` write `(P11 + 2*c1*c1)/2`, and the same for the other two.
:::

## First steps

::: solution exr:scf-next-density
*(a)* $P_{11} = 2 \cdot 0.8168^2 = 1.3343$, $P_{12} = 2 \cdot 0.8168 \cdot 0.3163 = 0.5167$, $P_{22} = 0.2001$.

*(b)* $1.3343 + 2 \cdot 0.5167 \cdot 0.4508 + 0.2001 = 2.000$.

*(c)* $1.3343 + 0.5167 \cdot 0.4508 = 1.567$. This is the second cloud of @ex:scf-heh-round-by-round.
:::

::: solution exr:scf-energy-from-a-matrix
*(a)* $E_\mathrm{el} = \tfrac12 \cdot 0.6027 \cdot \left[2(-1.1204 - 0.3655) + 2(-0.9584 - 0.5939)\right] = 0.6027 \cdot (-3.0382) = -1.8311$. With the protons, −1.1168. The last figure comes from rounding.

*(b)* With equal parts the level is $(F_{11} + F_{12})/(1 + S) = -0.9594/1.6593 = -0.5782$.

*(c)* It does not say the distance (1.4 bohr), it does not say the functions (one for each atom, three bells), and it does not say the method (one determinant). It also does not say that zero is four separate particles, so that the bond is only 0.117 of it.
:::

::: solution exr:scf-terms-of-carbon
*(a)* Six $h$. Six electrons make 15 pairs, so 15 $J$. Three electrons have spin ↑ and make 3 pairs, and the three with spin ↓ make 3 more. So 6 $K$.

*(b)* Three orbitals give $2 \cdot 3 = 6$ terms $h$. In the double sum the three terms with $a = b$ give one $J_{aa}$ each. For each of the three pairs of orbitals, $ab$ and $ba$ together give $4J_{ab} - 2K_{ab}$. The sum is $3 + 12 = 15$ and $6$.

*(c)* Now four electrons have spin ↑ and two have spin ↓. $h$ and $J$ stay 6 and 15. The $K$ are $6 + 1 = 7$. The new one is between the two 2p orbitals. And the push of the last two is smaller already without it, because they are in different clouds. This is the rule of Hund, as a count.
:::

::: solution exr:scf-which-card-is-wrong
A is right. In B the overlap is larger than 1, and two normalized functions cannot share more than all. In C $(12|12)$ is larger than $(11|22)$. The cloud between the atoms holds only $S$ = 0.66 of an electron, so its push on itself must be the smaller one. In D $(11|12)$ is negative, but both clouds are positive everywhere, and two such clouds push each other.

Would you have found a mistake like 0.5697 turned into 0.5679? No rule finds this one. For it you need a second person who reads the numbers aloud.
:::

## Two ideas, or a graph

::: solution exr:scf-middle-of-a-product
*(a)* The left side is $(g + g')x^2 - 2(gA + g'B)x + gA^2 + g'B^2$. The right side has $px^2 - 2pPx + pP^2 + \mu(A - B)^2$. The terms with $x^2$ and with $x$ agree by the choice of $p$ and $P$. For the rest, multiply by $p$: the left side is $(g + g')(gA^2 + g'B^2)$ and the right side is $(gA + g'B)^2 + gg'(A - B)^2$. Both are $g^2A^2 + g'^2B^2 + gg'(A^2 + B^2)$.

*(b)* $P = (9 \cdot 0 + 1 \cdot 1.8)/10 = 0.18$ bohr from the oxygen.

*(c)* The centre goes to the narrow bell, and $\mu$ goes to $g'$: the narrower a bell is, the better it reads the value of the wide one at its own place.
:::

::: solution exr:scf-equal-start
*(a)* $P(2 + 2S) = 2$, so $P = 1/1.4508 = 0.6893$.

*(b)* $F_{11} = -1.5444$, $F_{12} = -1.1145$, $F_{22} = -0.8935$. The energy of the first cloud is −4.0480. The level is −1.6966 and $k = 2.297$.

*(c)* The new cloud has $P$ = 1.2642, 0.5504 and 0.2396, and the energy −4.2271. The end with this card is −4.2274, so you are 0.0002 away after a single round. The start is much better than "no push", because it is a cloud at all. And no cloud of one orbital from these two functions can lie below the end: that is the principle of Chapter 7.
:::

::: solution exr:scf-hydrogen-at-two-bohr
*(a)* $(11|11)$. It belongs to one atom and does not know the distance.

*(b)* $h = (-0.9544 - 0.6294)/1.4628 = -1.0827$. $J = (0.7746 + 0.4595 + 4 \cdot 0.2832 + 2 \cdot 0.1352)/(2 \cdot 1.4628^2) = 2.6373/4.2796 = 0.6163$. The protons add 0.5. The sum is $-2.1654 + 0.6163 + 0.5 = -1.0491$. With all figures it is −1.0492.

*(c)* 0.163 $E_\mathrm{h}$, or 4.4 eV. The bond itself has less than 5 eV. So the choice of the functions decides whether you see a bond or not.
:::

::: solution exr:scf-equal-spins
*(a)* I: $J_{ab}$. II: $J_{ab} - K_{ab}$.

*(b)* In state I the two electrons do not know of each other. Both are at the left place sometimes: $a$ is there and the small part of $b$ too. In state II the function is $a(1)b(2) - b(1)a(2)$. For two electrons at the same place both terms are equal, and the difference is zero. So the mark for "both at the same place" is small in I and missing in II.

*(c)* Two electrons with equal spins are never found at the same place, and seldom near each other. The largest pushes come from the times when two electrons are close. These times are missing.

*(d)* If the two orbitals share no place at all, the product $ab$ is zero everywhere, and so is $K_{ab}$. Two electrons in two molecules that are far apart do not care about their spins.
:::

::: solution exr:scf-prices-of-water
*(a)* The levels ask too much: 36.61 against 32.4 is 4.2 eV or 13 percent, 19.30 against 18.72 is 0.6 eV or 3 percent, 15.72 against 14.82 is 0.9 eV or 6 percent, 13.73 against 12.62 is 1.1 eV or 9 percent.

*(b)* The first one, the orbitals that are not allowed to close up. The lost correlation is smaller here.

*(c)* No. The levels go down by about 0.1 eV, so the misses get a little larger. They are errors of the theorem and not of the functions.

*(d)* To say which peak of the measured spectrum belongs to which orbital. For the price itself you would take a better method. And look at the peak at 32.4 eV: the paper describes other signals around it, so "one orbital, one peak" is no longer true that deep.
:::

::: solution exr:scf-three-starts
*(a)* Three walks end at −4.2275. All three are there after four rounds, to the four decimals. The fourth ends at −1.8432 after about six.

*(b)* It is self-consistent. The condition only says that the orbital fits to its own push. It is not the lowest state: the energy lies 2.4 $E_\mathrm{h}$ higher.

*(c)* The function has a zero between the nuclei. Most of the cloud, 1.88 electrons, is at the hydrogen, with a small hill at the helium and nothing in between. Beside the usual cloud this is the wrong way round.

*(d)* Whether the lowest orbitals were used, whether another start gives a lower energy, and whether a small push out of the place at rest leads back to it or away. The word "converged" says none of the three.
:::

::: solution exr:scf-size-of-the-job
*(a)* 16 GB are $2 \cdot 10^9$ numbers. $N^4 = 1.6 \cdot 10^{10}$, so $N \approx 356$. This is a molecule with ten to twenty heavy atoms.

*(b)* By 16.

*(c)* $1.25 \cdot 10^{11}/10^7 = 12\,500$ s, or 3.5 hours. The integrals do not depend on the orbitals, so once is enough, *if* there is room for them. 1000 GB are much, so programs often compute them again in each round and leave out those that are nearly zero.
:::

## An evening

::: hint exr:scf-overlap-of-two-bells
Use @eq:scf-product and the area $(\pi/p)^{3/2}$. Both factors $(2g/\pi)^{3/4}$ and $(2g'/\pi)^{3/4}$ stay before the integral.
:::

::: solution exr:scf-overlap-of-two-bells
*(a)* $S = \left(\frac{2g}{\pi}\right)^{3/4}\left(\frac{2g'}{\pi}\right)^{3/4}\left(\frac{\pi}{p}\right)^{3/2}\mathrm{e}^{-\mu R^2}$. The powers of $\pi$ cancel, and the two first factors together are $(2\sqrt{gg'})^{3/2}$.

*(b)* For $g = g'$ the bracket is $2g/(2g) = 1$.

*(c)* The bracket is $2 \cdot 2/5 = 0.8$, and $0.8^{3/2} = 0.716$. The two functions have the same centre and not the same shape. An overlap of 1 needs both.
:::

::: hint exr:scf-how-many-pushes
How many pairs can you make from $m$ things, if a thing may also be paired with itself? Use the answer twice.
:::

::: solution exr:scf-how-many-pushes
*(a)* $m = N(N + 1)/2$: the $N$ squares and the $N(N - 1)/2$ products of two different functions.

*(b)* The push is a pair of two products, and again a product may stand with itself: $m(m + 1)/2$. For $N$ = 1 this is 1. For $N$ = 2, $m$ = 3 and the number is 6.

*(c)* For large $N$, $m \approx N^2/2$ and the number is $m^2/2 = N^4/8$. For $N$ = 7, $m$ = 28 and the number is 406. The short form gives 300, so it is 26 percent too small.

*(d)* The two atoms can change places, and this makes $(11|11) = (22|22)$ and $(11|12) = (22|12)$.
:::

::: hint exr:scf-helium-two-plus
The two nuclei are equal, so the formulas of @ex:scf-h2-one-round hold. Only the push of the nuclei is $4/R$.
:::

::: solution exr:scf-helium-two-plus
*(a)* $h = (-3.4889 - 1.8658)/1.4071 = -3.8055$. $J = (1.3072 + 0.7237 + 4 \cdot 0.4073 + 2 \cdot 0.1720)/(2 \cdot 1.4071^2) = 4.0041/3.9599 = 1.0112$. The nuclei have $4/1.3 = 3.0769$. The sum is $-7.6110 + 1.0112 + 3.0769 = -3.5229$. With all figures it is −3.5231.

*(b)* Both neighbours lie higher. There is a hollow near 1.3 bohr, and the nuclei could stay in it.

*(c)* The molecule lies 0.43 $E_\mathrm{h}$, or 12 eV, *above* the two ions. It is not bound. It can only be held by a hill, for a time.

*(d)* The two points. At 4 bohr −3.701 is lower than −3.187, and a true energy cannot lie above a value that a permitted function reaches. For two separate ions that is one electron at each, and the single determinant cannot write this (Chapter 11). So the determinant makes the hill much too high. That there is a hollow is a result you may trust more than the height of its wall.
:::

::: hint exr:scf-sum-of-levels
The double sum in @eq:scf-energy stands in $\sum_a\varepsilon_a$ too.
:::

::: solution exr:scf-sum-of-levels
*(a)* $\sum_a\varepsilon_a = \sum_a h_a + \sum_{ab}(2J_{ab} - K_{ab})$. Add $\sum_a h_a$, and you have @eq:scf-energy.

*(b)* $-4.7326 - 0.3093 - 7.9421 - 1.5890 = -14.5730$, as in @ex:scf-three-atoms.

*(c)* Yes. The sum of the levels is $2\sum_a\varepsilon_a = E + \sum_{ab}(2J_{ab} - K_{ab})$. The last sum is the whole push of the electrons, and a push between equal charges is positive.

*(d)* The electron takes $h_a$ with it. It had one partner in its own orbital, $J_{aa}$, and in each other orbital two partners, one of them with its spin, $2J_{ab} - K_{ab}$. The sum $h_a + J_{aa} + \sum_{b\neq a}(2J_{ab} - K_{ab})$ is $\varepsilon_a$, since $J_{aa} = 2J_{aa} - K_{aa}$. This much is missing afterwards, so the energy changes by $-\varepsilon_a$.
:::

::: hint exr:scf-program-for-lithium
Count the pairs of lithium first: three $J$, and one $K$. The $K$ must come from a table of one spin only.
:::

::: solution exr:scf-program-for-lithium
*Way.* This is one good list, and yours may have other words.

*(a)* 1. Keep two tables. $P^\uparrow_{\lambda\sigma}$ is the sum of $c_{\lambda a}c_{\sigma a}$ over the orbitals of the electrons with spin ↑, *without* the factor 2, and $P^\downarrow$ the same for spin ↓. 2. The table of the whole cloud is their sum, $P = P^\uparrow + P^\downarrow$.

*(b)* 3. The push $J$ comes from all electrons, so from $P$. The exchange comes from the own spin only:
$$ F^\uparrow_{\mu\nu} = H_{\mu\nu} + \sum_{\lambda\sigma}\left[P_{\lambda\sigma}(\mu\nu|\sigma\lambda) - P^\uparrow_{\lambda\sigma}(\mu\lambda|\sigma\nu)\right]. $$
4. Make $\mathsf F_\downarrow$ in the same way with $P^\downarrow$. 5. Solve two equations, one for each. Take the *two* lowest orbitals for ↑ and the lowest for ↓.

*(c)* 6. Stop when *both* tables stay the same. They hang together through $P$, so you cannot finish one before the other.

*(d)* −2.487 belongs to ↑. The 1s electron with spin ↑ has a second electron of its own spin in the atom, the one in 2s, and the exchange with it lowers its level. The one with spin ↓ has none.

If the two tables are equal, $P^\uparrow = P/2$, and @eq:scf-fock is back.
:::
