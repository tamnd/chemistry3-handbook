---
title: Length and angle
---

A friend sends you nine numbers, the places of the three atoms of water. She does not say what the bond length is, and she does not say what the angle is. She says that you have both already.

She is right, and you can get them out without a ruler and without a protractor. The length needs the theorem of Pythagoras. The angle needs one more idea, and it turns out to be shorter than the length.

## Pythagoras, twice {#sec:vec-length}

On the page a length is the long side of a right triangle. An arrow in space has three components. Think of a box whose edges have the lengths of the three components, as in @fig:vec-pythagoras-twice. The arrow goes from one corner to the corner that is farthest away.

::: figure fig:vec-pythagoras-twice {fig=f1-08-pythagoras-twice width=0.85}
The length of an arrow in a box takes two right triangles. The first one lies on the floor. The second one stands on its long side.
:::

::: derivation der:vec-length (The length of an arrow) {lean="none: Lean defines the length of an arrow by this formula, so there is nothing left to prove"}
1. *On the floor.* The first two components make a right triangle. Its long side $s$ has $s^2 = a_1^2 + a_2^2$.
2. *Upright.* The side $s$ and the third component make a second right triangle, because the edge of the box stands at a right angle on the floor. Its long side is the arrow, and its length $a$ has $a^2 = s^2 + a_3^2$.

Put the first line into the second one:
$$ a = \sqrt{a_1^2 + a_2^2 + a_3^2}. $$ {#eq:vec-length}
:::

The signs of the components do not matter here, because the squares are never negative. For the O-H bond the length is
$$ \sqrt{(-\qty{0.7572}{})^2 + (-\qty{0.5865}{})^2 + 0^2} = \qty{0.958}{}, $$
in Å. That was the first half of what your friend said.

The components must stand at right angles to each other. The box of Pythagoras has no leaning edges. Keep this in mind for the crystal.

## A triangle that has no right angle {#sec:vec-cosines}

Now the angle. Two bonds start at the same atom. Join their ends, and you have a triangle. You know its three sides, because each is the length of an arrow. So how large is the angle?

::: derivation der:vec-cosines (The law of cosines) {lean="none: the argument is two right triangles in a drawing, and each step uses Pythagoras"}
Two sides $a$ and $b$ meet at the angle $\theta$. The third side is $d$. Drop a line from the end of $b$ onto the side $a$, at a right angle, as in @fig:vec-law-of-cosines.

1. This line has the length $b\sin\theta$. It meets the side $a$ at the distance $b\cos\theta$ from the corner.
2. The rest of the side $a$ is $a - b\cos\theta$.
3. The line and the rest make a right triangle with the long side $d$:
$$ d^2 = (a - b\cos\theta)^2 + (b\sin\theta)^2 = a^2 - 2ab\cos\theta + b^2\bigl(\cos^2\theta + \sin^2\theta\bigr). $$
4. The last bracket is 1, so
$$ d^2 = a^2 + b^2 - 2ab\cos\theta. $$ {#eq:vec-cosines}
:::

::: figure fig:vec-law-of-cosines {fig=f1-08-law-of-cosines width=0.75}
One line at a right angle cuts the triangle into two triangles that Pythagoras can use.
:::

For an angle of 90° the cosine is zero, and the theorem of Pythagoras is back. The last term says how much the angle changes it. A sharp angle makes the third side shorter, and a blunt angle makes it longer. When the angle is blunt, the foot of the line lies outside the side $a$. The cosine is negative then, and the same four steps hold.

You could stop here: three lengths, three square roots, then @eq:vec-cosines. But most of this work cancels.

## Three products and a sum {#sec:vec-dot}

Write the third side with components. It goes from the tip of $\mathbf{a}$ to the tip of $\mathbf{b}$, so it is the arrow $\mathbf{b} - \mathbf{a}$.

::: derivation der:vec-dot (The angle from the components) {lean="none: Lean defines the angle by this formula, so a proof would go in a circle"}
1. The square of the third side is
$$ d^2 = (b_1 - a_1)^2 + (b_2 - a_2)^2 + (b_3 - a_3)^2. $$
2. Multiply out and collect:
$$ d^2 = \underbrace{a_1^2 + a_2^2 + a_3^2}_{a^2} + \underbrace{b_1^2 + b_2^2 + b_3^2}_{b^2} - 2\,(a_1 b_1 + a_2 b_2 + a_3 b_3). $$
3. The law of cosines says that the same $d^2$ is $a^2 + b^2 - 2ab\cos\theta$. Compare the two lines. The squares are the same, so the rest must be the same too:
$$ a_1 b_1 + a_2 b_2 + a_3 b_3 = ab\cos\theta. $$ {#eq:vec-dot}
:::

On the left there are three products and a sum, with no root and no angle. On the right stands the angle. This number has a name.

::: definition def:vec-dot (Scalar product) {lean="none: a definition, with nothing to prove"}
The **scalar product** of two arrows $\mathbf{a}$ and $\mathbf{b}$ is the number
$$ \mathbf{a}\cdot\mathbf{b} = a_1 b_1 + a_2 b_2 + a_3 b_3. $$ {#eq:vec-dot-def}
It is equal to $ab\cos\theta$, where $\theta$ is the angle between the arrows when both start at the same point.
:::

It is also called the dot product, because of the dot. *Scalar* is the word for a plain number without a direction. Two arrows go in, and a number comes out. Its unit is the product of the two units, here $\text{Å}^2$. The scalar product of an arrow with itself is the square of its length, since the angle is zero and its cosine is 1.

::: example ex:vec-water (The angle of water from nine numbers)
The bonds are (−0.7572, −0.5865, 0) and (0.7572, −0.5865, 0), in Å.

1. *Multiply and add.* The three products are −0.5734, 0.3440 and 0. Their sum is −0.2294.
2. *The lengths.* Both bonds have the same length, and its square is $0.5734 + 0.3440 = 0.9173$.
3. *Divide.*
$$ \cos\theta = \frac{-\qty{0.2294}{}}{\qty{0.9173}{}} = -\qty{0.2500}{}, \qquad \theta = \qty{104.48}{}°. $$

*A test with other numbers.* The two H are 1.5144 Å apart. The law of cosines gives $1.5144^2 = 2 \times 0.9173 \times (1 - \cos\theta)$, so $\cos\theta = 1 - 2.2934/1.8347 = -0.2500$ again.
:::

This works for every bond angle in every list. A program can do the same three steps when you click on three atoms of a molecule on the screen.

## What the number means {#sec:vec-shadow}

Look at $ab\cos\theta$ once more. The part $b\cos\theta$ is the shadow of $\mathbf{b}$ on the line of $\mathbf{a}$, when the light falls at a right angle to $\mathbf{a}$. So the scalar product is the length of one arrow times the shadow of the other one, as in @fig:vec-dot-as-shadow.

::: figure fig:vec-dot-as-shadow {fig=f1-08-dot-as-shadow width=0.75}
The shadow of $\mathbf{b}$ on $\mathbf{a}$. Its length times the length of $\mathbf{a}$ is the scalar product, here $5 \times 3 = 15$. By components it is $5 \times 3 + 0 \times 2 = 15$ too.
:::

The sign tells you the most, and you see it before you divide. @fig:vec-sign-of-dot has the three cases. A plus means that the arrows go more or less the same way, and the angle is less than 90°. A minus means that they go more or less against each other. A zero means that they stand at a right angle. So you can test for a right angle with three products and a sum.

::: figure fig:vec-sign-of-dot {fig=f1-08-sign-of-dot width=1}
The same arrow $\mathbf{a}$ with three arrows $\mathbf{b}$. The shadow points forward, vanishes, or points back, and the scalar product is 6, 0 or −6.
:::

::: pitfall pit:vec-tails (Both arrows must start at the same atom)
You take the arrow from the first H to the O, because you read the list from top to bottom, and then the arrow from the O to the second H. The scalar product comes out as +0.2294, and the angle as 75.52°. The computation is right, but this is not the bond angle. It is what is missing to 180°.

An angle has a corner. Let both arrows start there: tip minus tail, with the *middle* atom as the tail in both. @fig:vec-tail-to-tail shows the two angles.
:::

::: figure fig:vec-tail-to-tail {fig=f1-08-tail-to-tail width=0.85}
Left: both arrows start at the O, and the angle between them is the bond angle. Right: one arrow comes in and the other one goes out. Shift the second one back to the same tail, and you see the 75.52°.
:::

## Four sticks {#sec:vec-four-sticks}

Take out the answer that you wrote before the first section. Four sticks go out from a ball, as far from each other as they can. Did you write 90°? Then perhaps you thought of methane as a cross with four arms, the way it is often written. On paper there is no more room. In space there is.

@fig:vec-tetrahedron shows methane inside a cube. The carbon is in the middle, and a hydrogen sits at every second corner. Put the zero into the carbon, and let the cube have an edge of 2, in any unit. Then the corners are places that you can write down without measuring anything.

::: figure fig:vec-tetrahedron {fig=f1-08-tetrahedron-in-cube width=0.8}
Methane in a cube. The four H sit at the corners where the product of the three coordinates is $+1$.
:::

::: derivation der:vec-methane (The angle of methane)
1. *The list.* The four hydrogen atoms are at
$$ (1, 1, 1), \quad (1, -1, -1), \quad (-1, 1, -1), \quad (-1, -1, 1). $$
The carbon is at zero, so these are also the arrows of the four bonds.
2. *The lengths.* Each one has the square $1 + 1 + 1 = 3$.
3. *The scalar product.* For the first two arrows it is $1 \times 1 + 1 \times (-1) + 1 \times (-1) = -1$. Try any other pair. You always get two times $-1$ and one time $+1$, so the sum is $-1$ for all six pairs.
4. *The angle.*
$$ \cos\theta = \frac{-1}{\sqrt3\,\sqrt3} = -\frac13, \qquad \theta = \qty{109.47}{}°. $$ {#eq:vec-methane}
:::

There is no measurement in these four steps. P1 found the same number with a triangle in the cube (@eq:sha-tetrahedron). Here you did not even need the triangle.

Now add the four arrows, as in @fig:vec-four-arrows. The first components are 1, 1, −1 and −1, and their sum is zero. The same holds for the second and the third components. So the four bonds pull evenly, and nothing is left over. This is why $\ce{CH4}$ and $\ce{CCl4}$ have no dipole moment.

::: figure fig:vec-four-arrows {fig=f1-08-four-arrows-zero width=0.9}
The four arrows of methane, tip to tail. The way goes along four of the diagonals of a cube and ends where it began.
:::

But is this the *best* arrangement? Perhaps somebody finds four directions where the smallest angle is 112°. We can show that nobody will.

::: derivation der:vec-best-four (No four directions do better)
Take any four arrows of the length 1, in any directions. Call their sum $\mathbf{r}$.

1. The square of the length of $\mathbf{r}$ is $\mathbf{r}\cdot\mathbf{r}$. Multiply out the sum of four times the sum of four. You get 16 scalar products.
2. Four of them are an arrow times itself, and each is 1. The other twelve are the six pairs, each counted twice, and each is the cosine of an angle.
3. A square cannot be negative, so
$$ 4 + 2\,(\cos\theta_{12} + \cos\theta_{13} + \cos\theta_{14} + \cos\theta_{23} + \cos\theta_{24} + \cos\theta_{34}) \ge 0. $$ {#eq:vec-best-four}
4. So the six cosines add up to $-2$ or more, and their mean is $-\frac13$ or more. Not all of them can lie below the mean. At least one is $-\frac13$ or larger, and its angle is 109.47° or smaller.

So in every arrangement at least one angle is 109.47° or smaller. In the cube all six are exactly 109.47°. No arrangement does better.
:::

::: lean der:vec-best-four
**A computer checked this.** Lean checked this for arrows of any length, and also for more or fewer than four of them. Among $n$ arrows from one point, with $n$ at least 2, some two make an angle whose cosine is $-\frac{1}{n-1}$ or more. For three arrows this angle is 120° or smaller, and for four it is 109.47° or smaller. If no angle is smaller than that, all of them are equal to it. Lean also checked the six pairs of @der:vec-methane. That the bonds of a molecule keep as far apart as they can is chemistry, and it is not a part of the proof.
:::

So the answer to the question about the four sticks is 109.5°. And in step 3 you see when the best case comes: the sum of the arrows must be zero. With six equal angles the line reads $4 + 12\cos\theta = 0$, and this gives $-\frac13$ for the third time.

What about 120°? Three sticks can have it, in one plane. For four sticks it is too much.

::: example ex:vec-methane (From the cube to the real molecule)
In real methane the C-H bond is 1.087 Å long, by measurement [@nistgeometry2022]. In the cube with the edge 2 a bond has the length $\sqrt3 = 1.732$. So the unit of the cube is $1.087/1.732 = 0.6276$, in Å, and the edge is $2 \times 0.6276 = 1.255$.

How far apart are two hydrogen atoms? The arrow from the first H to the second one is $(0, -2, -2)$ in units of the cube. Its length is $\sqrt8 \times 0.6276 = 1.775$, in Å. In water the two H are 1.514 Å apart.
:::

The angle came from the shape, without any measurement. The length had to be measured. In chemistry most lists of coordinates have both in them.

::: check chk:length-and-angle
1. How long is the arrow (1, −2, 2)?
2. What is the angle between (1, 1, 0) and (1, 0, 0)? And between (1, 1, 0) and (1, −1, 0)?
3. Find the angle at the first H in the triangle of water. Which two arrows do you take? What must the three angles of the triangle add up to?
4. Somebody puts four sticks into a ball at 90°, 90°, 90° and 90°, all in one plane, like methane on paper. Which six angles are there? Add up their cosines and compare with @eq:vec-best-four.
:::

An angle needs three atoms. Hydrogen peroxide, $\ce{H2O2}$, has four atoms in a chain. You can know all its bond lengths and both its angles, and you still cannot build it: the two ends can turn against each other. Something is missing from the list, and the next section finds it.
