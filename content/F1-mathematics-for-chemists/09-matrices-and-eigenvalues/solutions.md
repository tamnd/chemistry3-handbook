---
title: Solutions
---

## Check yourself

::: answer chk:eig-machine
1. The first unit arrow goes to (2, 0), and the second one stays at (0, 1). A square becomes a rectangle, twice as wide and as high as before.
2. The arrow (200, 100) is twice the arrow (100, 50) of @fig:eig-machine. So the result is doubled too: 171 α and 129 β. The sum is 300, as at the start.
3. The columns go through the turn once more: (0, 1) goes to (−1, 0), and (−1, 0) goes to (0, −1). The result has the columns (−1, 0) and (0, −1). It is a turn by 180°.
4. Turn first: (1, 0) goes to (0, 1), and the mirror sends it to (0, −1). Mirror first: (1, 0) stays, and the turn sends it to (0, 1). The two ends are opposite, so the order counts.
5. Of 100 molecules of this form 10 are missing after a quarter of an hour. They have become a third substance, or they have left the glass.
:::

::: answer chk:eig-stay
1. Pure α, (1, 0), stays with the factor 1, because the enzyme does not touch it. Pure β, (0, 1), stays with the factor 0.5. When all numbers beside the diagonal are zero, the unit arrows are the eigenvectors, and the diagonal has the eigenvalues.
2. The sum of the diagonal is 7, and the determinant is 12 − 2 = 10. The two numbers with this sum and this product are 5 and 2. For 5 the first row says 4*x* + *y* = 5*x*, so the arrow is (1, 1). For 2 it says *y* = −2*x*, so the arrow is (1, −2). Check: (4 − 2, 2 − 6) = (2, −4), and this is 2 (1, −2).
3. The product shows it. The sum is right, 3 + 4 = 7. But the product is 12, and the determinant is 12 − 2 = 10. The friend read the eigenvalues from the diagonal and forgot the 2 and the 1 beside it. The right ones are 5 and 2.
4. The mixture at rest has 35.5 α, so the surplus is 14.5 at the start. After two quarters it is 14.5 · 0.69² = 6.9, and the glass has 42.4 α and 57.6 β.
5. The direction to the right stays with the factor 1. The direction up stays with the factor −1: the arrow keeps its line and points the other way.
:::

::: answer chk:eig-modes
1. The start (4, 4) is one mode by itself, so the pendulums swing side by side for all time, and nothing is exchanged. With (4, −4) they swing against each other for all time.
2. (0, 6) = 3 (1, 1) − 3 (1, −1). The two parts add up at the second pendulum and cancel at the first.
3. Only the mode (1, −1) notices it, since the string does nothing in the other one. The two frequencies are farther apart now, so the modes are half a swing apart after a shorter time. The exchange is faster.
4. Only in the antisymmetric stretch, because the carbon rests in the symmetric one. So 2349 gets lower with ¹³C, and 1333 stays.
5. $\sqrt{1 + 2 \times 31.97/12.00} = 2.516$. The heavier the outer atoms are, the more the carbon does the moving, and the farther apart are the two numbers.
:::

::: answer chk:eig-chain
1. A gives $k_\mathrm{f}$ to B, and B gives $k_\mathrm{r}$ back. The columns are $(-k_\mathrm{f}, k_\mathrm{f})$ and $(k_\mathrm{r}, -k_\mathrm{r})$. One eigenvalue is 0, because a closed flask has a state of rest. The determinant says the same: $k_\mathrm{f}k_\mathrm{r} - k_\mathrm{f}k_\mathrm{r} = 0$.
2. 0, −0.10 and −0.15 per minute. The part with −0.10 is the last to go. Here the *first* step is the slow one, and after a long time A and B fall together.
3. Two of them: 100 (0, 1, −1) + 100 (0, 0, 1). There is no A, so the fast arrow (3, −4, 1) is not in it.
4. The matrix cannot change the number of molecules. The arrow (3, −4, 1) shrinks, and only the sum 0 can stay the same while everything shrinks. The arrow (0, 0, 1) does not shrink, so its sum may be what it is.
5. $\mathrm{e}^{-0.0020\,t} = 0.01$ gives $t = \ln 100/0.0020 = 2303$ seconds, about 38 minutes.
:::

::: answer chk:eig-levels
1. H₂⁺ has one electron in the lower level and gains one $|\beta|$. He₂⁺ has two electrons below and one above, so 2 − 1 = 1, and it gains one $|\beta|$ too. Both should have a bond that is weaker than the bond of H₂.
2. The middle is 2, and the root is $\sqrt{2^2 + 1.5^2} = 2.5$. The new levels are −0.5 and 4.5. The sum is 4, as before. The product is −2.25, and the determinant is $0 \cdot 4 - 1.5^2 = -2.25$.
3. The first row says $-1.5\,c_2 = -0.5\,c_1$, so the arrow is (3, 1). The squares are 9 and 1, and the shares are 0.9 and 0.1.
4. The half of the new gap is the long side of the triangle, so the coupling is at most 1.5. It has this size if the other short side is zero, and then the partners are equally high.
5. The sum of the diagonal does not change, so the mean stays where it was. The gain comes from the electrons: they fill the lower level first, and the higher one stays empty.
:::

::: answer chk:eig-chains
1. The first and the third. In the second 5 and −5 stand beside the diagonal, and they are opposite and not equal.
2. It must stand at a right angle to (2, 1), so it is (1, −2) or any multiple. The scalar product is 2 − 2 = 0.
3. (1, 1) · (4, 0) = 4, divided by 2 is 2. With (1, −1) it is 2 too. So (4, 0) = 2 (1, 1) + 2 (1, −1), as in @sec:eig-beats.
4. (1, √2, 1) has the square 4 and the scalar product 1 with the start, so its share is 1/4. The same holds for (1, −√2, 1). For (1, 0, −1) the share is 1/2. The parts have the squares 1/16 · 4 = 1/4, 1/4 · 2 = 1/2 and 1/4. Their sum is 1.
5. The levels are 1.732, 1, 0, −1 and −1.732. The third one is zero, with three half waves. Its numbers are (1, 0, −1, 0, 1), so the electron is never at the second and the fourth place.
:::

## First steps

::: answer exr:eig-image-square
1. (a) rows (2, 0) and (1, 1), determinant 2; (b) rows (1, 1) and (0, 1), determinant 1; (c) rows (0, 1) and (1, 0), determinant −1. The areas are 2, 1 and 1.
2. (a) stretches the sheet to the side and tilts it upwards; (b) pushes the upper edge to the side; (c) is a mirror on the slanted line.
3. (a) (1, 1) or (0, 1); (b) (1, 0); (c) (1, 1) or (1, −1).
:::

::: solution exr:eig-image-square
The blue side is the first column, and the red-brown side is the second one. So (a) has the columns (2, 1) and (0, 1). Its determinant is 2 · 1 − 0 · 1 = 2, and the image covers two squares of the grid. In (b) the determinant is 1. The image leans, and its area stays. In (c) it is 0 · 0 − 1 · 1 = −1. The area is 1, and the minus says that the sheet is turned over: blue and red-brown have changed places.

In (a) the arrow (1, 1) goes to (2, 2), with the factor 2, and (0, 1) stays. In (b) only (1, 0) and its multiples keep their line, with the factor 1. In (c) the arrow (1, 1) lies in the mirror and stays, and (1, −1) goes to (−1, 1), with the factor −1.
:::

::: answer exr:eig-three-tables
1. 4 with (1, 1) and 2 with (1, −1). 2. 6 with (2, 1) and 1 with (1, −2). 3. 1 with (1, 0) and 3 with (1, 1).

A right angle in the first two. They are symmetric.
:::

::: solution exr:eig-three-tables
1. Sum 6, product 8, so 4 and 2. The table has the shape of @ex:eig-two.
2. Sum 7, product 10 − 4 = 6, so 6 and 1. For 6 the first row says 5*x* + 2*y* = 6*x*, so *x* = 2*y*. For 1 it says 4*x* + 2*y* = 0, so *y* = −2*x*. Check: rows (5, 2) and (2, 2) send (2, 1) to (12, 6), and (1, −2) to (1, −2).
3. Sum 4, product 3, so 1 and 3. For 1 the first row says 2*y* = 0. For 3 it says −2*x* + 2*y* = 0. Check: (1, 1) goes to (3, 3).

The scalar products of the pairs are 0, 0 and 1. You could have said so before, from the two numbers beside the diagonal. They are equal in the first two tables, and @eq:eig-orthogonal gives the right angle.
:::

::: answer exr:eig-which-arrow
(b), with about 2, and (e), with about 0.8.
:::

::: solution exr:eig-which-arrow
Only in (b) and in (e) do both arrows lie on one line. In (b) the thick arrow is twice as long as the thin one. In (e) it is a little shorter, about four fifths. The matrix has the rows (1.2, 0.8) and (0.4, 1.6). Its sum is 2.8 and its determinant 1.92 − 0.32 = 1.60, and 2 and 0.8 fit both.
:::

::: answer exr:eig-two-orders
React first: 50 mmol of B and 5 mmol of A. Shake first: 5 mmol of B and 5 mmol of A. She lets it react first. If the A is to be saved for another day, the other order is better.
:::

::: solution exr:eig-two-orders
The reaction has the rows (0.5, 0) and (0.5, 1). The shake has the rows (0.1, 0) and (0, 1). The step that comes first stands on the right.

*React, then shake:* the product has the rows (0.05, 0) and (0.5, 1), and (100, 0) becomes (5, 50).

*Shake, then react:* the rows are (0.05, 0) and (0.05, 1), and (100, 0) becomes (5, 5).

The A in the flask is the same in both orders, because both steps only multiply it. The B is not the same. In the first order the A had an hour to make B before most of it was taken out. In the second order 90 mmol of A are in the other solvent, unchanged. In the first order these are only 45.
:::

::: answer exr:eig-slowest
About $\ln 100/0.030 = 154$ minutes.
:::

::: solution exr:eig-slowest
The eigenvalue nearest to zero is −0.030 per minute, so in the end everything waits for the step from B to C. When 1 % is left, $\mathrm{e}^{-0.030\,t} = 0.01$ and $t = 4.605/0.030 = 154$ minutes. We left out the first and the last step. They need about half a minute and two minutes. The full formula gives 156 minutes, because the slow part starts with 1.08 and not with 1.
:::

::: answer exr:eig-four-pictures
(b) is the symmetric stretch, 1333 cm⁻¹. (c) is the antisymmetric stretch, 2349 cm⁻¹. (d) is the whole molecule on its way. (a) does not keep its form.
:::

::: solution exr:eig-four-pictures
In (b) both bonds get longer together, and the carbon rests. In (c) the carbon goes one way and the oxygens go the other way, so one bond gets longer while the other gets shorter. In (d) no bond changes, so nothing pulls back, and there is no vibration. In (a) only one oxygen is pushed. A moment later the carbon moves too, and then the other oxygen. It is a mixture of the other three, and @exr:eig-three-places finds how much of each is in it.
:::

## Two ideas

::: answer exr:eig-there-and-back
1. Rows $(-k_\mathrm{f}, k_\mathrm{r})$ and $(k_\mathrm{f}, -k_\mathrm{r})$; the eigenvalues are 0 and $-(k_\mathrm{f} + k_\mathrm{r})$.
2. $(k_\mathrm{r}, k_\mathrm{f})$ is the mixture at rest, and (1, −1) is the surplus.
4. 40 % B. Half of it is there after 13.9 minutes.
:::

::: solution exr:eig-there-and-back
1. The sum of the diagonal is $-(k_\mathrm{f} + k_\mathrm{r})$, and the determinant is $k_\mathrm{f}k_\mathrm{r} - k_\mathrm{r}k_\mathrm{f} = 0$. If the product is zero, one eigenvalue is zero, and the other one is the sum.
2. For 0 the first row says $k_\mathrm{f}[\mathrm{A}] = k_\mathrm{r}[\mathrm{B}]$: as much goes there as comes back. This is equilibrium, and the arrow is $(k_\mathrm{r}, k_\mathrm{f})$. For the other eigenvalue the first row gives [A] + [B] = 0. So the arrow is (1, −1). It is no flask. It says how much too much A there is, and how much too little B.
3. Every start is the mixture at rest plus some multiple of (1, −1). Only this second part changes, and it has the factor $\mathrm{e}^{-(k_\mathrm{f} + k_\mathrm{r})t}$. The way back does not speed up the way there. It makes the *goal* nearer: with a fast way back less B is needed until both ways are equal. And the surplus is used up by both arrows at once.
4. The arrow at rest is (3, 2), so 40 % is B. The surplus has the constant 0.050 per minute, and $\ln 2/0.050 = 13.9$ minutes. With only $k_\mathrm{f}$ you would get 35 minutes. The glucose of @sec:eig-parts has 0.025 per minute for both ways together, and a half-life of 28 minutes.
:::

::: answer exr:eig-three-places
1. The rows are $(k/m_\mathrm{O})\,(1, -1, 0)$, then $(k/m_\mathrm{C})\,(-1, 2, -1)$, then $(k/m_\mathrm{O})\,(0, -1, 1)$.
2. The eigenvalue is 0. The whole molecule moves.
3. $k/m_\mathrm{O}$; $q = 2m_\mathrm{O}/m_\mathrm{C} = 8/3$.
4. (1, 0, 0) = 4/11 (1, 1, 1) + 1/2 (1, 0, −1) + 3/22 (1, −8/3, 1). It is picture (a).
:::

::: solution exr:eig-three-places
1. The left oxygen has the acceleration $k(x_2 - x_1)/m_\mathrm{O}$, the carbon $k(x_1 - 2x_2 + x_3)/m_\mathrm{C}$, and the right oxygen $k(x_2 - x_3)/m_\mathrm{O}$. Take the minus out in front, and you have the rows of the answer.
2. Each row has the sum zero, so (1, 1, 1) goes to (0, 0, 0). All springs keep their length, and nothing pulls.
3. (1, 0, −1) gives $k/m_\mathrm{O}$ in the first row, 0 in the second and $-k/m_\mathrm{O}$ in the third. For $(1, -q, 1)$ the first row gives $k(1 + q)/m_\mathrm{O}$, and this is the eigenvalue. The second row gives $-k(2 + 2q)/m_\mathrm{C}$, and it must be $-q$ times the eigenvalue. The factor $1 + q$ cancels, and $2/m_\mathrm{C} = q/m_\mathrm{O}$ is left. With 16 and 12 this is $q = 8/3$. The eigenvalue is $k(1/m_\mathrm{O} + 2/m_\mathrm{C})$, as in @eq:eig-co2-modes.
4. Call the three shares $u$, $v$ and $w$. The first place says $u + v + w = 1$ and the third says $u - v + w = 0$, so $v = 1/2$ and $u + w = 1/2$. The carbon says $u = \frac{8}{3}w$. So $w = 3/22$ and $u = 8/22 = 4/11$. Now look at $u$ once more: 16 of the 44 units of mass have got a push, and 16/44 is 4/11. The molecule as a whole goes on with this part of the speed.
:::

::: answer exr:eig-cs2
1. About 816 N/m, half of the 1675 N/m of $\ce{CO2}$.
2. $2.5156 \times 658 = 1655$ cm⁻¹, 7.8 % too high. For $\ce{CO2}$ it was 9 %.
3. The two bonds notice each other in both molecules, and in the same way.
:::

::: solution exr:eig-cs2
1. The atom has the mass 31.97 u, or $5.309 \times 10^{-26}$ kg, and $\omega_\mathrm{s} = 2\pi c\tilde\nu = 1.239 \times 10^{14}$ per second. The product $m_\mathrm{S}\,\omega_\mathrm{s}^2$ is 816 N/m.
2. The ratio of the model is $\sqrt{1 + 2 \times 31.97/12} = 2.516$. The measured one is 1535/658 = 2.333. So the model is a little better here, and not by much.
3. Both times the antisymmetric stretch is slower than two separate springs would make it. In this motion one bond is long while the other is short. So a bond gets softer when its neighbour does the opposite. With the second constant of @sec:eig-test you find 758 N/m for each bond of $\ce{CS2}$ and 57 N/m between them. That is 7.5 % of the main number, and for $\ce{CO2}$ it was 8.3 %. The electrons of the two bonds belong together in both molecules.
:::

::: answer exr:eig-far-levels
Exact 0.193, 0.099 and 0.050. The short formula gives 0.200, 0.100 and 0.050. The share is about 1 %.
:::

::: solution exr:eig-far-levels
Take half of the gap out of the root of @eq:eig-levels:
$$ \sqrt{\left(\frac{\Delta}{2}\right)^2 + \beta^2} = \frac{\Delta}{2}\sqrt{1 + \frac{4\beta^2}{\Delta^2}} \approx \frac{\Delta}{2}\left(1 + \frac{2\beta^2}{\Delta^2}\right) = \frac{\Delta}{2} + \frac{\beta^2}{\Delta}. $$
The first part leads from the middle back to the old lower level. The second part is the step down.

For the share use the first row of the table: the arrow (1, $c$) has $\beta c = -\beta^2/\Delta$. So the size of $c$ is $\beta/\Delta$, here 1/10, and its square is 1/100. The exact share is 0.97 %. The step falls like $1/\Delta$ and the share like $1/\Delta^2$. A far level can still move a little when there is nearly nothing of it left in the mixture.
:::

::: answer exr:eig-not-put-back
The last line. The matrix sends (1, −2) to (−7, −4), and this is not −1 times (1, −2). The right arrow is (2, −1).
:::

::: solution exr:eig-not-put-back
Put (1, −2) into the matrix: 1 − 8 = −7 and 2 − 6 = −4. The arrow does not keep its line. The equation 4*y* = −2*x* is right. It is true for *x* = 2 and *y* = −1, or for *x* = 4 and *y* = −2. The friend took the 4 and the 2 from the equation and gave each to the letter beside it. But the number beside *y* belongs to *x*. Check of the right arrow: (2 − 4, 4 − 3) = (−2, 1), and this is −1 times (2, −1).

There are two ways to protect yourself. Choose a number for one letter first, and compute the other one. And put each arrow back. This takes four products, and it finds this slip every time.
:::

::: answer exr:eig-unequal-shares
1. −13 eV with (3, 1), shares 0.9 and 0.1; −3 eV with (1, −3), shares 0.1 and 0.9.
2. @fig:eig-sol-unequal.
3. The pair is mostly at the first atom and gains 10 eV. With two electrons from each atom nothing is gained.
:::

:::: solution exr:eig-unequal-shares
*With numbers.* The middle is −8 and half of the gap is 4. The root of $4^2 + 3^2$ is 5, so the levels are −13 and −3. For −13 the first row says $-12c_1 - 3c_2 = -13c_1$, so $c_1 = 3c_2$. The squares are 9 and 1. The other arrow stands at a right angle to the first, so it is (1, −3).

*With a picture.* In @fig:eig-sol-unequal the thick lines join each new level to the atom that owns most of it.

::: figure fig:eig-sol-unequal {fig=f1-09-sol-unequal width=0.9}
The answer to @exr:eig-unequal-shares. The numbers at the lines are the shares, and the thick lines are the large ones. Energies are in eV.
:::

*With words.* Both electrons go into the lower of the two new places. Nine times out of ten you would find one of them at the first atom and once at the second. Before, the two electrons had −12 and −4 eV, together −16. Now they have twice −13, and this is −26. The gain is 10 eV. Most of it is not the push of the coupling. The electron of the second atom has fallen from the high place to the low one, and this gives 8 of the 10. If each atom brings two electrons, both new places are full: −26 − 6 = −32, the same as before.
::::

::: answer exr:eig-beat-reading
1. At 20 s, and again at 60 s.
2. 0.7875 and 0.8125 swings per second, with the periods 1.270 s and 1.231 s.
3. $\omega_0^2 = 24.5$ and $\kappa = 0.79$, both per square second.
:::

::: solution exr:eig-beat-reading
At the first standstill the two modes are half a swing apart. This takes 20 s, so in one second they get 1/40 = 0.025 swings apart. Between their two numbers lies the 0.80 that you see. So they are 0.7875 and 0.8125. The slower mode is the one in which the string does nothing, and $\omega_0^2 = (2\pi \times 0.7875)^2 = 24.5$. The other one is $(2\pi \times 0.8125)^2 = 26.1$. The difference is $2\kappa$, so $\kappa = 0.79$. After 40 s they are a full swing apart, and the first pendulum is back at its full size.
:::

::: answer exr:eig-heavy-carbon
1. 2282 cm⁻¹.
2. It is a real test, but only of the masses.
3. 2313 cm⁻¹. In the motion of the 1333 the carbon rests.
:::

::: solution exr:eig-heavy-carbon
1. The stiffness cancels in the ratio of the two frequencies:
$$ \sqrt{\frac{1/\qty{15.995}{} + 2/\qty{13.003}{}}{1/\qty{15.995}{} + 2/\qty{12.000}{}}} = \qty{0.9715}{}, $$
and $0.9715 \times 2349 = 2282$. The measured value is about 2280.
2. Give the bonds a second constant $k'$, so that the force of a bond is $k s_1 + k' s_2$. In the antisymmetric stretch $s_2 = -s_1$, and the force is $(k - k')\,s_1$. So $\omega_\mathrm{a}^2 = (k - k')(1/m_\mathrm{O} + 2/m_\mathrm{C})$. The bracket with $k$ and $k'$ cancels in the ratio. The third number agrees, and this says that the springs do not know the isotope and that the masses stand in the right places. About $k'$ it says nothing. The simple model with one spring makes the same prediction.
3. $\sqrt{(1/17.999 + 2/12)/(1/15.995 + 2/12)} \times 2349 = 2313$ cm⁻¹. We have not compared this number with a measurement. The 1333 belongs to $k/m_\mathrm{O}$, and there is no carbon in it. With ¹⁸O it would go down to about 1257.
:::

## An evening each

::: answer exr:eig-ring
1. Rows (0, 1, 1), (1, 0, 1) and (1, 1, 0); (1, 1, 1) with the eigenvalue 2.
2. It becomes −1 times itself. There are two independent ones, for example (1, 0, −1) and (1, −2, 1).
3. Two electrons: 4 in the ring and 2.83 in the chain. Four electrons: 2 in the ring and 2.83 in the chain.
4. C₃H₃⁺, which has two of these electrons.
:::

::: hint exr:eig-ring
What is $c_2 + c_3$ if $c_1 + c_2 + c_3 = 0$? For the energies fill two electrons into each level from below, and add up the eigenvalues.
:::

:::: solution exr:eig-ring
1. Each row has the sum 2, so (1, 1, 1) goes to (2, 2, 2).
2. If the three numbers have the sum zero, then $c_2 + c_3 = -c_1$. This is the first row, and the other two work in the same way. So *each* such arrow is an eigenvector with −1. You can choose two of the three numbers freely, so there are two independent arrows. (1, 0, −1) and (1, −2, 1) have the scalar product 1 − 1 = 0. The sum of the eigenvalues is 2 − 1 − 1 = 0, as on the diagonal.
3. @fig:eig-sol-ring has the levels. Two electrons in the lowest level give 2 · 2 = 4 against 2 · 1.414 = 2.83. The ring is better. Two more electrons go into −1 in the ring, so the sum is 4 − 2 = 2. In the chain they go into 0, and the sum stays 2.83. Now the chain is better.

::: figure fig:eig-sol-ring {fig=f1-09-sol-ring width=0.85}
For @exr:eig-ring. The levels in units of the coupling, with two electrons. The largest number is the lowest level.
:::

4. The neutral ring has three such electrons. The cation has two and the anion four. So the matrix advises you to try C₃H₃⁺. It leaves out much, for example that the angles in a ring of three are narrow. Volume O1 has more about rings of this kind.
::::

::: answer exr:eig-equal-constants
1. Only one, (0, 1, −1). In step 3 of the derivation you would divide by $k_1 - k_2 = 0$.
2. $[\mathrm{B}] = [\mathrm{A}]_0\,k t\,\mathrm{e}^{-kt}$.
3. At $t = 1/k$, with $[\mathrm{A}]_0/\mathrm{e}$, which is 37 % of the start.
:::

::: hint exr:eig-equal-constants
Write $\mathrm{e}^{-kt} - \mathrm{e}^{-(k + h)t}$ as $\mathrm{e}^{-kt}(1 - \mathrm{e}^{-ht})$. For a small $h$ the bracket is about $ht$.
:::

::: solution exr:eig-equal-constants
1. The rows are $(-k, 0, 0)$, $(k, -k, 0)$ and $(0, k, 0)$. The diagonal has the eigenvalues $-k$, $-k$ and 0. For $-k$ the second row says $k c_1 - k c_2 = -k c_2$, so $c_1 = 0$. There is only (0, 1, −1). With (0, 0, 1) for the eigenvalue 0 we have two arrows, and neither of them has any A. So a flask with A cannot be split.
2. Put the constants into @eq:eig-chain-b:
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k + h}{h}\,\mathrm{e}^{-kt}\left(1 - \mathrm{e}^{-ht}\right). $$
For a small $h$ the bracket is $ht$, and the $h$ cancels. What is left goes to $[\mathrm{A}]_0\,k t\,\mathrm{e}^{-kt}$.
3. The slope of this is $[\mathrm{A}]_0\,k\,\mathrm{e}^{-kt} - [\mathrm{A}]_0\,k^2 t\,\mathrm{e}^{-kt}$. The first part is $k[\mathrm{A}]$ and the second is $k[\mathrm{B}]$. That is the rule for B. The slope is zero when $kt = 1$, and then $[\mathrm{B}] = [\mathrm{A}]_0/\mathrm{e} = 0.368\,[\mathrm{A}]_0$.

The curve has no jump at this place, and a chemist could not see from it that the constants are equal. Only the way of the arrows breaks down, because the two arrows of the chain have become one. A symmetric matrix cannot do this to you (@thm:eig-spectral).
:::

::: answer exr:eig-radon-chain
1. −0.224, −0.0256, −0.0352 per minute, and 0.
2. P is polonium-218, Q lead-214, R bismuth-214, and S lead-210.
3. (0, 1, 2.68, −3.68), so 2.68 atoms of bismuth for one of lead.
4. The bismuth of a late hour comes from an earlier hour, in which there was more lead.
:::

::: hint exr:eig-radon-chain
In question 3 the arrow belongs to the slowest part that still dies. Polonium has no place in it. Write the rule for bismuth, and demand that bismuth too falls with the constant of the lead.
:::

::: solution exr:eig-radon-chain
1. Call the constants $k_1$, $k_2$ and $k_3$. The rows are $(-k_1, 0, 0, 0)$, $(k_1, -k_2, 0, 0)$, $(0, k_2, -k_3, 0)$ and $(0, 0, k_3, 0)$. Nothing comes back, so all numbers above the diagonal are zero, and the eigenvalues stand on it. With $k = \ln 2/t_{1/2}$ they are the numbers of the answer.
2. P is there from the start, and it halves every 3 minutes. S only grows, so it is the end. Q comes before R. Q begins with a slope, because polonium makes it. R begins flat, because it has to wait for Q.
3. The slowest of the three is $k_2$, the lead. The bismuth must fall with the same constant: $k_2\,c_2 - k_3\,c_3 = -k_2\,c_3$. So $c_3/c_2 = k_2/(k_3 - k_2) = 0.0256/0.0096 = 2.7$, and 2.68 with more digits. The sum must be zero, and this gives the last number. In the figure the ratio at 180 minutes is 24 to 11. It is still on its way to 2.68.
4. If the lead stayed the same, then the bismuth would come to rest at $k_2/k_3 = 0.73$ atoms for each atom of lead. That is what one expects from the half-lives. But the lead falls, and the two half-lives are not far apart. The bismuth always lags behind, and it remembers the time when there was more lead. If the lead had a half-life of a month, it would hardly fall while the bismuth follows, and the ratio would be $k_2/k_3$ as expected.
:::

::: answer exr:eig-unequal-pendulums
1. The short sides are $d$ and $\kappa$, and the long side is half of the distance between the two eigenvalues.
3. 0.09, 0.42 and 0.69.
4. (a) two equal threads, and (b) 50 and 48 cm. Make the threads equal to a millimetre, or couple them more tightly.
:::

::: hint exr:eig-unequal-pendulums
Count from the mean of the two numbers on the diagonal. Then the table has the rows $(d, -\kappa)$ and $(-\kappa, -d)$, and the eigenvalues are $R$ and $-R$. Let $p$ be the size of the first mode at the first pendulum, so $1 - p$ is the size of the second one there. What does the table make of the start (1, 0)?
:::

::: solution exr:eig-unequal-pendulums
1. The table has the same form as the one of the two levels, with $-\kappa$ in the place of the coupling. So the eigenvalues are $R$ and $-R$ with $R = \sqrt{d^2 + \kappa^2}$, counted from the mean.
2. The start is (1, 0), and at the first pendulum it is $p + (1 - p) = 1$. The table sends (1, 0) to $(d, -\kappa)$, so at the first pendulum it gives $d$. It also multiplies the first mode by $R$ and the second one by $-R$. So $d = pR - (1 - p)R$, and $p - (1 - p) = d/R$. When one mode is half a swing ahead, the second part has the other sign, and the first pendulum has the size $p - (1 - p)$. That is $d/\sqrt{d^2 + \kappa^2}$. For equal pendulums $d$ is zero, and the swing goes over completely.
3. With $\omega^2 = g/L$ the first pendulum has $\omega_1^2 = 19.62$. The others have 19.70, 20.02 and 20.44. So $d$ is 0.039, 0.200 and 0.409, without the sign, and the parts are 0.09, 0.42 and 0.69.
4. In (a) the swing dies down to nothing, so the threads are equal. In (b) about 4 of the 6 cm are left, two thirds. This is the case of 48 cm. One millimetre in 50 cm gives $d = 0.02$ and a part of 5 %, and nobody sees that. Two centimetres spoil the show, though the threads look alike from a distance. What counts is $d$ against $\kappa$. So a tighter coupling helps too, and the exchange is faster then.

This is the same as with the levels in @sec:eig-unequal: partners that are far apart have little to do with each other.
:::
