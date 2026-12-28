---
title: Shape is a material too
---

So far each pole was full and round. Why, in fact? Nobody asked for it. We have seen that the middle of a bent pole does almost nothing (@sec:idx-where). It is only along for the ride, and it has its full weight. *What if we leave it out?*

## A pole without its middle {#sec:idx-tube}

Take away the inner part, and you have a tube. For a tube with the outer radius $r$ and the inner radius $q$ the second moment of area is the one of the full circle, minus the one of the hole:

$$
I = \frac{\pi}{4}\left(r^4 - q^4\right)
$$ {#eq:idx-tube}

The tube has lost something, so with the *same* outer radius it is less stiff than the full rod. But it is a bargain. A hole of 0.9 of the radius takes away 81 percent of the mass and only 66 percent of the stiffness. Now make the tube a little wider, and the lost stiffness is back.

::: figure fig:idx-rod-and-tube {fig=m3-05-rod-and-tube width=1}
Two sections of the same aluminium alloy, both drawn 32 times larger. As poles of 0.50 m they are equally stiff.
:::

::: example ex:idx-tube (The bet with a tube)
*The pole of aluminium alloy has a diameter of 9.39 mm and 93.8 g. Replace it by a tube whose wall is a tenth of the outer radius thick. How wide is the tube, how heavy is it, and what is the stress at its skin?*

*What you know.* The job is the same and the material is the same. So $I$ must be the same.

*Plan.* Write $q = 0.9\,r$, and compare $I$ and the area with those of the full rod.

*Do.* $I = \dfrac{\pi r^4}{4}(1 - 0.9^4) = 0.344 \cdot \dfrac{\pi r^4}{4}$. For the same $I$ the radius must grow by the factor $0.344^{-1/4} = 1.306$. The tube is 12.3 mm wide, and its wall has 0.61 mm.

The area is $1.306^2 \times (1 - 0.9^2) = 0.324$ of the area of the rod. So the mass is $0.324 \times 93.8 = 30.4$ g.

For the stress, put $F = 48EI\delta/L^3$ into $\sigma = FLr/(4I)$. The second moment goes out, and what stays is

$$
\sigma = \frac{12\,E\,\delta\,r}{L^2}.
$$ {#eq:idx-skin-bend}

It grows with the radius only. So it is $1.306 \times 154 = 201$ MPa. The alloy bears 248 MPa.

*Look back.* Less than a third of the mass, and it is lighter than the full pole of carbon fibre in resin with its 34 g. The stress has moved closer to its limit, and that is the price.
:::

So a change of the *shape* has done as much as the change from aluminium to fibres of carbon. That is why we call the shape a material too. On the map you can treat it like one: a tube of aluminium does the work of a solid with a smaller density.

Bones, stalks of grass, bicycle frames and masts are hollow. Can you say it in one sentence for each of them? *It is bent, and the middle would only be weight.* For the rope of a lift it would be nonsense. In a pull each thread does the same work, and the middle is worth as much as the skin.

## How far can you go? {#sec:idx-wall}

If a wall of a tenth is good, a wall of a hundredth must be wonderful. By @eq:idx-tube it is. The mass goes on falling as the tube gets wider and thinner. You have a thing in your kitchen that shows where it ends: an empty drink can. It is a wide tube with a thin wall, and two fingers push it in.

::: figure fig:idx-wall {fig=m3-05-wall-that-folds width=1}
Two bent tubes. On the upper side the wall is pressed along its length. When it is too thin, it folds in.
:::

The wall of a bent tube is itself a plate, and on the upper side it is pressed. A thin plate that is pressed does not get shorter like a good block. It steps aside. One dent, and the section there is flat, the middle has the skin in it, and the stiffness is gone. It happens at once, and often without a warning.

Our formulas know nothing of it, because they take the section for granted. So we give no rule for the thinnest wall here. We only keep the third limit in mind: *stiff enough, strong enough, and no fold in the wall.*

## A fold {#sec:idx-fold}

A sheet of office paper cannot carry itself across an opening of 20 cm. It hangs down like a cloth. Fold it into waves, and it stands like a board. You have added nothing. What has happened?

::: example ex:idx-fold (Ten thousand times)
*A strip of paper is $b = 100$ mm wide and $t = 0.1$ mm thick. It is folded into waves of the height $h = 10$ mm. By which factor does it get stiffer when it is bent along the folds?*

*What you know.* The flat strip has $I = bt^3/12$. In the waves the same paper lies at all heights between $-h/2$ and $+h/2$, equally shared out.

*Plan.* Each piece of the area counts with the square of its distance from the middle. The mean of the square, for heights from $-h/2$ to $+h/2$, is $h^2/12$. Multiply by the area of the paper.

*Do.*

$$I_\text{flat} = \frac{100 \times \qty{0.1}{}^3}{12} = \qty{0.0083}{mm^4}, \qquad I_\text{waves} = (100 \times \qty{0.1}{})\,\frac{10^2}{12} = \qty{83}{mm^4}$$

The factor is $(h/t)^2 = (10/0.1)^2 = 10{,}000$.

*Look back.* The mass is the same, to the last fibre. We put the thickness of the paper as 0.1 mm, and we took each wave as a straight line up and a straight line down. So the ten thousand is a model. The size of it is right: not two times, and not ten times.
:::

::: figure fig:idx-fold {fig=m3-05-fold-of-paper width=1}
The factor against the height of the waves. The line has the slope 2.
:::

The waves in a cardboard box, a sheet of roofing and a leaf of a palm all use it. And you can feel the factor with your own hands, in @lab:idx-folded-bridge.

## Holes on purpose {#sec:idx-foam}

A tube has one large hole. A foam has millions of small ones. What does this do to a solid on the map?

Look at one cell of a foam as a small frame of thin beams. When you press the foam, the beams do not get shorter. They *bend*, because that is so much easier. And we know what thickness does to a thing that bends.

::: derivation der:idx-foam (How the modulus of a foam falls) {lean="none: a scaling argument, with factors left out on purpose"}
The beams have the length $l$ and the thickness $t$, and $t$ is small against $l$.

*Density.* A cell has the volume $l^3$, and its beams have a volume of about $t^2 l$. So the foam has the share $(t/l)^2$ of the density of the solid.

*Modulus.* A beam has $I \propto t^4$, so its stiffness is $S \propto E_\text{solid}\,t^4/l^3$. The force on one cell is the stress times $l^2$, and the strain is the bending divided by $l$. So the modulus of the foam is $S/l \propto E_\text{solid}\,(t/l)^4$.

*Together.*

$$
\frac{E_\text{foam}}{E_\text{solid}} \approx \left(\frac{\rho_\text{foam}}{\rho_\text{solid}}\right)^2
$$ {#eq:idx-foam}
:::

With each pore more, a foam goes down and to the left on the map, along a line of the slope 2 (@fig:idx-foam-map).

::: figure fig:idx-foam-map {fig=m3-05-foam-goes-down-and-left width=1}
Two foams of polystyrene, F1 and F2, and one of aluminium, F3 [@wikipediaspecificmodulus2026]. The lines are the model.
:::

How good is it? For the denser foam of polystyrene the model says 0.0068 GPa, and 0.0052 was measured. For the lighter one it says 0.0008, and 0.0014 was measured. For a rough argument over a factor of sixty in the density this is a good result. But do not trust it too far. For the foam of aluminium the model says 0.43 GPa, and the measured value is 0.10. The model is four times too high. The same table has two more foams of polystyrene, of another make, called extruded. At 0.029 and 0.048 g/cm³ they have 0.0138 and 0.0255 GPa, and here the model is too low, by factors of 5.6 and 3.8. So the density does not say everything about a foam. We do not know the reasons for these three cases.

Now think about the slope. It is 2, and that is the slope of the pole. So in the model a foam makes *no* better pole than the solid that it is made of: it slides along the guide line. (A foam that is stiffer than the model does better than that.) But for a plate the line has the slope 3, and there the foam wins. For the light foam of polystyrene $M_3$ is 6.9, and for the solid 1.4. A wide, thick, light board is what a foam is good for. Wood is a foam that has grown, with its cells in long rows, and along the rows it keeps far more of its stiffness.

::: check chk:idx-mass
::: figure fig:idx-check-mass {fig=m3-05-check-same-mass width=1}
Three sections with the same area, all made of one material. The load comes from above.
:::

1. Put the three sections in @fig:idx-check-mass in order, from the stiffest to the least stiff.
2. What do you do with C to make it the stiffest of all, without cutting or adding anything? And what can then go wrong?
3. Somebody says: "A tube is weaker than a rod, because something is missing." With which two words more is the sentence right?
:::
