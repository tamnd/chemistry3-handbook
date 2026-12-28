---
title: Stretch, bend, twist
---

Butane has 14 atoms, so its energy depends on 36 numbers. Nobody can draw a curve over 36 numbers. But a chemist does not look at 36 numbers. A chemist looks at bonds, angles between bonds, and bonds that turn. Can we give each of them its own small curve, and add up?

This is the plan of nearly every force field (@fig:spr-terms-butane). It is a plan and no law of nature. We test it on small molecules, one term at a time. In this section we take the first three terms, and the far pairs come in the next one.

::: figure fig:spr-terms-butane {fig=q2-09-terms-on-one-molecule width=1}
Four kinds of terms in one shape of butane: the stretch of a bond, the bend of an angle, the twist about a bond, and a pair of atoms that share no bond. The two hydrogen atoms of this pair are 232 pm apart. The shape is computed with GFN2-xTB.
:::

## A spring for a bond {#sec:spr-stretch}

Take ethane, hold its two carbon atoms at some distance, and let a program find the best places for the rest. Do this for many distances. The result is a curve with a valley at 152 pm (@fig:spr-spring-under).

::: figure fig:spr-spring-under {fig=q2-09-spring-under-the-curve width=1}
The energy of ethane against the length of its CC bond. Open circles: computed with GFN2-xTB. Line: the spring that fits best inside the red strip, within 6 pm of the lowest point.
:::

Every smooth valley is a parabola near its floor (@sec:apx-bond). So near the floor we write $k_r(r - r_0)^2$. Here $r_0$ is the length at rest, and $k_r$ says how stiff the bond is. The best fit has $r_0 = 152.3$ pm and $k_r = 0.131$ kJ/mol for each square picometre.

How good is it? At 158 pm you cannot see a difference. At 183 pm the spring says 123 kJ/mol, and the computed curve has 82. *The spring is a fit to the bottom of the valley, and the walls did not go into it.* We come back to this in Section 4.

An angle gets the same treatment. For the angle of the three carbon atoms in propane, the best fit has $\theta_0 = 111.8°$ and $k_\theta = 0.0935$ kJ/mol for each square degree.

@fig:spr-scale puts the three motions side by side, each with the same energy to spend. With 10 kJ/mol a bond gets 9 pm longer, and this is 6 % of its length. An angle opens by 10°. A twist goes 49°, most of the way to the top of its hill. So bonds are stiff, angles are softer, and twists are soft. *The shape of a molecule is mostly a matter of its twists.*

::: figure fig:spr-scale {fig=q2-09-stretch-bend-twist-scale width=1}
What 10 kJ/mol do. Left: the CC bond of ethane. Middle: the CCC angle of propane. Right: the twist of ethane. The constants were fitted to our own points from GFN2-xTB.
:::

::: remark rem:spr-half (Is there a half in front?)
Some programs write $k_r(r-r_0)^2$, and others $\tfrac12k_r(r-r_0)^2$. The first $k_r$ is half of the second one. If you copy a constant from one program into the other, all bonds get twice too stiff or too soft, and no program will complain. Look at the formula before you copy a number. In this chapter there is no half in front of the springs.
:::

In Go the two springs are two lines. The unit of $k_r$ is written in the comment, because a function cannot check it.

```go file=examples/Q2/field/field.go region=spring
// Stretch gives the energy of a bond with the length r. The spring rests at r0,
// and k is in kJ/(mol pm²).
func Stretch(r, r0, k float64) float64 {
    return k * (r - r0) * (r - r0)
}

// Bend gives the energy of an angle. k is in kJ/(mol degree²).
func Bend(angle, angle0, k float64) float64 {
    return k * (angle - angle0) * (angle - angle0)
}
```

The whole program is in the folder `examples/Q2/field` of the repository of this book. You do not need it to go on. All numbers of this section can be done with a pocket calculator.

## Three cosines for a twist {#sec:spr-twist}

A spring will not do for a twist. If you turn an end of butane through 360°, you are back at the start, and the energy must be the same as before. So the curve must repeat. The simplest curves that repeat are cosines.

One cosine with one hill in a full turn, one with two hills, one with three: each gets a height $V_1$, $V_2$ or $V_3$. We write $\varphi$ for the angle between the two ends, as in O1. It is 180° in the anti shape.

$$ E_\mathrm{twist} = \tfrac12V_1(1+\cos\varphi) + \tfrac12V_2(1-\cos2\varphi) + \tfrac12V_3(1+\cos3\varphi). $$ {#eq:spr-twist}

The signs are chosen so that each part is zero at 180° (@fig:spr-three-cosines). The factor ½ makes each $V$ the full height of its hills.

::: figure fig:spr-three-cosines {fig=q2-09-twist-from-three-cosines width=1}
The three parts of @eq:spr-twist and their sum. The heights are those that we find for butane in this section.
:::

Can three heights follow the curve of a real molecule? Let us take butane and the program GFN2-xTB. You can do the fit with a pencil.

::: example ex:spr-butane-by-terms (Three heights from three points)
GFN2-xTB gives these energies above the anti shape: 20.69 kJ/mol at 0°, 2.87 at 60° and 10.74 at 120°. Which three heights fit?

*Put in the angles.* At 0° the cosines are 1, 1 and 1. The second part vanishes, and the two others are full. At 60° they are ½, −½ and −1. At 120° they are −½, −½ and 1. So
<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
$$ V_1 + V_3 = \qty{20.69}{}, \qquad \tfrac34V_1 + \tfrac34V_2 = \qty{2.87}{}, \qquad \tfrac14V_1 + \tfrac34V_2 + V_3 = \qty{10.74}{} . $$

<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
*Solve.* The second line gives $V_2 = 3.83 - V_1$, and the first gives $V_3 = 20.69 - V_1$. Put both into the third line: $\tfrac14V_1 + 2.87 - \tfrac34V_1 + 20.69 - V_1 = 10.74$. So $1.5\,V_1 = 12.82$, and
<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
$$ V_1 = \qty{8.55}{}, \qquad V_2 = \qty{-4.72}{}, \qquad V_3 = \qty{12.14}{} \text{ kJ/mol}. $$

*Look back.* Three numbers always go through three points, so this is no test. Try an angle that we did not use. At 90° the cosines are 0, −1 and 0, and @eq:spr-twist gives $4.27 - 4.72 + 6.07 = 5.62$ kJ/mol. The program has 5.41. The error is 0.2 kJ/mol, and we did not put this point in.
:::

A computer takes all seven points from 0° to 180° in steps of 30°, with the same weight. Then the heights are 8.21, −4.72 and 12.17 kJ/mol, and the root of the mean square of the errors is 0.26 kJ/mol (@fig:spr-fit). With points at other angles you get other last digits. So a report must say which points went in.

::: figure fig:spr-fit {fig=q2-09-fit-the-twist width=1 interactive=fit-the-twist}
Seven points for butane, computed with GFN2-xTB, and the best three cosines through them. On the web page you set the three heights yourself and look at the rest.
:::

```go file=examples/Q2/field/field.go region=twist
// Twist gives the energy of a turn about a bond. V has the three heights in kJ/mol.
// The turn is 180 degrees when the two ends point away from each other.
func Twist(angle float64, V [3]float64) float64 {
    a := angle * math.Pi / 180
    return V[0]/2*(1+math.Cos(a)) +
        V[1]/2*(1-math.Cos(2*a)) +
        V[2]/2*(1+math.Cos(3*a))
}
```

The listing is @eq:spr-twist, word for word. The first line changes degrees into the unit that `math.Cos` needs. Forget it, and you get a curve that looks fine and has its hills at wrong places.

## The whole sum {#sec:spr-sum}

::: law law:spr-terms (The energy of a force field) {lean="none: a chosen form, and no statement that follows from another one"}
For one mole of a molecule,
<!-- chb:allow U004 the argument of the cosine ends before the bracket -->
$$ E = \sum_\text{bonds}k_r(r-r_0)^2 + \sum_\text{angles}k_\theta(\theta-\theta_0)^2 + \sum_\text{twists}\sum_{n=1}^{3}\tfrac12V_n(1\pm\cos n\varphi) + N_\mathrm{A}\sum_{i<j}u_{ij}. $$ {#eq:spr-terms}
The last sum goes over the pairs of atoms that are not near neighbours in the molecule. Section 3 says what $u_{ij}$ is and which pairs count. Each kind of bond, angle and twist has its own constants.
:::

This is the smallest form that is in use. MMFF94 has seven sums [@tosco2014]. The first four are of the same kinds as ours, some of them with more terms in the formula. One more couples the stretch of a bond with the bend beside it, one keeps flat atoms flat, and the last one is for charges.

## A term is not a thing {#sec:spr-left}

There is a trap in @eq:spr-terms. In @ex:spr-butane-by-terms we gave the *whole* curve of butane to the three cosines. But when butane turns, its end groups come near each other. The far pairs push, and the angles open. These terms have an energy already. If we add the full three cosines, we count the same push twice.

So the makers of a force field go another way. They first add up all other terms at each angle. Then they ask what is missing, and only this rest is given to the cosines (@fig:spr-left).

::: figure fig:spr-left {fig=q2-09-what-is-left-for-the-twist width=1}
Butane. Open circles: the whole curve by GFN2-xTB. Squares: the springs and far pairs of MMFF94. The red line is the difference, which a twist term would have to supply.
:::

The rest is another curve, with other heights. At 60° it is even below zero. *So the constant of a twist belongs to its force field. It is not a property of the bond.* Take the twist of one force field and the pairs of another, and you have a sum that nobody has tested.

::: example ex:spr-read-terms (Butane, term by term)
Here is the sum of MMFF94 for butane, always minus the value of the anti shape, in kJ/mol.

| angle | stretch | bend | coupling | twist | far pairs | sum |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0° | 0.4 | 9.8 | 0.4 | 6.9 | 4.2 | 21.8 |
| 60° | 0.1 | 3.1 | 0.2 | −0.3 | 0.4 | 3.5 |
| 120° | 0.3 | 1.1 | 0.1 | 12.0 | 3.1 | 16.6 |

Table: Three shapes of butane by MMFF94, with the parts of the sum.

What pays for each shape? At 120° it is the twist. At 0° the largest part is the *bend*. The two ends are in each other's way, so the molecule opens its angles, and this costs 9.8 kJ/mol. The push that remains is only 4.2 (@fig:spr-by-terms).

*Look back.* Does this mean that the hill at 0° *is* a bend? No. Another force field with other constants can share the same hill in another way. The sum can be compared with a measurement. A part cannot.
:::

::: figure fig:spr-by-terms {fig=q2-09-energy-by-terms width=1}
The same numbers as piled bars, computed with MMFF94. At 60° the twist is a little below zero.
:::

::: check chk:spr-which-term
1. @fig:spr-check-term has three molecules in unusual shapes. Which term of @eq:spr-terms is high in each of them?
2. The heights of a twist are $V_1 = V_2 = 0$ and $V_3 = 12$ kJ/mol. Where are the valleys, and how high is the way from one to the next?
3. A friend fits $V_1$, $V_2$ and $V_3$ to the curve of butane and adds them to a force field that has far pairs already. What will be wrong?
:::

::: figure fig:spr-check-term {fig=q2-09-check-which-term width=1}
Three molecules, drawn. A is ethane, B is propane and C is butane.
:::
