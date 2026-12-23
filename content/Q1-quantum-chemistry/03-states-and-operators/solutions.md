---
title: Solutions
---

## Check yourself

::: answer chk:ope-average
1. Mark A, under the top, is the most probable place. Mark B is the average. The long tail on the right pulls it away from the top, as a child on the far end of a seesaw does. Mark C is only a place far out in the tail.
2. The square of level 2 is the same from the left and from the right. So both halves have the same chance, and together they have 100 %.
3. The average is 2 nm. The spread is $0.181 \times 4 = 0.72$ nm.
4. One dot says next to nothing. 0.23 nm is an ordinary result for level 1, and for most other levels, too. The average speaks about many boxes.
:::

::: answer chk:ope-operators
1. The first and the third. The first function comes out twice as high, so its eigenvalue is 2. The third comes out upside down, and its eigenvalue is −1. The second one changes its shape.
2. $\mathrm{e}^{-3x}$ is one, with the eigenvalue −3. $x^2$ gives $2x$, so it is none.
3. $\hat H(5\psi) = 5\hat H\psi = 10\ \mathrm{eV}\times\psi$, which is 2 eV times $5\psi$. The state has 2 eV. A factor in front changes nothing.
4. No. An eigenfunction has one of the levels as its energy, and 0.5 eV is none. It must be a sum of at least two levels.
:::

::: answer chk:ope-travel
1. Hand B, which has turned the most. The hands of levels 1, 2 and 3 turn by 16°, 65° and 147° in half a femtosecond, as 1 to 4 to 9.
2. To the left. The energy is $0.0381 \times 10^2 = 3.81$ eV.
3. The average is zero. One measurement gives a momentum near $+3\pi\hbar/L$ or near $-3\pi\hbar/L$. The value is not fully sharp, because the wave ends at the walls.
4. The cloud does not move, and the average momentum is zero. That part is right. But a single measurement of the momentum gives a value that is not zero, and the state has an energy of motion.
:::

::: answer chk:ope-sums
1. Levels 1 and 3, with 128 and 72 of 200. The chances are 0.64 and 0.36, so the shares have the sizes 0.8 and 0.6. The list says nothing about the angle between the two hands.
2. The step is $3.384 - 0.376 = 3.008$ eV, and the swing takes 1.37 fs. The average place stays in the middle, because both functions are the same from the left and from the right. The cloud gets narrower and wider in turn.
3. They agree in the chances of the two energies, 0.36 and 0.64, and so in the average energy. They differ in the place. At the start one cloud is mostly in the left half, and the other one is its mirror image.
4. $E_2$ again. After the first measurement the electron is in level 2, and this state is stationary.
:::

::: answer chk:ope-limits
1. The second one. The first one speaks about a kick, and the third one hopes for a better lens. The law speaks about two lists of results.
2. It gives $x f' - (xf)' = -f$. The function comes out with the opposite sign.
3. It becomes four times smaller. The spread of the momentum halves, and the energy goes with its square.
4. $\Delta p \ge 5.3\times10^{-29}$ kg m/s, and so the spread of the speed is at least $5.3\times10^{-26}$ m/s. In the whole age of the universe such a ball would creep about 20 nm. No player notices that.
:::

::: answer chk:ope-rules
1. (a) State. (b) Share. (c) Time.
2. It depends on what the friend means. "When you look, you find it somewhere" follows from rule 1, because all chances together are one. "It has a place when nobody looks" is not among the rules, and it does not follow from them. The theory of @sec:ope-before-the-dot adds it, and it gets the same dots.
3. State, when it took the area under $\psi^2$ as a chance. Operator, when it divided the bend by the height. Result, when it said that a dye jumps from one level to another.
:::

## First steps

::: solution exr:ope-tent
*(a)* 0.5 nm, because the tent is its own mirror image.

*(b)* Both halves have the same area, so $2B^2\int_0^{1/2}x^2\,\mathrm{d}x = B^2/12 = 1$ and $B^2 = 12$. In the middle $\psi^2 = 12/4 = 3$ per nm. Level 1 has only 2 there.

*(c)* $2 \times 12 \times \frac13(0.5^3 - 0.45^3) = 0.271$. Level 1 has 0.198. The tent is pointed, so it keeps the electron more in the middle.
:::

::: solution exr:ope-own-or-not
*(a)* $\sin 3x$ with −9, $\mathrm{e}^{2x}$ with 4, and $\cos x + \sin x$ with −1. The function $x^3$ gives $6x$ and is none.

*(b)* Only $\mathrm{e}^{2x}$, with 2. The slope of a sine is a cosine, and the slope of $\cos x + \sin x$ is $\cos x - \sin x$.

*(c)* No. Out comes $-9\sin3x - \sin x$. The parts are stretched by different numbers, so the shape changes. A sum of eigenfunctions is one itself only if both have the same eigenvalue, as $\cos x$ and $\sin x$ have.
:::

::: solution exr:ope-read-the-list
*(a)* The chances are 0.09, 0.36 and 0.55, so the shares have the sizes 0.30, 0.60 and 0.74.

*(b)* $(45 \times 0.376 + 180 \times 1.504 + 275 \times 3.384)/500 = 2.44$ eV. No electron had it.

*(c)* No. With 500 boxes the count of level 2 scatters by $\sqrt{500 \times 0.36 \times 0.64} = 10.7$. A count of 171 is less than one spread away from 180.
:::

::: solution exr:ope-which-cloud-moves
Only (c) and (e). In both of them two different energies are in the state.

Level 3 stands still, with or without the factor i, which only turns the common hand. In (d) the two states have the *same* energy. Their hands keep step, and the sum is a cosine that stands on the ring for ever. In (e) one hill runs round the ring.
:::

## Two ideas at once

::: solution exr:ope-bell
*(a)* $C^2 = 1/(s\sqrt{2\pi})$.

*(b)* Write $u$ for $\mathrm{e}^{-x^2/2s^2}$. The derivative of $xu$ is $u - x^2u/s^2$. The function $xu$ is zero far out on both sides, so the area under its derivative is zero. So the area under $x^2u$ is $s^2$ times the area under $u$, and $\langle x^2\rangle = s^2$. The average place is zero.

*(c)* $\psi' = -x\psi/2s^2$, so the area under $\psi'^2$ is $\langle x^2\rangle/4s^4 = 1/4s^2$. Then $\Delta p = \hbar/2s$ and $\Delta x\,\Delta p = \hbar/2$. The bell reaches the limit.

*(d)* $0.0381/(4 \times 0.1^2) = 0.95$ eV.
:::

::: solution exr:ope-real-momentum-zero
*(a)* $\langle p\rangle = -\mathrm{i}\hbar\int\psi\psi'\,\mathrm{d}x$. The function $\psi^2$ has the derivative $2\psi\psi'$, and it is zero at both walls. So the area is zero. You can also argue without it: the result would be an i times a real number, and an average of measured values must be real. Only zero is both.

*(b)* The derivative is $(f' + \mathrm{i}kf)\,\mathrm{e}^{\mathrm{i}kx}$. The star of $\psi$ takes the hand away. So $\langle p\rangle = -\mathrm{i}\hbar\int ff'\,\mathrm{d}x + \hbar k\int f^2\,\mathrm{d}x = \hbar k$, by (a). A real hill with a row of turning hands on it flies with the momentum $\hbar k$.

*(c)* The spread of the momentum is $\pi\hbar/L$ and not zero. The energy of motion is 0.376 eV for 1 nm. The average is zero because both directions are there in equal parts.
:::

::: solution exr:ope-swing-of-other-boxes
*(a)* Four times as long. The energies are four times smaller, so the step is $1.128/4 = 0.282$ eV, and the swing takes 14.7 fs.

*(b)* The time grows with $L^2$, so $L = \sqrt{100/3.67} = 5.2$ nm.

*(c)* $4.136/10.2 = 0.405$ fs. About 36 of them fit into 14.7 fs. This is why nobody could follow electrons in atoms before there were flashes shorter than a femtosecond.
:::

::: solution exr:ope-slope-squared
*(a)* The area under $-\psi\psi''$ equals the area under $\psi'^2$, because $\psi\psi'$ is zero at both walls. Multiply by $\hbar^2/2m_\mathrm{e}$.

*(b)* The slope is a step: $+B$ on the left and $-B$ on the right. Its square is a flat line at $B^2 = 12$ per nm³. The area under this line over the whole box is the energy, apart from the factor.

*(c)* $0.0381 \times 12 = 0.457$ eV. Level 1 has 0.376 and the parabola 0.381 eV. The tent costs 22 % too much, since it is pointed in the middle.

*(d)* At each place except the middle $\psi'' = 0$, so the first way seems to give zero. All the bend sits in the one corner, where the second derivative is no number. The second way has no trouble there.
:::

::: solution exr:ope-three-slits
*(a)* The hands add up to the length 1, 2 and 3. The chance is the square: 1, 4 and 9.

*(b)* Three equal hands cancel when they form a triangle, at 120° and at 240°. At 180° the outer two point one way and the middle one the other way. The sum has the length 1, and the square is 1.

*(c)* The screen with a small hill between two large ones has three slits. The small hill is nine times lower than the large one. With two slits all hills are of equal kind.

*(d)* No. Ten dots do not show stripes at all. The difference lies in places that stay empty, and for this you need some hundreds.
:::

::: solution exr:ope-turn-and-mirror
*(a)* They are not the same. One is the other after a half turn.

*(b)* With $R = \begin{pmatrix}0 & -1\\1 & 0\end{pmatrix}$ and $M = \begin{pmatrix}1 & 0\\0 & -1\end{pmatrix}$ the products are $RM = \begin{pmatrix}0 & 1\\1 & 0\end{pmatrix}$ and $MR = \begin{pmatrix}0 & -1\\-1 & 0\end{pmatrix}$. The difference is $2RM$, and not zero.

*(c)* Any two turns in the plane of the table, or two turns about any one axis.

*(d)* The two can be sharp in the same state. The place along $y$ and the momentum along $x$ are such a pair, and so are the energy and the momentum on a flat floor.
:::

## An evening with a problem

::: hint exr:ope-lowest-of-a-spring
$\langle x^2\rangle$ is $(\Delta x)^2$ plus the square of the average place, so it is never smaller than $(\Delta x)^2$. In (b) write $u$ for $(\Delta x)^2$. A sum of the form $a/u + bu$ is smallest where both terms are equal.
:::

::: answer exr:ope-lowest-of-a-spring
*(a)* $\langle E\rangle = \langle p^2\rangle/2m + \tfrac12k_\mathrm{f}\langle x^2\rangle$. By @eq:ope-spread $\langle x^2\rangle = (\Delta x)^2 + \langle x\rangle^2$, and the same holds for $p$. The squares of the averages are not negative, so leaving them out makes the sum smaller or leaves it.

*(b)* $\langle E\rangle \ge \frac{\hbar^2}{8m\,(\Delta x)^2} + \tfrac12k_\mathrm{f}(\Delta x)^2$. Both terms are equal at $(\Delta x)^4 = \hbar^2/(4mk_\mathrm{f})$, so $(\Delta x)^2 = \hbar/(2\sqrt{mk_\mathrm{f}})$.

*(c)* Each term is then $\tfrac14\hbar\sqrt{k_\mathrm{f}/m}$, and the sum is $\tfrac12\hbar\sqrt{k_\mathrm{f}/m}$.

*(d)* Yes. It needs the product exactly at the limit and both averages zero. The bell of @exr:ope-bell with $s = \Delta x$ does it. Chapter 4 finds the same state from the wave equation.

*(e)* In the box $\Delta x$ is at most $L/2$, so $\Delta p$ is at least $\hbar/L$, and the energy is at least $\hbar^2/2m_\mathrm{e}L^2 = 0.038$ eV. The true lowest level is ten times higher. The bound is right, and it is a poor one here, because hard walls are something else than a bell.
:::

::: hint exr:ope-given-average
With the chance $P$ for the upper level the average is $E_1 + P(E_j - E_1)$. For the spread of two values use $\sqrt{P(1 - P)}$ times their distance. In (e) write the average as a sum over all levels, and replace each energy by the smallest one.
:::

::: answer exr:ope-given-average
*(a)* $P_2 = (1.00 - 0.376)/1.128 = 0.553$ and $P_1 = 0.447$. The shares have the sizes 0.668 and 0.744. Their signs and angles are free.

*(b)* $P_3 = 0.624/3.008 = 0.207$ and $P_1 = 0.793$, so the shares are 0.890 and 0.455.

*(c)* $\sqrt{0.553 \times 0.447} \times 1.128 = 0.56$ eV, and $\sqrt{0.207 \times 0.793} \times 3.008 = 1.22$ eV. The first one is nearer, and it is far from sharp.

*(d)* No. The levels are 0.376, 1.504, 3.384 eV and so on.

*(e)* $\langle E\rangle = \sum_j P_jE_j \ge \sum_j P_jE_1 = E_1$, because each energy is at least $E_1$ and the chances add up to one. This short line is the whole idea of Chapter 7.
:::

::: hint exr:ope-back-at-the-start
The hand of level $j$ turns $j^2$ times while the hand of level 1 turns once. After half of the time it has made $j^2/2$ turns. When is this a whole number, and when is a half left over?
:::

::: answer exr:ope-back-at-the-start
*(a)* After $h/E_1$ the hand of level $j$ has made exactly $j^2$ turns. All hands point as at the start. For 1 nm this takes 11.0 fs.

*(b)* After half of the time an even $j$ has made a whole number of turns, since $j^2/2$ is whole. An odd $j$ has half a turn left over and changes its sign. Now look at the mirror image: $\psi_j(L - x)$ is $\psi_j(x)$ for odd $j$ and $-\psi_j(x)$ for even $j$. So after $t_1/2$ the state is the mirror image of the start, times −1. The cloud is the mirror image.

*(c)* The hill is at $L/4$, then at $3L/4$, then at $L/4$ again. The hands of levels 1, 2 and 3 at $t_1/2$ show this. Level 1 points backwards, level 2 points as at the start, and level 3 points backwards. In between the cloud has many hills.

*(d)* The hands never all come back at the same time, as a rule. The state comes near to its start now and then, and each time a little differently.
:::

::: hint exr:ope-light-that-beats
Two swings with slightly different times are out of step when one of them is half a turn ahead. For (c) ask after which time a hand that belongs to 0.2 eV has made half a turn.
:::

::: answer exr:ope-light-that-beats
*(a)* One swing takes 120 fs, so the energies are $4.136/120 = 0.034$ eV apart. That is 278 cm⁻¹ in the units of Chapter 4.

*(b)* If one molecule swings 1 % faster than another one, it is half a swing ahead after 50 swings.

*(c)* The hands of two molecules whose steps differ by 0.2 eV are half a turn apart after $4.136/(2 \times 0.2) = 10$ fs. One swing takes $4.136/2.2 = 1.9$ fs. So some five swings are in step, and then the many small antennas no longer work together. This is an estimate of size and not more.

*(d)* No. The beat of the light belongs to the crowd. Each molecule may go on swinging, only no longer in step with its neighbours. A real molecule also loses energy to its surroundings, and that is another matter.
:::

::: hint exr:ope-two-theories
For (b) think of balls, and of closing one slit. For (d) decide first what you want from a theory: numbers, or a picture of what is there.
:::

::: answer exr:ope-two-theories
*(a)* For example: each electron makes one sharp dot, and many dots make the same stripes each time.

*(b)* Balls that go through one slit or the other and know nothing of the second one. With such balls the screen with two open slits would be the sum of the two screens with one slit. In truth there are places that get fewer dots when the second slit is opened.

*(c)* This is open. As long as both theories give the same chances for all results, no count of dots can decide. A result in which they differ would do it, and nobody has one.

*(d)* There is no single good answer. A good answer says what a theory is for, and it names a price. For Ana's side: fewer things are claimed that nobody can check. For Ben's side: a clear picture can lead to questions that nobody asked before.
:::
