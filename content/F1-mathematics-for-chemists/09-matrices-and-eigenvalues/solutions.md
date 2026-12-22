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
4. Only in the antisymmetric stretch, because the carbon rests in the symmetric one. So 2,349 gets lower with ¹³C, and 1,333 stays.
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
