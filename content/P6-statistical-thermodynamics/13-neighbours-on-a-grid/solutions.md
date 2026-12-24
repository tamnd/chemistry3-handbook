---
title: Solutions
---

## Check yourself

::: answer chk:nei-count-the-breaks
1. All dark: six equal pairs, $-6$. Three dark and three light in a row: two breaks, $4 - 2 = 2$ equal pairs more, so $-2$. Taking turns: six breaks, $+6$.
2. No. Each break changes the colour, and at the end of the walk you must be back at the first colour. So the number is even.
3. Choose 2 of 6 places: 15. The first square can be dark or light, so there are 30 ways.
:::

::: answer chk:nei-which-step
1. P is light among four dark neighbours. None agrees, so its turn gives energy away: $-8$. Q has three that agree, so 4. R has two, so 0. S has four, one of them over the joined edge, so 8.
2. For Q and S. Q needs one six, and S needs two. P and R turn without a die.
:::

::: answer chk:nei-row-or-sheet
1. The highest curve is the sheet: each square has four neighbours that hold it. The middle one is the ring, with two neighbours. The flat line at the bottom is the free squares. They have no price, so the temperature does nothing.
2. The sheet. At 1.5 it is below its change, and a larger sheet keeps its mark. A longer ring gets more breaks, and its mark falls. The free squares come nearer to zero, too.
:::

::: answer chk:nei-bonus-or-price
1. The steepest curve is the ring with the pull, $b = 9$. The middle one has $b = 1$. The one with two steps has the push, $b = 1/9$.
2. Two places are full, and they lie across the ring. So no full place has a full neighbour. Nearly three quarters of the rings have two full places there. To put in the next molecule the gas must pay for two pushes, and that needs a much higher pressure.
:::

::: answer chk:nei-which-power
1. The steeper line has the slope 1/2 and belongs to the average neighbour. The other one has 0.33 and belongs to the grid in space.
2. With 1/2 it shrinks by $\sqrt{100} = 10$. With 0.3265 it shrinks by $100^{0.3265} = 4.5$.
:::

::: answer chk:nei-thread
1. $10 - 4 + 1 = 7$ places. A piece of 10 links has one place, the whole thread.
2. The thread with 60 links. By the rule of one piece it has 46 %, and the short one 6 %.
3. No. If a start costs nothing, each link decides for itself, and its share of wound is $s/(1+s)$, in a thread of any length. It is the same as the ring with $b = 1$. The rule of one wound piece may not be used here, because pieces are then no longer rare.
:::

## First steps

::: solution exr:nei-ring-of-three
*(a)* DDD and LLL have three equal pairs: $-3$. The other six ways have one square that differs from the other two: one equal and two unequal pairs, $+1$.

*(b)* $Q = 2\,\mathrm{e}^{3} + 6\,\mathrm{e}^{-1} = 40.17 + 2.21 = 42.38$. All agree with the share $40.17/42.38 = 0.948$.

*(c)* $(2\cosh1)^3 + (2\sinh1)^3 = 29.39 + 12.98 = 42.38$. For three squares the second term is not small.

*(d)* Taking turns needs an even number of squares. In a ring of three the third square is a neighbour of the first one, and one pair must agree. So $+3$ is not possible.
:::

::: solution exr:nei-energy-of-a-grid
*(a)* and *(b)* There are 32 pairs, and each break changes $-1$ into $+1$. So the energy is $-32 + 2\times$ breaks. One dark square: 4 breaks, $-24$. The block: 8 breaks, $-16$. Columns dark, dark, light, light: 2 breaks in each row, 8 in all, $-16$. Columns that take turns: 4 breaks in each row, 16 in all, 0.

*(c)* The block has four pairs of full neighbours. A full row has four, too, because its ends are joined. A bent row of four, for example in the form of an L, has three.

*(d)* The four dark ones. Each has two neighbours that agree and two that do not. A light square beside the block has only one dark neighbour, so its turn costs 4.
:::

::: solution exr:nei-other-dice
*(a)* $\mathrm{e}^{-4/(kT)} = 1/8$, so $kT = 4/\ln8 = 1.924$, and two eights for a cost of 8, because $\tfrac1{64} = \left(\tfrac18\right)^2$.

*(b)* More often. The grid is colder.

*(c)* $\mathrm{e}^{-4/2.269} = 0.172$, a little more than 1/6. Turn the square when the two digits are 00 to 16. For a cost of 8 you need this twice. (The exact number is $(\sqrt2-1)^2$. So the ordinary die is only a little too cold for the change.)
:::

::: solution exr:nei-half-full
*(a)* At $x = 1/b = 1/4$.

*(b)* The terms are 1, $4\times\tfrac14 = 1$, $18\times\tfrac1{16} = 1.125$, $4\times16\times\tfrac1{64} = 1$ and $256\times\tfrac1{256} = 1$. Their sum is 5.125. The shares are 19.5, 19.5, 22, 19.5 and 19.5 %.

*(c)* At $x = 1$ the terms are 1, 4, 6, 4 and 1, and the shares are 6, 25, 37.5, 25 and 6 %. The bonus takes from the middle and gives to the two ends. Both rings are half full in the mean.

*(d)* $2.479\,\ln4 = 3.4$ kJ/mol.
:::

## Two ideas at once

::: solution exr:nei-open-row
*(a)* The first square has 2 colours. Each of the $N-1$ pairs is equal, with the factor $\mathrm{e}^{K}$, or it is a break, with $\mathrm{e}^{-K}$. The pairs are free of each other, so the sum is a product of $N-1$ equal brackets: $2(\mathrm{e}^{K}+\mathrm{e}^{-K})^{N-1}$.

*(b)* $2\times3.086^3 = 58.79$. Sorted by breaks: $2(\mathrm{e}^{3} + 3\mathrm{e}^{1} + 3\mathrm{e}^{-1} + \mathrm{e}^{-3})$ is also 58.79.

*(c)* The ring has the same 16 ways and one pair more. In most ways this pair agrees, and that lowers the energy.

*(d)* Nobody comes back to the first square. The last one may have the other colour.
:::

::: solution exr:nei-heat-of-the-ring
*(a)* With $U = (-8\,\mathrm{e}^{4K} + 8\,\mathrm{e}^{-4K})/Q$ you get $-3.736$, $-3.602$ and $-3.450$.

*(b)* $(3.736 - 3.450)/0.2 = 1.43\,k$. (The exact slope is 1.444.)

*(c)* The energy goes to 0, because all 16 ways become equal, and equal and unequal pairs cancel. When it does not change any more, the heat capacity is zero.

*(d)* In both the cold sample cannot pay the first step, and the hot one has nothing left to take up. The hump of the ring stays as it is. The peak of a sheet gets higher and narrower with the size.
:::

::: solution exr:nei-chess
*(a)* The two chess boards: all neighbours differ.

*(b)* Each pair has one square on a white field and one on a black field. Exactly one of them is turned over, so an equal pair becomes an unequal one, and the other way round. Each way of the new grid goes to one way of the old grid with the same energy, and no way is left out. So both sums have the same terms.

*(c)* Also at 2.269. The mean mark is no order parameter: a chess board has as many dark as light squares, and the mean is zero in the best order. Take the mark after turning over the white fields. It says how much of a chess board there is.

*(d)* One pair must agree: $-1-1+1 = -1$. Six of the eight ways have this energy. The ring cannot please all three pairs. The trick of (b) does not work here, because three places in a ring cannot be sorted into white and black.
:::

::: solution exr:nei-average-other-grids
*(a)* With $z$ neighbours of mean mark $m$ the energy is $\mp z\varepsilon_\mathrm{n}m$, so $m = \tanh(z\varepsilon_\mathrm{n}m/(kT))$. The slope at the start is 1 at $kT = z\varepsilon_\mathrm{n}$.

*(b)* Row: 2, and the truth is that there is no change at all. Sheet: 4, and the exact place is 2.269, or 0.57 of it. Space: 6, and there is no exact number.

*(c)* Near 0.8. The estimate is too high, and it gets better with more neighbours: 0 for two neighbours, 0.57 for four. For six it should be between 0.57 and 1.

*(d)* Good. The mean over a huge number of neighbours hardly wanders, so it does not matter which of them has turned.
:::

::: solution exr:nei-two-kinds
*(a)* A single place has two ways, empty with 1 and full with its factor $f$. So it is full with the share $f/(1+f)$. Half of the places have $f = x$, and half have $f = 9x$.

*(b)* At $x = 1/3$: the shares are 1/4 and 3/4, and the mean is 1/2.

*(c)* $4.66/0.0238 = 196$, and not 81. The surface fills more slowly.

*(d)* No. Two different kinds fill one after the other, so a mixture makes each curve wider. A smaller range needs places that help each other.
:::

::: solution exr:nei-boiling-line
*(a)* Turn over all squares of the liquid. You get a vapour with the same energy, so the holes of the one are the molecules of the other. The two shares add up to 1.

*(b)* By 0.00149, 0.00146 and 0.00144 g/cm³ for each kelvin. This is nearly a straight line.

*(c)* $0.4692 - 0.96\times0.00144 = 0.4678$, and this is 0.04 % above the data. People have used this line to find the density at the top.

*(d)* In a warm liquid the molecules move apart a little, everywhere and not only at holes. Places on a grid stay where they are. Also, a molecule in the vapour is not the mirror image of a hole in the liquid: a hole can have any size.
:::

::: solution exr:nei-helix-forty
*(a)* $40 + 39 + \dots + 1 = 820$, and $q = 1 + 0.820$.

*(b)* $0.820/1.820 = 45$ %. The mean length is 14 links, so $0.45\times14/40 = 16$ % of the links are wound.

*(c)* The sum must be larger than 1: $n(n+1)/2 > 1000$, and this is so from $n = 45$ on.

*(d)* No piece can go over the middle, so the thread is like two threads with 19 and 20 links. Each of them has about 6 % wound links. One link in the middle takes away more than half of the helix.
:::

::: solution exr:nei-is-this-a-test
*(a)* No. The slope was put in, and it came out. It shows that the author did not make a mistake with the drawing.

*(b)* It is a weak one. Perhaps the equation would fit as well with the power 0.35 or 0.30. One must fit again with other powers and compare. And the points that matter are the few near the top.

*(c)* "Not 1/2" is safe. The difference gets 8 times smaller over the whole table, and a square root would need 20 times. No small fault of an equation makes this. The digits of 0.350 hang on the form of the equation.

*(d)* For example: measure both densities at ten temperatures within a tenth of a degree below the top, find the top from the same points, and fit the power with no number put in. If 0.40 comes out, with a doubt of 0.01, then 0.325 is wrong for this fluid.
:::

## An evening each

::: hint exr:nei-one-half
In (b) one $m$ can be cancelled on both sides. Which answer do you lose with it? In (c) keep only the terms with the lowest power of $d$.
:::

::: solution exr:nei-one-half
*(a)* $4\varepsilon_\mathrm{n}m/(kT) = kT_\mathrm{c}m/(kT) = m\,T_\mathrm{c}/T$.

*(b)* With $r = T_\mathrm{c}/T$ the equation is $m = rm - r^3m^3/3$. One answer is $m = 0$. For the other ones divide by $m$: $m^2 = 3(r-1)/r^3$.

*(c)* $r = 1/(1-d) \approx 1 + d$, so $r - 1 \approx d$, and $r^3 \approx 1$. This leaves $m^2 \approx 3d$. For $T > T_\mathrm{c}$ the right side is negative, and only $m = 0$ is left.

*(d)* $\sqrt{0.03} = 0.1732$, too high by 0.4 %. $\sqrt{0.3} = 0.548$, too high by 4 %.
:::

::: hint exr:nei-partner
For (b) put in the two values of $u$ and use the definitions of $\cosh$ and $\sinh$. For (c) sum over the mark of *one* square first: it is $+1$ once and $-1$ once.
:::

::: solution exr:nei-partner
*(a)* With no line all $2N$ pairs agree: the factor is $\mathrm{e}^{2NK}$. Each break changes $\mathrm{e}^{K}$ into $\mathrm{e}^{-K}$, so it brings the factor $\mathrm{e}^{-2K}$. Each drawing of closed lines belongs to two ways, because the colours can be changed for each other.

*(b)* For $u = 1$: $\cosh K + \sinh K = \mathrm{e}^{K}$. For $u = -1$: $\cosh K - \sinh K = \mathrm{e}^{-K}$.

*(c)* A picked pair brings the marks of its two squares. A square with an odd number of lines has its mark to an odd power. This is $+1$ for dark and $-1$ for light, and the sum of both is zero. With an even number it is $+1$ for both, and the sum is 2. So each drawing that is left has the factor $2^N$, and each line in it has $\tanh K$.

*(d)* The lines of the warm sum join the middles of squares, and those of the cold sum run along their edges. Both make a net of squares, so for a large sheet the drawings are the same. With $\mathrm{e}^{-2K} = \sinh K/\cosh K$ you get
$$ 1 = \mathrm{e}^{2K}\,\frac{\mathrm{e}^{K}-\mathrm{e}^{-K}}{\mathrm{e}^{K}+\mathrm{e}^{-K}}, \quad\text{so}\quad \mathrm{e}^{4K} - 2\,\mathrm{e}^{2K} - 1 = 0 \quad\text{and}\quad \mathrm{e}^{2K} = 1+\sqrt2. $$
Then $K = \tfrac12\ln(1+\sqrt2) = 0.4407$ and $kT_\mathrm{c} = 2.269\,\varepsilon_\mathrm{n}$. The "if" was that there is one change only. The full proof shows it.
:::

::: hint exr:nei-alloy
What matters is not A or B, but if an atom sits on the *right* field. For (c): with chance 50 % sit on corners, and with perfect order 100 %.
:::

::: solution exr:nei-alloy
*(a)* All A on corners and all B in the middles, or the other way round.

*(b)* Call an atom "dark" when it is an A on a white field or a B on a black field, and "light" in the other two cases. Two neighbours are always on fields of different colour. If both are dark or both are light, they are an A and a B, and this pair is cheap. If they differ, they are two of the same metal. So this is the grid with the price of @def:nei-grid-energy, only with eight neighbours.

*(c)* The share of A atoms on the right places goes from 0.5 to 1. So take $2\times0.8 - 1 = 0.6$.

*(d)* At $8\varepsilon_\mathrm{n}$. It is too high, as in the sheet, but less so, because eight neighbours are more than four [@deoliveira2025].

*(e)* Then equal atoms collect, and the alloy parts into a piece rich in A and one rich in B. It is the picture of liquid and vapour, @fig:nei-liquid-vapour.
:::

::: hint exr:nei-island
The weight of all edges with $L$ steps is about (number of forms) × (factor). Write it as one number to the power $L$. When does it grow with $L$?
:::

::: solution exr:nei-island
*(a)* At most three choices for each step, so at most $3^L$.

*(b)* $3^L\,\mathrm{e}^{-2KL} = (3\,\mathrm{e}^{-2K})^L$. It falls with $L$ when $3\,\mathrm{e}^{-2K} < 1$, and grows when it is above 1.

*(c)* At $2K = \ln3$, so $kT = 2/\ln3 = 1.82\,\varepsilon_\mathrm{n}$. This is 20 % below 2.269. We counted too many forms. An edge may not cross itself, and it must come back to its beginning. So the true edges get the upper hand only at a higher temperature. But the guess shows the main thing: below 1.82 long edges are rare.

*(d)* The edge of a piece in a row is two breaks, with the factor $\mathrm{e}^{-4K}$, for each length. The second end can lie in any of $N$ places. For a long row $N\,\mathrm{e}^{-4K}$ is larger than 1 at each temperature above zero. So the change is at $T = 0$, or, in plain words, there is none.
:::

::: hint exr:nei-oxygen
For four places that all touch, count the pairs of full neighbours: two full places make one pair, three make three, and four make six.
:::

::: solution exr:nei-oxygen
*(a)* The ring: between 12 and 13, about 12.6. The pull is $2.579\,\ln12.6 = 6.5$ kJ/mol. All touching: a little below 5, and $2.579\,\ln4.9 = 4.1$ kJ/mol.

*(b)* $q = 1 + 4x + 6b\,x^2 + 4b^3x^3 + b^6x^4$.

*(c)* It cannot. One number is explained by one free number in each model. You need more, for example the shares of molecules with one, two and three oxygen molecules, or the shape of the whole curve.

*(d)* Not likely. The iron atoms are at least twenty times as far apart as an oxygen molecule is long. B1 tells what does the work: the protein goes over from one shape to another, and all four places feel it. So "neighbour" can mean "joined by the same protein". The count needs only the price. It does not say how the price is paid.
:::
