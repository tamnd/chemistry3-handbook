---
title: How Strong
---

Why is the band of carbon monoxide stronger than the band of hydrogen chloride, although its dipole is ten times smaller [@nelson1967]? Chapter 2 gave the answer in words: the dipole must *change*. Now we put a number on it. Then a strange thing about carbon monoxide comes to light.

## The slope {#sec:shk-slope}

Draw the dipole of a molecule against the length of its bond. The atoms swing by a few picometres only. On this short way the curve is nearly a straight line, and a straight line has a slope.

::: definition def:shk-dipole-slope (Dipole slope) {lean="none: a definition"}
The **dipole slope** $\mu'$ of a bond is the change of its dipole for a small change of its length, at the lowest point of the valley:
$$ \mu' = \left(\frac{\mathrm d\mu}{\mathrm dR}\right)_{R_\mathrm e}. $$
Its unit in this chapter is debye per picometre, D/pm.
:::

What does the integral of Chapter 2 make of it? The dipole is $\mu_0 + \mu'(R - R_\mathrm e)$. The first part is a fixed number, and it gives zero between two different states. In the second part stands the way from $v = 0$ to $v = 1$ of the length itself. For a perfect spring this integral has a simple value: it is the spread $\Delta R$ of the lowest state. (Put $q = (R - R_\mathrm e)/(\sqrt2\,\Delta R)$ into @eq:jmp-spring, with $v = 0$.) So
$$ \mu_{10} = \mu'\,\Delta R. $$ {#eq:shk-slope}

In words: *the transition dipole is the slope times the swing*. Both factors are easy to picture. How far do the atoms go, and how much does the dipole change on this way?

::: example ex:shk-slope (The slopes of two gases)
*From the area to the transition dipole.* The areas of the bands gave 0.0723 D for $\ce{HCl}$ and 0.1076 D for $\ce{CO}$ (@sec:jmp-area).

*Divide by the swing.* For $\ce{HCl}$ this is $0.0723/7.7 = 0.0094$ D/pm. For $\ce{CO}$ it is $0.1076/3.39 = 0.032$ D/pm.

*Look back.* The dipole of $\ce{CO}$ changes more than three times as fast. Its atoms swing less than half as far, and still its transition dipole is larger. With the square in the area, and with the factor for the colour, its band comes out 1.6 times as strong.
:::

What does 0.0094 D/pm mean for the charges? If you carry one elementary charge over 1 pm, you make a dipole of 0.048 D. So in $\ce{HCl}$ it is as if the hydrogen carried 0.20 of a charge with it when it moves. This is close to the charge that the dipole at rest needs, 0.18. The picture of a stiff plus end and a stiff minus end is not bad here. In $\ce{CO}$ the same sum gives 0.66 of a charge, and at rest it has 0.02. The picture fails. When this bond gets longer, a cloud of electrons moves from one end to the other.

## Which way? {#sec:shk-which-way}

The area of a band has the *square* of the slope in it. So it does not say whether the dipole grows or shrinks when the bond gets longer. To find out, one has to measure the dipole of the molecule in $v = 0$ and again in $v = 1$, where the bond is a little longer on the average.

The lists of ExoMol contain this answer. The lines of a turning molecule are the stronger, the larger its dipole is. The lists have such lines for molecules in $v = 0$, in $v = 1$ and higher up, and we took the dipole of each state from them [@exomolco; @exomolhcl]:

| State | Mean length of HCl, pm | Dipole of HCl, D | Mean length of CO, pm | Dipole of CO, D |
| ------ | ------------ | ------------ | ------------ | ------------ |
| $v = 0$ | 129.0 | 1.109 | 113.2 | 0.110 |
| $v = 1$ | 132.0 | 1.139 | 114.0 | 0.085 |
| $v = 2$ | 135.0 | 1.168 | 114.8 | 0.059 |
| $v = 3$ | 138.0 | 1.196 | 115.6 | 0.033 |

(The mean lengths are computed from the curve of @sec:shk-morse.) The dipole of hydrogen chloride grows with the length. The dipole of carbon monoxide *shrinks*. A calculation from nothing but the electrons gives 0.108, 0.083, 0.057 and 0.030 D for its four states [@koput2024]. For carbon monoxide the direction of the dipole is known, too, and it surprises most people. The *carbon* is the negative end, although oxygen is the atom that holds electrons more tightly (@sec:lew-formal-not-real). Follow the straight line, and the dipole is zero when the bond is about 3 % longer than at rest. Beyond this length the oxygen is the negative end.

::: figure fig:shk-dipole-length {fig=p5-04-dipole-against-length width=1}
The dipole of the two molecules near their rest length. Points: the four shaking states, from the lists of ExoMol, at their mean lengths. Lines: straight, with the slopes that the areas of the bands give. The arrows point from the negative to the positive end.
:::

Look at @fig:shk-dipole-length. The lines do not come from the points. They come from the *areas* of the shaking bands, and the points come from the lines of turning molecules. Two different measurements agree about the size of the slope. Only the points know its sign.

So the small dipole of carbon monoxide is an accident. Two large effects nearly cancel at the length where the bond happens to be. A small stretch disturbs the balance, and this is why the slope is large.

## A dipole is not a slope {#sec:shk-not-a-slope}

@fig:shk-slope-strength puts four cases side by side. The first two have the same dipole at rest and different slopes, and only the slope decides about the band. The third has a slope and no dipole. A single bond of two atoms cannot do this for symmetry, but one dance of carbon dioxide does (@sec:jmp-shake-it). The fourth is nitrogen. Both ends are the same at each length, so the dipole is zero everywhere, and a line that is zero everywhere has no slope.

::: figure fig:shk-slope-strength {fig=p5-04-slope-is-the-strength width=1}
Four curves of a dipole against the length, and the band that each one gives. The height of the band goes with the square of the slope. Drawn, and not measured.
:::

::: check chk:shk-strong-or-weak
@fig:shk-check-strong shows the dipole of three invented molecules against the length. They have the same masses and the same spring.

1. Order the three shaking bands from strong to weak.
2. By which factor do the strongest and the weakest differ?
3. Which molecule has the strongest lines in the microwaves, where molecules turn?
:::

::: figure fig:shk-check-strong {fig=p5-04-check-strong-or-weak width=0.9}
For the question. Three invented molecules.
:::

## What chemists make of it {#sec:shk-polar-bonds}

A rule of thumb follows, and it is only a rule of thumb. Bonds between atoms that differ much, such as C=O and O-H, often have a large slope, because a charge moves along with the atoms. Bonds between two carbon atoms often have a small one. So one C=O in a molecule with forty bonds can make the strongest band of the whole spectrum. Section 5 comes back to it.

The rule can deceive. $\ce{HCl}$ is a molecule with a polar bond and a modest band. To know the slope, one must measure it or compute the cloud. No table of electronegativity contains it.
