---
title: Solutions
---

## Check yourself

::: answer chk:min-forces
1. Along $y$, upwards. The slope is below zero, so the energy falls when the atom goes to larger $y$.
2. The sums must be zero along each axis, so the third atom has (−0.02, −0.02, 0.00).
3. Methanol has six atoms and 18 slopes. By differences that is 36 energies.
4. Bond too short: the two atoms push each other apart along the bond. Bond too long: they pull together. Angle too large: the hydrogen atoms move towards each other, at right angles to their bonds.
:::

::: answer chk:min-downhill
1. The step is $(+0.020, -0.005)$: to the right and a little down on the map.
2. It rises fastest along the slope itself, $(-20, 5)$. It does not rise at right angles to it, for example along $(5, 20)$.
3. $1/500 = 0.002$ brings you there in one step. From $2/500 = 0.004$ on you never arrive.
4. A has 0.0004: after four steps it is at the bottom line of the valley and stays there. B has 0.0001 and needs about twenty steps for the same way. C has 0.0006 and swings for ever.
:::

::: answer chk:min-learned
1. The slope changes by $4 - (-12) = 16$ over the way $3 - 1 = 2$, so $b = 8$. From the place 3 the bottom lies $4/8 = 0.5$ to the left, at 2.5.
2. Because it asks for a slope of zero, and on a ridge the nearest such place is the top. The first rein stops it: the program looks at the curvatures and turns the bad one round.
3. Nothing. In the direction $y$ she still has only her first guess.
4. A calculation of a step needs one energy and one slope, so four units. The fixed factor needs $160 \times 4 = 640$. The learning walk needs $9 \times 4 = 36$, and the test of the energy is already part of it, because the energy at the new place is needed for the next slope anyway.
:::

::: answer chk:min-names
1. Propane is a tree of eleven atoms, so it has ten bonds. Each of the three carbon atoms gives six angles, together 18. Each $\ce{C-C}$ bond gives $3 \times 3$ twists, together 18. That is 46 names for $3 \times 11 - 6 = 27$ free numbers.
2. A step along $x$ is a mixture. For one atom it can be a stretch and for the next one a twist. Nobody can say before the calculation if it is stiff.
3. Ammonia has $12 - 6 = 6$ free numbers. The three atoms of carbon dioxide lie on a straight line, so only 5 are taken away and 4 are left. Butane has $42 - 6 = 36$.
4. Neither. If both have settled with the same marks at the same energy, they are the same shape. The coordinates change the way and not the end.
:::

::: answer chk:min-is-it
1. A and C. B has one number below zero, so it is a pass and no minimum. D has only five numbers, and ammonia needs $3 \times 4 - 6 = 6$. One is missing, so the list proves nothing yet.
2. The end may be a pass that is almost flat, so that a small push leads down. Or the direction is a soft twist, and the slopes at the stop were not small enough for a clean curvature. Set tighter marks, walk again, and look if the number stays.
3. It has no third turn. If you turn a straight molecule round its own axis, no nucleus moves. So one more direction is left for the shape.
4. "A symmetric start stays symmetric. If the true shape is less symmetric, you will never see it. Push the atoms a little before you start, or compute the wavenumbers at the end." He may save time and lose the answer.
:::

::: answer chk:min-whose
1. Nobody. Butane has a straight valley and two bent ones, and each friend found one of them.
2. The method, the set of functions, and the word "minimum" with its test. It also does not say which length is meant.
3. Because the outer side of the valley is softer. The nuclei spend more time there, and the mean lies farther out than the lowest point.
4. For example a place near (0.2, 0.3), close to the low pass. Start there three times with small changes, or with another rule for the step, and look if the end is the same.
:::

## First steps

::: solution exr:min-one-step
*(a)* Against the slope: to the left and down on the map.

*(b)* $x = 0.500 - 0.0002 \times 164.2 = 0.467$ and $y = 0.500 - 0.0002 \times 138.9 = 0.472$.

*(c)* The fall is the factor times the square of the slope: $0.0002 \times (164.2^2 + 138.9^2) = 0.0002 \times 46\,250 = 9.25$. The program shows 8.65. The ground becomes less steep on the way.

*(d)* At a right angle to the slope, along $(138.9, -164.2)$ or against it. This is the direction of the line of equal height.
:::

::: solution exr:min-count-directions
*(a)* Each atom has three coordinates, there are $N$ atoms, and six motions change no shape: three shifts of the whole molecule and three turns.

*(b)* 3, 4 (it is straight), 9, 21 and 33.

*(c)* Two atoms always lie on a line, so $3 \times 2 - 5 = 1$. It is the bond length.

*(d)* The pair has six atoms and $18 - 6 = 12$ free numbers. The two molecules bring three each. The other six say where the second molecule stands and how it is turned, seen from the first one. These six are the soft ones.
:::

::: solution exr:min-which-walk
*(a)* Walk 1 looks along the line. It goes until the ground rises again, then it turns, and so it runs to and fro across the valley. Walk 2 learns. It has the fewest points, it takes long steps, and after the first few it follows the valley. Walk 3 has the fixed factor. Its points lie closer and closer together, because a flat place gives a short step.

*(b)* The one that learns. Its table of curvatures is right to one percent at the end. The other two know nothing but their last slope.

*(c)* The step can go up to the pass, as in @fig:min-newton-wrong. Newton without reins looks for a slope of zero and does not ask whether it is high or low.
:::

::: solution exr:min-price-by-differences
*(a)* $2 \times 3 \times 13 = 78$.

*(b)* With differences $79 \times 40 = 3160$ s, which is 53 minutes. With the slopes of the program 80 seconds.

*(c)* 22 hours against 33 minutes.

*(d)* Two slopes for each of the 39 coordinates, each with its energy: $78 \times 80 = 6240$ s, or 104 minutes. The test costs three times as much as the walk. A program that knows a formula for the curvatures is faster, but the test stays expensive.
:::

## Two ideas, or a graph

::: solution exr:min-best-factor
*(a)* The distance along each direction is multiplied by $1 - tb$. It shrinks if $-1 < 1 - tb < 1$, so $0 < tb < 2$. The largest curvature is the first to break this, so $t < 2/b_2$.

*(b)* $1 - tb_1 = -(1 - tb_2)$ gives $2 = t(b_1 + b_2)$.

*(c)* Put it in: $1 - 2b_1/(b_1 + b_2) = (b_2 - b_1)/(b_1 + b_2)$.

*(d)* The left valley: $3658/4478 = 0.817$. From $0.817^n = 1/1000$ follows $n = 6.908/0.202 = 34$ steps. The molecule: $299/301 = 0.99336$, and $n = 6.908/0.00667 = 1036$ steps. Each of them is a full calculation.

*Look back.* This is the best that a fixed factor can do, and you would have to know the curvatures to choose it.
:::

::: solution exr:min-bottom-between
*(a)* The way is $2/52.918 = 0.03779$ bohr. So $b = (0.01523 + 0.00773)/0.03779 = 0.608\,E_\mathrm{h}/\mathrm{bohr}^2$.

*(b)* From 94 pm the way is $0.00773/0.608 = 0.0127$ bohr, or 0.67 pm. The bottom is at 94.67 pm, and the curve has it at 94.64 pm.

*(c)* The two places are nearer to each other. The bend of the curve changes less between them, so a parabola fits better.

*(d)* $b = 0.0573/0.18897 = 0.303$, and the way back from 100 pm is $0.0527/0.303 = 0.174$ bohr or 9.2 pm. That gives 90.8 pm, on the other side of the bottom. Far out the curve bends less, so the walker believes in a soft bowl and jumps too far. This is what the water molecule did in its second step (@sec:min-when-to-stop).
:::

::: solution exr:min-flat-ammonia
*(a)* Four atoms, not on a line: $12 - 6 = 6$. The count is right. One number has a minus, so it is no minimum.

*(b)* There are pairs of motions that differ only by a turn of the molecule. This happens when a shape has a threefold axis. The three hydrogen atoms are still equal.

*(c)* The nitrogen atom goes up and the three hydrogen atoms go down, or the other way round. The umbrella folds.

*(d)* Move the atoms a little along this motion and walk again. Up and down give two minima. They are the same pyramid, once with the tip up and once with the tip down.

*(e)* Flat ammonia. It falls in one direction only, to a valley on each side. Straight water falls in two directions, so it is a top in this respect, and the way from one bent form to the other does not lead over it as over a pass. Chapter 5 is about ends with exactly one minus.
:::

::: solution exr:min-walk-in-feet
*(a)* Her valley looks the same on her paper, but the axis has other numbers. The height changes by the same amount over a smaller number of units. So her slope has a larger number, $g' = q\,g$.

*(b)* Her step in her units is $s' = -0.5\,q\,g$. In bohr it is $q\,s' = -0.5\,q^2 g$. Yours is $-0.5\,g$.

*(c)* Her curvature is $b' = q^2 b$. So $s' = -g'/b' = -g/(q\,b)$, and in bohr this is $-g/b$.

*(d)* Then each coordinate has its own unit, and one factor $t$ for a length and an angle makes no sense. A walk along the slope depends on the units. The step of Newton does not, because the curvature carries the unit with it. A learned curvature does the same after some steps, if the first guess is made for each kind of coordinate.
:::

::: solution exr:min-does-not-settle
*(a)* Both marks for the slope are fulfilled, the mean one (1.2 against 3.0) and the largest one (3.8 against 4.5). The change of the energy is not (7.4 against 1.0). The two marks for the step are not fulfilled either: 0.9 pm against 0.12 pm, and 3.1 pm against 0.18 pm.

*(b)* It swings between two groups of places and does not come nearer. In @fig:min-to-and-fro a walk with a large factor goes to and fro in the same way.

*(c)* The direction is soft, and the step jumps from side to side of the flat valley. Or the energy itself trembles, because the program for the electrons works with a grid or with a loose mark of its own. Then the slope does not fit the energy exactly.

*(d)* She is right if she needs only the energy to 0.1 kJ/mol, and if no soft direction matters for her question. She has to compute the wavenumbers. With a place that is not flat the lowest ones may come out below zero, and then she knows nothing.

*(e)* For example: start again from the last structure, so that the program throws away its old guess of the curvatures. Take a finer grid and a tighter mark for the electrons. Allow only smaller steps. Compute the true curvatures once and go on from there.
:::

::: solution exr:min-names-of-a-ring
*(a)* 6 $\ce{C-C}$ and 12 $\ce{C-H}$ bonds are 18 lengths. Six carbon atoms with 6 angles each are 36. Six $\ce{C-C}$ bonds with $3 \times 3$ twists each are 54. Together there are 108 names.

*(b)* $3 \times 18 - 6 = 48$.

*(c)* In a chain the two halves are free. In a ring they are joined a second time on the other side. If you turn one bond, the ends must still meet, so other angles and twists have to follow.

*(d)* There is no such shape. It must look for the real shape that fits the wished changes best, and this takes some rounds of trying. Most programs do it without a word.
:::

## Three stars

::: hint exr:min-newton-on-a-ridge
Treat $x$ and $y$ separately. For (d), compare $1/(\lambda + b)$ with $1/\lambda$.
:::

::: solution exr:min-newton-on-a-ridge
*(a)* The slopes are $-ax$ and $by$, and the curvatures are $-a$ and $b$. The step is $s_x = -(-ax)/(-a) = -x$ and $s_y = -y$. It ends at $(0, 0)$, the pass, from every start.

*(b)* $s_x = ax/a = +x$ and $s_y = -y$. Along $x$ the distance from the ridge doubles, and that is downhill. Along $y$ it goes to the bottom. Compare this with the straight water, whose bend doubled in each step.

*(c)* Along $x$ the step is $ax/(\lambda - a)$. It leads away from the ridge only if $\lambda > a$. Along $y$ it is $-by/(\lambda + b)$, which goes downhill for each $\lambda \geq 0$.

*(d)* Then all curvatures are nearly $\lambda$, and $\mathbf s = -\mathbf g/\lambda$. It is the step along the slope, with the small factor $t = 1/\lambda$. So $\lambda$ leads from the bold step to the careful one.

*(e)* No. At $x = 0$ the slope along $x$ is zero, and both steps are zero there. You need a push.
:::

::: hint exr:min-mean-error
Error is computed minus measured. For (c) sort the bonds into those with a hydrogen atom and those without.
:::

::: solution exr:min-mean-error
*(a)* The other seven errors have the mean −1.7 pm. So you foretell $120.75 - 1.70 = \qty{119.05}{pm}$. The run gives 115.17, and you miss by 3.9 pm.

*(b)* Without $\ce{H2}$ the mean is −2.4 pm. You foretell $74.14 - 2.41 = \qty{71.74}{pm}$, and the run gives 73.51. The miss is 1.8 pm, half as large, and it goes the other way.

*(c)* Bonds with a hydrogen atom have errors from −0.4 to −1.6, with a mean of −0.9 pm. Bonds between two heavier atoms have −2.5 to −5.6, with a mean of −3.5 pm. A bond of several electron pairs is hard for one determinant, and here all four bonds of the second group are double or triple. So the kind of atom and the number of pairs are mixed in this list. You cannot say which of the two makes the groups. A single bond between heavier atoms, such as the one in $\ce{F2}$ or $\ce{C2H6}$, would tell you.

*(d)* "After the correction, a bond that was not in the table was still off by 1.8 pm in one test and by 3.9 pm in another. Expect an error of a few pm, and more for a bond of a kind that the table does not have."

*(e)* For B3LYP the mean of the other seven is 0.1 pm for $\ce{O2}$ and 0.0 for $\ce{H2}$. The misses are 0.4 and 0.3 pm. They are small because the method is good, and not because the mean helps: a correction by zero changes nothing. The groups of (c) do help here. With hydrogen the mean is +0.4 pm, without it −0.4 pm.
:::

::: hint exr:min-ridge-start
Hold a mirror on the line. What must the image of the whole situation look like?
:::

::: solution exr:min-ridge-start
*(a)* Only along the line. An arrow with a part to the left would have a mirror image with a part to the right, and at one place there is only one force.

*(b)* Everything that the walker knows, all heights and slopes so far, is its own mirror image. A rule that treats left and right in the same way can only give a step that is its own mirror image. Such a step lies on the line.

*(c)* From rounding. The computer keeps about 16 digits, and the last one is not symmetric. On a ridge the small error grows with each step, by a factor of about two in our water. After 50 doublings $10^{-16}$ has become 0.1. The side depends on the order of the sums, so on one computer with one program it is often the same side again.

*(d)* "The two valleys are mirror images and have the same height. You have measured the habit of your computer." The test: turn the start round and run it again.
:::

::: hint exr:min-floppy-stop
Near $\varphi = 0$ is $1 - \cos 3\varphi \approx 9\varphi^2/2$. And 100 pm are 1.8897 bohr.
:::

::: solution exr:min-floppy-stop
*(a)* $E \approx \tfrac12 \times \tfrac92 B\varphi^2$, so the curvature is $4.5\,B = \qty{54}{kJ/mol}$ for each radian squared, or $54/2625.5 = 0.02057\,E_\mathrm{h}$. One radian is an arc of 1.8897 bohr, so
$$ b = \frac{\qty{0.02057}{}}{\qty{1.8897}{}^2} = \qty{0.00576}{}\,E_\mathrm{h}/\mathrm{bohr}^2. $$

*(b)* $0.00045/0.00576 = 0.0781$ bohr, which is $0.0781/1.8897 = 0.0413$ rad or 2.4°. The energy that is left is $0.00045^2/(2 \times 0.00576) = 1.76 \times 10^{-5}\,E_\mathrm{h}$ or 0.05 kJ/mol. You do not need to care.

*(c)* The curvature is 24 times smaller, 0.00024. The rule gives $0.00045/0.00024 = 1.9$ bohr or 57°, which is nonsense. The parabola is no longer good. The steepest slope of this twist is $\tfrac32 B = \qty{0.75}{kJ/mol}$ for each radian, or 0.00015 $E_\mathrm{h}$/bohr. It lies below the mark *everywhere*. The program may stop at any angle.

*(d)* 1° is 0.01745 rad or 0.033 bohr, and $0.033 \times 0.00024 = 8 \times 10^{-6}\,E_\mathrm{h}$/bohr. This is about 50 times smaller than the usual mark.

*Look back.* For a twist this soft all angles are open at room temperature anyway, so one angle is the wrong question.
:::

::: hint exr:min-methods-paragraph
Go through the chapter in its order: start, walk, stop, test, method.
:::

::: solution exr:min-methods-paragraph
*(a)* The start: a flat drawing is symmetric, and one start finds one valley. The stop: "converged" to which marks? The test: another method and another set were used for the frequencies than for the walk, so the slopes are not zero there. The second shape: loose marks on one side and usual ones on the other side break the rule of Chapter 1: both sides in the same way. One can also ask how the second conformer was found, and whether there is a third one.

*(b)* The start and the marks can change the shape, or its energy. The frequencies with another method spoil the proof.

*(c)* For example: "We built five starts of the molecule (invented) and optimized each with B3LYP-D4/def2-TZVP to a largest slope of 0.000015 $E_\mathrm{h}$/bohr. They ended in two different shapes. At both ends we computed all wavenumbers with the same method and set. None is below zero, and the lowest are 41 and 38 cm⁻¹ (invented). The energies of both shapes come from these walks."
:::
