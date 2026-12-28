---
title: A Cone Round a Phosphine
---

The first handle has a number now. For the second one we need a way to say how much room a phosphine takes. In cubic centimetres? That would be of little use. The metal does not care how large a neighbour is far outside. It matters how much of the space *round the metal* is covered. So stand on the metal and look out.

## Stand on the metal and look {#sec:tol-look}

From the metal you see a phosphine as you see a parasol above you. It covers a round piece of the sky. A lamp at the place of the metal would throw a cone of shadow, and the edge of this cone is a good measure.

::: figure fig:tol-cone {fig=i3-06-cone-in-space width=1 interactive=cone-in-space}
Two phosphines with their cones. The tip is always the metal. Left three methyl groups and 118°, right three benzene rings and 145°. The second cone is so wide that it is nearly a flat plate. Pictures ideal, not measured.
:::

::: definition def:tol-cone-angle (Cone angle) {lean="none: a definition, with nothing to prove"}
Put the tip of a cone at the metal, 228 pm from the phosphorus atom, and its axis along the bond. Open the cone until it just touches the outermost atoms of the phosphine. The whole angle at the tip is the **cone angle** $\theta$.
:::

Why 228 pm? This is a typical distance from nickel to phosphorus, and it was fixed so that everybody measures the same thing. Real distances are shorter or longer. In the crystals of this chapter they go from 222 to 242 pm. Closer to the metal a phosphine covers more, as a parasol does when you pull it down.

::: figure fig:tol-how-measured {fig=i3-06-how-the-angle-is-measured width=1}
How the angle is measured, in a slice through the metal, the phosphorus atom and one methyl group. Go along the four steps with a finger. Pictures ideal, not measured.
:::

Tolman did not compute it. He had models of the molecules, with balls for atoms, and a ruler for angles. He turned the groups until the cone was as small as possible, and read the angle [@jovercirera2019]. It is worth knowing this, and in a moment you will see why.

The values that we need:

| Phosphine | θ | Phosphine | θ |
| --- | ---: | --- | ---: |
| $\ce{PH3}$ | 87° | $\ce{P(C6H5)3}$ | 145° |
| $\ce{PF3}$ | 104° | $\ce{P(CH(CH3)2)3}$ | 160° |
| $\ce{P(OCH3)3}$ | 107° | $\ce{P(C6H11)3}$ | 170° |
| $\ce{P(CH3)3}$ | 118° | $\ce{P(C(CH3)3)3}$ | 182° |
| $\ce{P(C2H5)3}$ | 132° | $\ce{P(C6H4CH3)3}$, methyl beside phosphorus | 194° |

Table: Cone angles after Tolman, as printed in [@jovercirera2019]. For the one with three rings $\ce{C6H11}$ you will also find 179° [@wikipedialigandconeangle2026].

Two of them are larger than 180°. A cone with more than 180° is no longer a cone that you can roll from paper. It is a bell that comes down round the metal on all sides.

## Three different groups {#sec:tol-mixed}

If the three groups are not the same, each has its own half angle, and no round cone fits. The rule is simple: take the mean of the three.

::: figure fig:tol-mixed {fig=i3-06-mixed-cone width=1}
Three half angles, one methyl group and two benzene rings. Their mean is half of the new cone.
:::

$$\theta = \frac{2}{3}\left(\frac{\theta_1}{2} + \frac{\theta_2}{2} + \frac{\theta_3}{2}\right)$$ {#eq:tol-mixed-groups}

Here $\theta_1$ is the angle of the phosphine that has the first group three times, and so on. The two and the halves cancel. The formula says no more than "the mean of the three angles". It is written in this way because the half angle is what you measure for one group.

::: example ex:tol-mixed-cone (One methyl, two benzene rings)
*The question.* What is the cone angle of $\ce{P(CH3)(C6H5)2}$?

*The way.* Half angles: methyl $118/2 = 59$, benzene ring $145/2 = 72.5$, twice. The mean is $(59 + 72.5 + 72.5)/3 = 68$.

*The answer.* $2 \times 68 = 136°$. Tolman's table has 136° [@jovercirera2019].

*What it means.* Again the groups add up, as they did for the parameter. Two short lists, one for each handle, and you can foretell both numbers for each mixture of the groups in them.
:::

## A share of the sky {#sec:tol-share}

145° sounds like a lot. How much of the sky round the metal is that? Three such cones have 435° together, but angles of this kind do not add up to a full turn. We need the *area* that a cone cuts out of a sphere.

::: derivation der:tol-share (The part of a sphere inside a cone) {lean="none: an area that is found with one integral"}
Draw a sphere with the radius $R$ round the metal. Cut the cap inside the cone into thin rings. A ring at the angle $\varphi$ from the axis has the radius $R\sin\varphi$, so its length is $2\pi R\sin\varphi$. Its width is $R\,\mathrm{d}\varphi$. Add all rings from the axis to the edge, $\theta/2$:

$$\int_0^{\theta/2} 2\pi R^2 \sin\varphi\,\mathrm{d}\varphi = 2\pi R^2\left(1 - \cos\frac{\theta}{2}\right)$$

The whole sphere has $4\pi R^2$. Divide, and $R$ drops out:

$$\text{share} = \frac{1 - \cos(\theta/2)}{2}$$ {#eq:tol-share-of-a-sphere}

Test it. For $\theta = 0$ the share is 0. For 180° the cone is a flat plane, and the share is one half. For 360° it is 1. All three are right.
:::

::: example ex:tol-share (Two shares)
*The question.* How much of the sphere do $\ce{PPh3}$ and $\ce{P(C(CH3)3)3}$ cover?

*The way.* For 145°: $\cos 72.5° = 0.3007$, and $(1 - 0.3007)/2 = 0.350$. For 182°: $\cos 91° = -0.0175$, and $(1 + 0.0175)/2 = 0.509$.

*The answer.* 35 percent and 51 percent.

*What it means.* One single phosphine of the second kind takes half of the space round a metal. Two of them take all of it.
:::

::: figure fig:tol-share {fig=i3-06-share-of-the-sphere width=1}
The covered part of the sphere against the cone angle. The curve is steep in the middle: ten degrees more cost about 4 percent of the sphere there.
:::

## Three that should not fit {#sec:tol-mesh}

Now you can foretell. How many $\ce{PPh3}$ find room on one metal?

::: example ex:tol-three-that-should-not-fit (More than the whole)
*The question.* Three $\ce{PPh3}$ and one chlorine atom on iridium: does this fit?

*The way.* $3 \times 35 = 105$ percent. This is more than the whole sphere, and the chlorine has nothing yet.

*The answer from the cones.* No.

*The answer from the crystal.* Yes. $\ce{IrCl(PPh3)3}$ has been measured. All three phosphines sit on the metal, at 222 to 232 pm, and the chlorine too [@cod4102955].

*What it means.* When a forecast fails, do not throw the model away at once. Look for the sentence in it that is false.
:::

::: figure fig:tol-mesh {fig=i3-06-cones-that-mesh width=1}
The complex that should not exist, from its crystal. Each phosphine has its own tone. Follow the benzene rings where two phosphines meet.
:::

The false sentence is "a phosphine is a cone". A cone is what you get when you turn the phosphine so fast that its groups sweep over the whole circle. At rest it has three blades with gaps between them, and the blades of one stand in the gaps of the next.

::: figure fig:tol-gear {fig=i3-06-cone-or-gear width=1}
The same two neighbours at the same distance, seen from outside. As round cones they overlap. As wheels with three blades they mesh.
:::

You can see it in the crystal in another way. We computed the cone of each of the three phosphines from the places of the atoms. They are 156, 145 and 150°. The same phosphine, on the same metal, in one molecule: three cones. The groups turn and bend as the neighbours ask them to. In the crystal of the free phosphine it would be 148°.

So keep the cone, and know its limits. It compares phosphines with each other well. It does not count to the last percent.

::: remark rem:tol-computed-cones (What the models in the hand missed)
In 2019 two chemists computed the cones again, with the groups placed as they stand on a metal. Small phosphines whose arms cannot bend, such as $\ce{PF3}$ and $\ce{P(CH3)3}$, stayed near their old angle. Most of the others came out wider: $\ce{P(C6H5)3}$ has 152 to 168° and not 145°, and $\ce{P(C2H5)3}$ has 158 to 169° and not 132°. The phosphites moved most. For $\ce{P(OCH3)3}$ they found 153 to 169° and not 107° [@jovercirera2019]. With the model in the hand the three arms had been folded back as far as they go, because the smallest cone was wanted. On a real metal they do not fold back like that. In the problems you will see a measurement that had shown this long before (@exr:tol-two-that-stand-off).
:::

::: figure fig:tol-check-cone {fig=i3-06-check-compute-a-cone width=1}
For the check: three phosphines with mixed groups, and the angles of the pure ones.
:::

::: check chk:tol-compute-a-cone
1. Compute the cone angles of A, B and C in @fig:tol-check-cone.
2. Tolman's table has 136° for A, 157° for B and 122° for C. For which one does the rule miss, and by how much?
3. What share of the sphere does B cover?
:::
