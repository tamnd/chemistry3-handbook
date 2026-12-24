---
title: Solutions
---

## Check yourself

::: answer chk:from-a-list-to-equations
1. The number of R in the third row. The step takes two R, so it must be −2.
2. $r_1 = k_1\,p\,q$, $r_2 = k_2\,r$ and $r_3 = k_3\,r\,r$.
3. X changes by 0. It stands in the rate all the same, because the step takes it before it gives it back. A substance that helps in this way is a catalyst.
4. The sum stays, since it does not ask how large a constant is. The curves do not stay. They have the same shapes, but all of it happens in half the time.
:::

::: answer chk:the-calm-reaction-that-broke
1. Each step multiplies the push by −0.6, so $\lambda h = 1.6$, and $\lambda = 1.6/0.010 = 160$ per second. The longest safe step is $2/160 = 0.0125$ s.
2. The largest speed decides: $2/5000 = 4 \times 10^{-4}$ s. One minute needs at least $60/(4 \times 10^{-4}) = 150{,}000$ steps.
3. Halve the step and compare. Also ask the program whether an amount was below zero on the way.
4. All speeds double, and so the longest safe step is half as long.
:::

::: answer chk:look-from-the-end
1. P goes below zero, and a step from the end never does this. So P is from the beginning, with $1 - kh = -0.4$ and $kh = 1.4$. Q is from the end: $1/2.4 = 0.417$.
2. $kh = 3$, and so $1/(1 + 3) = 0.25$ is left. That is five times too much, although nothing looks wrong. A calm step can be a bad step.
3. The guess 1 is wrong by $1 - 1 - 2 = -2$, and this falls 5 times as fast as $x$ grows. The next guess is $1 - 2/5 = 0.6$. It is wrong by −0.32 and falls 3.4 times as fast: 0.506. The right answer is 0.5.
4. Stable means that errors do not grow. It does not mean that they are small. She still needs a second run with a shorter step.
:::

::: answer chk:a-step-that-chooses-its-length
1. P: 102 steps and 0.8 %. Q: 285 steps and 0.1 %. R: 867 steps and 0.011 %. For a figure P is enough, since nobody can see 0.8 percent in a line.
2. It is refused, because 9 is more than 1. The next length is $0.9 \times 2/\sqrt{9} = 0.6$ s.
3. $0.74 - 0.06 = 0.68$.
4. In this reaction the fast part forgets each error, and in the end nearly everything is C. Another reaction may keep its errors or let them grow, and then the last column would look worse.
:::

::: answer chk:twenty-four-reactions-of-clean-air
1. P is HO: it is there only in the light, and its peak is near noon. Q is NO: light makes it out of $\ce{NO2}$ early in the morning, and through the day the nitrogen goes on to $\ce{HNO3}$. R is HCHO: it stays through the night.
2. $1.165 \times 10^{-2} \times 0.5^{0.244} \times \mathrm{e}^{-0.534} = 5.8 \times 10^{-3}$ per second. A typical $\ce{NO2}$ lives for about 170 s, nearly three minutes.
3. None of them. All atoms stay, and half the step gives the same answer. Somebody has to compare the list with its source.
4. For example the molecules from engines and paints, far more NO, the ground on which things settle, or the wind that carries all this away.
:::

## First steps

::: answer exr:mny-four-steps
(a) Rows: −1 −1 +1 0 0; +1 +1 −1 0 0; 0 0 −1 +1 0; 0 −1 0 −1 +1. (b) Only the first rate is not zero: 2. (c) A −0.111, B −0.206, C −0.025, D +0.041, E +0.095. (d) A + C + D + E, and B + C + D + 2 E.
:::

::: solution exr:mny-four-steps
(a) In the order A, B, C, D, E the rows are −1, −1, +1, 0, 0; then +1, +1, −1, 0, 0; then 0, 0, −1, +1, 0; and 0, −1, 0, −1, +1.

(b) $r_1 = 2 \times 1 \times 1 = 2$. The other three need C or D, and there is none, so they are 0. The slopes are −2, −2, +2, 0 and 0.

(c) $r_1 = 2 \times 0.4405 \times 0.3828 = 0.3372$, $r_2 = 0.5 \times 0.4522 = 0.2261$, $r_3 = 0.3 \times 0.4522 = 0.1357$, and $r_4 = 5 \times 0.0495 \times 0.3828 = 0.0947$. The slope of A is $-r_1 + r_2 = -0.1111$. B has $-r_1 + r_2 - r_4 = -0.2059$. C has $r_1 - r_2 - r_3 = -0.0245$. D has $r_3 - r_4 = +0.0409$, and E has $+0.0947$.

(d) C holds one A and one B, and so does D. E holds one A and two B. All A together are $0.4405 + 0.4522 + 0.0495 + 0.0577 = 0.9999$. All B together are $0.3828 + 0.4522 + 0.0495 + 2 \times 0.0577 = 0.9999$. Both should be 1, and the last digit is lost to rounding.

::: figure fig:mny-answer-four {fig=f5-08-answer-four-steps width=1}
The first ten seconds of this list. B runs out, and so nearly half of A is left over.
:::
:::

::: answer exr:mny-longest
(a) 0.4 s, 10 s and $6.7 \times 10^{-4}$ s. (b) 900,000. (c) $10^{-13}$ of it.
:::

::: solution exr:mny-longest
(a) $2/5 = 0.4$ s, $2/0.2 = 10$ s, and $2/3000 = 6.7 \times 10^{-4}$ s.

(b) The largest speed decides for all. $600/(6.67 \times 10^{-4}) = 900{,}000$ steps.

(c) $\mathrm{e}^{-3000 \times 0.010} = \mathrm{e}^{-30} \approx 10^{-13}$. But a program always leaves a little of it, from rounding if from nothing else. With a longer step this little bit grows in each step (@eq:mny-push), and nothing is so small that it cannot become large in this way.
:::

::: answer exr:mny-ringing
(a) −0.6. (b) 80 per second, 0.025 s. (c) −11.2, then 15.7. (d) 3.1.
:::

::: solution exr:mny-ringing
(a) $-4.8/8 = -0.6$, and the other two steps give the same.

(b) $1 - \lambda h = -0.6$, so $\lambda h = 1.6$ and $\lambda = 1.6/0.020 = 80$ per second. The longest safe step is $2/80 = 0.025$ s.

(c) Now $1 - 80 \times 0.030 = -1.4$. The push becomes $-11.2$ and then $+15.7$. It grows.

(d) $8/(1 + 1.6) = 3.1$.
:::

::: answer exr:mny-which-sum
(b) 1 E and 2 P. (c) E + ES, and S + ES + P. (d) The second one: it gives 9 instead of 8.
:::

::: solution exr:mny-which-sum
(a) At the start the tube is clear and has no colour. At the end it is clear and yellow. E and ES are so few that you see nothing of them.

(b) Of the 3 E two are in ES, so 1 E is free. Of the 8 S there are 4 free and 2 in ES, so 2 have become P. The drawing has 1 E, 2 ES, 4 S and 2 P.

(c) In the order E, S, ES, P the rows are −1, −1, +1, 0; then +1, +1, −1, 0; and +1, 0, −1, +1. In each row the numbers of E and ES add up to zero, so E + ES stays. The numbers of S, ES and P add up to zero, so S + ES + P stays. In the box: $1 + 2 = 3$, and $4 + 2 + 2 = 8$.

(d) $1 + 2 = 3$ is right. $4 + 2 + 3 = 9$ is not 8. One P has come from nowhere. The first sum is blind for it, because P does not stand in it.
:::

## One more idea

::: answer exr:mny-one-end-step
(a) $a/(1 + kh)$ and $b + kh\,a/(1 + kh)$. (b) 0.333 of A and 0.667 of B. (c) 0.25, then 0.167, and this is the best.
:::

::: solution exr:mny-one-end-step
(a) The new amounts obey $a' = a - kh\,a'$ and $b' = b + kh\,a'$. The first gives $a' = a/(1 + kh)$, and then $b' = b + kh\,a/(1 + kh)$. Add the two equations: $a' + b' = a + b$.

(b) $kh = 0.5 \times 4 = 2$. A is $1/3 = 0.333$ and B is 0.667.

(c) Now $kh = 1$ for each half: $1/2$ and then $1/4$. As far again: $0.25 - (0.333 - 0.25) = 0.167$. The errors are 0.20, 0.11 and 0.03. With so long a step even the best one is no more than a rough answer.
:::

::: answer exr:mny-how-long
(a) 14 minutes. (b) Almost a year. (c) The step from the end, by a factor of about 250,000.
:::

::: solution exr:mny-how-long
(a) A day has 86,400 s, so it takes $8.6 \times 10^8$ steps and 864 s, about 14 minutes.

(b) $86{,}400/(3 \times 10^{-9}) = 2.9 \times 10^{13}$ steps. At a million a second this is $2.9 \times 10^7$ s, about 330 days. The day would be over long before its computation.

(c) $11{,}656 \times 10{,}000 = 1.2 \times 10^8$ plain steps, so about two minutes. The factor is $2.9 \times 10^{13}/(1.2 \times 10^8) \approx 250{,}000$. The 10,000 is a guess, and it could be ten times wrong without any harm to the answer.
:::

::: answer exr:mny-two-alike
(a) $x = 1 - kh\,x^2$; 0.5, since the other answer is −1. (b) 0.6, 0.506, 0.50002. (c) Right are 0.333 and 0.0050. The step gives 0.5 and 0.068, and Euler gives −199.
:::

::: solution exr:mny-two-alike
(a) $x = 1 - kh\,x^2$. For $kh = 2$ this is $2x^2 + x - 1 = 0$, with $x = (-1 \pm \sqrt{1 + 8})/4$, so 0.5 or −1. No amount is negative, and so it is 0.5.

(b) "Wrong by" is $1 - x - 2x^2$, and it falls $1 + 4x$ times as fast as $x$ grows. From 1: wrong by −2, divided by 5, gives 0.6. From 0.6: wrong by −0.32, divided by 3.4, gives 0.5059. From there we get 0.50002. If you begin on the side of the positive numbers, the guesses find the positive answer.

(c) For $kh = 2$ the right value is 0.333, and the step gives 0.5. For $kh = 200$ the right value is $1/201 = 0.0050$, and the step gives $(-1 + \sqrt{801})/400 = 0.068$. That is 14 times too much, but it is a possible amount. Euler gives $1 - 200 = -199$.
:::

::: answer exr:mny-lost-atom
(a) 2 mol and 1.5 mol; it should stay 2. (b) The last line needs `2 NO2`. (c) Three instead of four. (d) Nitrogen is lost only when the last step happens.
:::

::: solution exr:mny-lost-atom
(a) One $\ce{N2O5}$ has two atoms of nitrogen, so there are 2 mol at the start. At the end the curve stands at 1.5. A quarter is gone.

(b) Lines 1, 2 and 3 are balanced. The last line has 2 N and 4 O on the left, and 1 N and 2 O on the right. It must read `NO + NO3 -> 2 NO2`.

(c) Two $\ce{N2O5}$ fall apart into two $\ce{NO2}$ and two $\ce{NO3}$. One $\ce{NO3}$ gives an NO in the third step, where $\ce{NO2}$ comes back unchanged. This NO takes the other $\ce{NO3}$. The right list makes two $\ce{NO2}$ of them, four in all. The wrong one makes one, three in all. So 3 of 4 atoms of nitrogen are left, and $2 \times 3/4 = 1.5$.

(d) Each time the last step happens, one atom vanishes. This is as often as $\ce{N2O5}$ is used up for good, and so the sum falls together with the curve of $\ce{N2O5}$.
:::

::: answer exr:mny-two-tolerances
(a) 0.03 mm; it is good enough. (b) $10^{-4}$. (c) About 3.1, close to $\sqrt{10}$. (d) About 8600.
:::

::: solution exr:mny-two-tolerances
(a) If the 5 cm stand for the amounts from 0 to 1, then $0.0006 \times 50$ mm $= 0.03$ mm. A printed line is several times as thick. A tolerance of $10^{-2}$ is enough for this figure.

(b) With $10^{-3}$ the error is 0.10 %, and this is just at the limit. With $10^{-4}$ it is 0.011 %. The error of the program should be much smaller than the one that you can bear, so take $10^{-4}$.

(c) $867/285 = 3.0$ and $2712/867 = 3.1$. The error of one step grows with the square of its length. For a tenth of the error the step must be $\sqrt{10} = 3.2$ times shorter, and then there are 3.2 times as many.

(d) $2712 \times 3.16 = 8600$. The program needs 8558.
:::

::: answer exr:mny-steady
(b) $9.185 \times 10^{-6}$. (c) $3.65 \times 10^{-5}$. (d) 71,583 A, 28,416 C and one single B.
:::

::: solution exr:mny-steady
(a) B gains $0.04\,a$ in step 1. It loses $3 \times 10^7\,b^2$ in step 2, one B each time, and $10^4\,b\,c$ in step 3. With the slope zero, gain and loss are equal.

(b) It is a quadratic equation for $b$:
$$ b = \frac{-10^4 c + \sqrt{(10^4 c)^2 + 4 \times 3 \times 10^7 \times \qty{0.04}{}\,a}}{2 \times 3 \times 10^7} = \frac{-2842 + 3393}{6 \times 10^7} = \qty{9.185}{} \times 10^{-6}. $$
The good program has 9.186. Did you notice the root? It is 3393 per second, the large speed of @sec:mny-two-speeds.

(c) With $c = 0$ we have $b = \sqrt{0.04/(3 \times 10^7)} = 3.65 \times 10^{-5}$. This is the highest value that B ever has.

(d) 71,583 A, 28,416 C and 1 B. The glass looks quiet, and nobody can draw this box. But through this one B all of C has come.

(e) She must not leave B out, but she may compute it from $a$ and $c$ with this equation. Then the fast speed is gone from the program, and even Euler can take steps of seconds. She loses the first two thousandths of a second, in which B climbs. For the four days after that nobody will miss them.
:::

## An evening's work

::: hint exr:mny-three-tanks
A does not ask what the others do. Solve its equation first, and put the answer into the next one.
:::

::: answer exr:mny-three-tanks
(b) After two steps: 0.444, 0.111, 0.386 and 0.059. (c) B jumps to −0.25, for $2h = 2$ is the limit. (d) The error of A falls from 0.077 to 0.042.
:::

::: solution exr:mny-three-tanks
(a) With $h = 1$ min:
$$ a' = \frac{a}{\qty{1.5}{}}, \qquad b' = \frac{b + \qty{0.5}{}\,a'}{3}, \qquad c' = \frac{c + 2\,b'}{\qty{1.1}{}}, \qquad d' = d + \qty{0.1}{}\,c'. $$
In the order A, B, C, D each equation has only one unknown. In a list with a way back this would not work.

(b) First step: 0.6667, 0.1111, 0.2020, 0.0202. Second step: 0.4444, 0.1111, 0.3857, 0.0588. Both sums are 1.0000.

(c) The amounts after each step are 0.5, 0.5, 0, 0; then 0.25, −0.25, 1, 0; then 0.125, 0.375, 0.4, 0.1; and 0.0625, −0.3125, 1.11, 0.14. B jumps up and down and does not calm down. Its speed is 2 per minute, so the longest safe step is $2/2 = 1$ min, and we stand exactly on the edge. The sums are still 1.

(d) A is wrong by $0.444 - 0.368 = 0.077$ with steps of 1 min, and by $0.410 - 0.368 = 0.042$ with steps of 0.5 min. Half the step gives about half the error.
:::

::: hint exr:mny-swing
(d) is the ruler for (c). If $V$ grows, the circle grows.
:::

::: answer exr:mny-swing
(a) Both stand still at X = Y = 1. (b) 1.25 and 0.5; 1.56 and 0.56; 1.90 and 0.72. (c) Euler makes the swing grow, and the step from the end lets it die. (d) 2.19 at the start, 3.51 and 2.03. (e) Halve the step.
:::

::: solution exr:mny-swing
(a) X gains one in the first step and loses one in the second: $X - XY$. Y gains one in the second and loses one in the third: $XY - Y$. Both are zero for X = 1 and Y = 1. (They are also zero when nothing is there.)

(b) At the start the slopes are $1 - 0.5 = 0.5$ and $0.5 - 0.5 = 0$, so we get 1.25 and 0.5. Then the slopes are 0.625 and 0.125, and we get 1.5625 and 0.5625. Then 0.6836 and 0.3164 give 1.904 and 0.721.

(c) Euler blows the swing up, until X is negative and the whole thing breaks. The step from the end swallows the swing. The first looks wild, and the second looks as if the reaction came to rest. Both pictures are made by the method.

(d) Start: $1 - 0 + 0.5 + 0.693 = 2.193$. Euler: $0.293 + 1.228 + 3.133 - 1.142 = 3.51$. From the end: $0.841 + 0.173 + 1.156 - 0.145 = 2.03$. The lowest possible value is 2, at rest.

(e) Halve the step, or make the tolerance ten times smaller. A swing that the reaction itself lets die looks the same again. A swing that the method has swallowed lasts longer with the shorter step.
:::

::: hint exr:mny-one-and-two
For (b): $\frac{1}{(1 + u)^2} = 1 - 2u + 3u^2 - \dots$ with $u = z/2$.
:::

::: answer exr:mny-one-and-two
(a) $z^2/2$. (b) $z^2/4$. (c) The two parts with $z^2$ cancel, and $z^3$ is left. (d) 0.0043, 0.0022 and 0.00013.
:::

::: solution exr:mny-one-and-two
(a) $(1 - z + z^2) - (1 - z + z^2/2) = z^2/2$.

(b) $\frac{1}{(1 + z/2)^2} = 1 - z + \frac{3}{4}z^2 - \dots$ The error is $\frac{3}{4}z^2 - \frac{1}{2}z^2 = \frac{1}{4}z^2$, half as large as before.

(c) Twice the second error minus the first is $2 \times \frac{z^2}{4} - \frac{z^2}{2} = 0$. What is left begins with $z^3$. For small $z$ this is much less.

(d) One step gives $1/1.1 = 0.909091$, two halves give $1/1.05^2 = 0.907029$, and as far again is 0.904968. The right value is 0.904837. The errors are 0.00425, 0.00219 and 0.00013. The last one is 17 times smaller than the second, for the same work.

(e) It is careful: it says that the answer is worse than it is. This is honest as long as nobody sells the tolerance as the error of the answer. The program does not know the error of the better answer. To know it, it would have to compute a still better one, and so on without an end.
:::

::: hint exr:mny-which-constant
10 percent more is a factor of 1.10. A factor of 1.26 is 26 percent more, so 2.6 times as much.
:::

::: answer exr:mny-which-constant
(a) Step 8; steps 23 and 24. (b) In order: −9, +14, −4, −7, +3, −4 and −20 percent. (c) Step 24, with step 8 close behind. (d) $s = -0.21$, and −14 percent, as much as step 8.
:::

::: solution exr:mny-which-constant
(a) Step 8 moves HO most, with 5.3 percent. The constants of steps 23 and 24 are known worst, to a factor of 2.

(b) Step 6: $2.6 \times (-3.6) = -9$ percent. Step 8: $2.6 \times 5.3 = +14$. Step 11: $1.2 \times (-3.5) = -4$. Step 12: $2 \times (-3.7) = -7$. Step 19: $2.6 \times 1.2 = +3$. Step 23: $10 \times (-0.4) = -4$. Step 24: $10 \times (-2.0) = -20$.

(c) Step 24, $\ce{HO + NO2}$, comes out first, and step 8 second. One column would not have told you this. Step 23 is as badly known as step 24, but HO hardly asks for it.

(d) $0.98 = 1.10^{s}$, so $s = \ln 0.98/\ln 1.10 = -0.21$. For a factor of 2 this is $2^{-0.21} = 0.86$, so −14 percent. Now steps 8 and 24 are equal, and you may choose the one that is easier to measure. An estimate can put two things on the first place, and then it is honest to say so.

(e) The paper that gives the light gives no uncertainty in its table. So you cannot say how much HO may be wrong because of it. An empty place in a table is not a zero. Before you spend the money, you would look for somebody who has measured this light, and ask how well it is known.
:::

::: hint exr:mny-seven-digits
A number is rounded to the nearest place. If the change is less than half the distance between two places, it goes back to where it was.
:::

::: answer exr:mny-seven-digits
(a) $1.6 \times 10^{-6}$, about 27 places. (b) $1.6 \times 10^{-8}$, and A stays 1 for ever. (c) About $3 \times 10^{16}$ steps, 900 years. (d) About $10^5$ steps.
:::

::: solution exr:mny-seven-digits
(a) The step is $40/10^6 = 4 \times 10^{-5}$ s, and A changes by $0.04 \times 4 \times 10^{-5} = 1.6 \times 10^{-6}$. That is 27 places. Each step is rounded to a whole place, so about one part in fifty of it can be wrong.

(b) The change is $1.6 \times 10^{-8}$. Half the distance is $3 \times 10^{-8}$, and so the chip rounds back to 1. It does the same in the next step, and in all hundred million of them. At the end A is 1, and the right value is 0.202.

(c) The change must be below $5.5 \times 10^{-17}$. So $h < 1.4 \times 10^{-15}$ s, and there are $3 \times 10^{16}$ steps. At a million a second they take $3 \times 10^{10}$ s, about 900 years.

(d) Say that the error of rounding grows like $5.6 \times 10^{-11}\,n$. It is as large as $0.26/n$ for $n^2 = 0.26/(5.6 \times 10^{-11})$, so for $n \approx 70{,}000$. In @fig:mny-smaller the lowest of the points with 7 digits is at 100,000.
:::

::: hint exr:mny-file-for-a-friend
Think of somebody who opens the file in ten years, when both of you have forgotten it.
:::

::: answer exr:mny-file-for-a-friend
(a) The third line lost an $\ce{O2}$. (b) The unit, the temperature, the pressure, and the source of each number. (c) With a third partner the unit has another volume in it; ask for which pressure his number holds.
:::

::: solution exr:mny-file-for-a-friend
(a) The third line has one N and four O on the left, and one N and two O on the right. It must be `NO + O3 -> NO2 + O2`.

(b) In which unit are the amounts, and so the constants? For which temperature are they? For which pressure, or for how much air? Where is each number from, and on which page? A fifth question would be good as well: who made the file, and when?

(c) With two partners the unit is cm³ per particle and second. With three it is cm⁶ per particle squared and second. Your friend has multiplied the constant for three partners by the number of all particles in a cubic centimetre: $6 \times 10^{-34} \times 2.4 \times 10^{19} = 1.5 \times 10^{-14}$. This is allowed, but his number is right at one pressure only. On a mountain it is wrong.

(d) One way:

```text
# Ozone in sunlight. Made by (name), (date). For learning only.
# Particles in a cubic centimetre, and seconds. 298 K and 1 bar.
# light at noon; source: (paper, page)
O3 -> O2 + O ; 3e-4
# contains the air at 1 bar; source: (paper, page)
O + O2 -> O3 ; 1.5e-14
# source: (paper, page)
NO + O3 -> NO2 + O2 ; 1.8e-14
```

(e) For example: count the atoms of each line. Then give one set of amounts and the slopes that you computed by hand from them, so that another program must print the same. A third one: say what the sum of all nitrogen atoms is at the start and at the end.
:::
