---
title: Solutions
---

## Check yourself

::: answer chk:lef-close-the-gap
1. The melting would have to bring $21.99 + 3.27 = 25.26$ J/(K mol). Times 273.15 K this is 6900 J/mol and not 6007. No laboratory is off by 15 % here.
2. $8/273.15 = 0.03$ J/(K mol). This is a hundredth of the gap.
3. No. A heater brings heat and tells how much entropy came in *with* it. What was there before, it does not show. The account would come out 3.3 too low, and that is what we see.
:::

::: answer chk:lef-find-the-fault
The line between the first and the second molecule of the upper row has two hydrogen atoms. This breaks the first rule. The molecule in the middle of the lower row has three hydrogen atoms near it, and this breaks the second one. All other lines have one atom, and all other molecules have two.
:::

::: answer chk:lef-three-lines
1. $2^3 = 8$ settings: 1, 3, 3 and 1 of them have 0, 1, 2 and 3 marks near. So 6 are good.
2. Each point has three lines and shares each of them with a neighbour: 1.5.
3. $2^{1.5}\times\tfrac68 = 2.12$. (For eight points of such a net, with joined edges, our program found 450 good settings. This is 2.15 for each point.)
:::

::: answer chk:lef-larger-sheet
1. B, at 1.574. The steps down were 0.317, 0.094, 0.040 and 0.021, and each is less than the one before. A step of about 0.013 fits. A lies higher than the sheet of 36, so the row would have to turn round. C is below Lieb's line.
2. If the numbers go on as they began, they come close to Lieb's number from above and never go below it. Five numbers do not prove this. They only make it likely.
:::

## First steps

::: solution exr:lef-row-of-three
*(a)* 6.

*(b)* If the hydrogen atom of the shared line is near B, B needs one more on its three free lines: 3 ways. If it is far, B needs two on three lines: 3 ways again.

*(c)* $6\times3\times3 = 54$.

*(d)* $6\times3^{N-1} = 2\times3^N$. No. The number 3 comes out in both cases. A row has no ring, and the count is exact.
:::

::: solution exr:lef-three-ends
*(a)* $R\ln3 = 9.13$ J/(K mol).

*(b)* $\mathrm{e}^{9.0/8.3145} = 2.95$. Nearly three, so the crystal has nearly a free choice.

*(c)* The molecules found their order, or nearly so. Perhaps 0.3 is only the doubt of the measurement.
:::

::: solution exr:lef-name-the-setting
*(a)* NNFF, NFNF, NFFN, FNNF, FNFN, FFNN: six.

*(b)* NFNF has its hydrogen atoms up and down, and NNFF has them up and right. As arrows: NFNF has the arrows on the lines up and down going out, and the arrows on the left and on the right coming in. NNFF has the arrows up and right going out, and the other two coming in.

*(c)* Of the drawing. The count asks only *which* lines are taken. In real ice the four lines go to the corners of a tetrahedron, and each pair of them makes the same angle. There all six ways are truly alike.
:::

::: solution exr:lef-which-remembers
*(a)* Zero. A ball looks the same in each direction, so there is one way.

*(b)* At most $R\ln2 = 5.76$ J/(K mol). The question is if the wrong way costs much, and here it costs little.

*(c)* Zero. There were two ways, but the wrong one costs much, and the crystal found its order at 98 K, when the molecules could still turn.

*(d)* Zero. Turned by half a turn, the molecule is the same as before. Two ways that nobody can tell apart are one.

*(e)* Something, and we cannot count it. A glass has no net, so it is not enough to ask how one molecule lies on its place.
:::

## Two ideas at once

::: solution exr:lef-four-ways
*(a)* The special arm has four directions: 4 ways, and $R\ln4 = 11.53$ J/(K mol).

*(b)* $\mathrm{e}^{10.1/8.3145} = 3.37$.

*(c)* The shares are 0.5 and three times 0.1667. So $-R\left[0.5\ln0.5 + 3\times0.1667\ln0.1667\right] = 8.3145\times(0.3466 + 0.8959) = 10.33$ J/(K mol).

*(d)* One number cannot fix a whole list of shares. Two good directions with 0.38 each and two bad ones with 0.12 each give 10.3, too. X-rays or neutrons could decide.
:::

::: solution exr:lef-other-heat
*(a)* The line for the steam is $44{,}900/298.15 = 150.60$, and the sum is 188.43 J/(K mol). The gap is only 0.28.

*(b)* @eq:ice-cc with the two pressures: $\ln(4247/2339) = 0.5964$, and $1/293.15 - 1/303.15 = 1.1253\times10^{-4}$ per kelvin. So $\Delta_\mathrm{vap}H = 8.3145\times0.5964/(1.1253\times10^{-4}) = 44.07$ kJ/mol.

*(c)* The gauge stands on the side of 44.01, and 44.9 is 1.9 % too much. The number in the notebook is wrong, and the gap is back.
:::

::: solution exr:lef-other-nets
*(a)* Each line belongs to two points, so there are $z/2$ lines for each point and $2^{z/2}$ settings. At one point $z$ lines have $2^z$ settings, and the good ones are the ways to choose which half of the lines goes out. Settings times the good share is the formula.

*(b)* $z=2$: $2\times\tfrac24 = 1$. $z=4$: $4\times\tfrac6{16} = 1.5$. $z=6$: $8\times\tfrac{20}{64} = 2.5$.

*(c)* One arrow in and one out at each point means that all arrows run the same way round. This makes 2 good settings, for a ring of any length. For each point it is $2^{1/N}$, and this goes to 1 for a long ring. It agrees.

*(d)* $152^{1/4} = 3.51$, and the short count has 2.5. With joined edges four points of this net are so close together that each pair is joined by two lines. So there is a crowd of short rings, and there the short count is at its worst. A large net would come much closer.
:::

::: solution exr:lef-mixed-salt
*(a)* $-R\left[0.3\ln0.3 + 0.7\ln0.7\right] = 5.08$ J/(K mol).

*(b)* 1.12 J/(K mol). This is more than a fifth of (a). The first few strangers have nearly the whole crystal to choose from, so each of them brings much entropy.

*(c)* Zero, or nearly so: one pattern is one way. The composition is the same. The leftover entropy belongs to the *history* of a crystal and not to its formula.
:::

::: solution exr:lef-heavy-ice
*(a)* The same, 3.37 J/(K mol) by the short count. Nothing changes: the count knows only lines and points, and no masses.

*(b)* Each molecule has two hydrogen places, and each place has H or D: $2R\ln2 = 11.53$ J/(K mol).

*(c)* Yes, in the first case. The heats do not show the mixing that was already in the ice, and the three separate gases do not have it either. But a part is hidden in the molecules: HDO has two ways that $\ce{H2O}$ has not, because its two hydrogen atoms are different. This is $R\ln2$ more for each mole of HDO. Half of the molecules are HDO, so it makes $\tfrac12R\ln2 = 2.88$, and the gap is $3.37 + 2.88 = 6.25$ J/(K mol). In the second case the mixing of the three gases comes on top. Their shares are a quarter, a half and a quarter, and this gives $1.5R\ln2 = 8.64$. Now the whole 11.53 is in the second account, and the gap is $3.37 + 11.53 = 14.9$ J/(K mol).
:::

::: solution exr:lef-turn-a-ring
*(a)* At each point the arrows come in from the left and from above, and go out to the right and down. So each molecule has its two hydrogen atoms to the right and below.

*(b)* A and B now point to the left, and C and D still to the right. This is LLRR DDDD, way 3. The other rings of two are C with D, E with F, and G with H.

*(c)* Yes. A goes from 1 to 2, G from 2 to 4, D from 4 over the edge to 3, and F from 3 over the edge to 1. After the turn A and D are L, and F and G are U: LRRL DUUD, way 9. This is one of the two ways that are easy to miss.

*(d)* Four rings of two arrows: two rows and two columns. All eight arrows must turn, so with rings of two it cannot be fewer. With rings of four, two are enough: A, G, D, F and then B, E, C, H. One is not enough. A ring that passes no point twice has at most four arrows.
:::

::: solution exr:lef-is-this-a-test
*(a)* No. Both come from the spectrum and from nearly the same constants. That they agree shows only that we computed correctly. Neither of them has ever seen ice.

*(b)* It shows that the heats, *together with the count of the arrows*, agree with the spectrum. The heats come from calorimeters, the count from the two ice rules, and the spectrum from light. This is a test. The assumption is that the ice of the calorimeter kept all its ways.

*(c)* No. The two counts differ by 0.04, and this is a fifth of the doubt.

*(d)* For example: ice that rested with a trace of a catalyst and lost its order again without taking up any extra heat. Or an ice in which each hydrogen atom sits in the middle of its line. Then there would be only one way.
:::

## An evening each

::: hint exr:lef-count-as-mean
In (b) set the shared line first. Its hydrogen atom is near one point and so far from the other one. Then each point has three lines of its own. In (c) sort by how many of the two shared hydrogen atoms are near the first point.
:::

::: solution exr:lef-count-as-mean
*(a)* The four lines of the point have 16 settings, and each comes equally often. Six are good.

*(b)* Let the hydrogen atom of the shared line be near the first point. Then the first point needs one of three on its own lines: 3 of 8. The second one needs two of three: 3 of 8. So the chance is $\tfrac38\times\tfrac38$. If the atom is near the second point, it is the same. Both cases give $9/64$, and so does their mean.

*(c)* Each point has two lines of its own. If 0, 1 or 2 of the shared atoms are near the first point, then 2, 1 or 0 are near the second one, and these cases have 1, 2 and 1 settings. The first point needs 2, 1 or 0 from its own two lines, which are 1, 2 or 1 ways. The second one needs 0, 1 or 2, again 1, 2 or 1 ways. The sum is $1\times1\times1 + 2\times2\times2 + 1\times1\times1 = 10$, of $2^6 = 64$. That is 0.156, and $(3/8)^2$ is 0.141.

*(d)* In a small ring two good points like to come together, so the short count finds too few ways. The smaller the rings, the larger the fault. The numbers agree: 2.060 for the smallest sheet, where the rings have two points, and then down towards 1.54. All of them are above 1.5.
:::

::: hint exr:lef-thin-strip
Draw one point with its upright line. The arrow leaves the point at one end of the line and comes in at the other end, whatever its direction is.
:::

::: solution exr:lef-thin-strip
*(a)* One in and one out, in both directions.

*(b)* One level arrow must come in at each point, and one must go out. So all level arrows run the same way.

*(c)* 2 ways for the level arrows of the whole strip, and 2 for each upright line on its own: $2\times2^N$. For a long strip this is 2 ways for each point.

*(d)* No mistake. Each point of the strip has a ring of *one* line, which goes from the point to itself. The rings of a large sheet have at least four points. A small world with joined edges is a different world, and only when it grows does it tell about the large one.
:::

::: hint exr:lef-how-long-to-rest
A Boltzmann factor in time: $t = \qty{4000}{s}\times\exp\left[2970\,\mathrm{K}\times(1/T - 1/\qty{102}{K})\right]$. For (a) solve for $1/T$.
:::

::: solution exr:lef-how-long-to-rest
*(a)* A year has $3.16\times10^7$ s. $\ln(3.16\times10^7/4000) = 8.97$, so $1/T = 1/102 + 8.97/2970$ and $T = 78$ K. The ordered ice is stable only below 72 K, and there a turn already takes more than a year.

*(b)* At 72 K one turn takes $4000\,\mathrm{e}^{12.13}$ s, or some twenty years. Ten turns are two hundred years. At 60 K one turn takes 90,000 years, and ten take a million.

*(c)* Two hundred years are 73,000 days, and ten days are 1/7300 of this. So the factor is about $10^4$. Only the power of ten counts here, and it hangs on our guess.

*(d)* At 50 K one turn takes $1.8\times10^9$ years. So about two turns were possible since the planets were made. This is too few by our own rule, but it is close. Impurities could help, as potassium hydroxide does. Radiation makes faults, and they could help, too. And the rule was measured above 100 K. If it bends a little, the time changes by powers of ten.
:::

::: hint exr:lef-bump
The heat of a jump is the entropy of the jump times its temperature, as for the melting. In (c), what did not come in at the peak was never put in order. In (d) it came in earlier.
:::

::: solution exr:lef-bump
*(a)* $\qty{72}{K}\times\qty{3.37}{J/(K mol)} = 243$ J/mol.

*(b)* 82 % of it, 199 J/mol.

*(c)* The peak has $199/72 = 2.76$ J/(K mol). So $3.37 - 2.76 = 0.61$ J/(K mol) stayed, and $\mathrm{e}^{0.61/8.3145} = 1.08$ ways for each molecule.

*(d)* Nothing. The missing 18 %, or 44 J/mol, went in below 72 K, little by little. The curve of the heat capacity is then higher there than for pure ice.

*(e)* Keep the sample below 72 K for a longer time and measure again. In the first reading the peak grows with the time. In the second one it stops at 82 %. Or do the whole account up to the steam: in the first reading a gap of 0.61 is left, and in the second one no gap.
:::
