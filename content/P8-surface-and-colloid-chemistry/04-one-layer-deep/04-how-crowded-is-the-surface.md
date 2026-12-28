---
title: How crowded is the surface?
---

Stir a soap into water. Some of its molecules stay inside, and some go to the top. You can weigh how much you put in. You cannot take the top off and weigh it. And yet the number of molecules up there can be found, and all that it takes is a row of tensions.

## A crowd at the top {#sec:lyr-a-crowd-at-the-top}

::: figure fig:lyr-crowd-at-the-top {fig=p8-04-crowd-at-the-top width=0.95}
A dilute solution of a soap from the side. Inside, the molecules swim far apart. At the top they stand side by side with their tails in the air. The crowd is at rest as a whole, but its members change places with those inside. Drawn by hand.
:::

Inside the water a tail costs something. The water around it has to give up some of its freedom (@def:wat-hydrophobic-effect). At the surface the tail is out of the water, and this cost is gone. So a molecule of soap that comes to the top by chance is not quick to leave. The top fills. It fills until a new molecule finds it equally good inside and above. Then the chemical potential is the same in both places.

::: definition def:lyr-surface-excess (Surface excess) {lean="none: a definition of a measured quantity"}
Cut a column out of the solution, from the surface down. Compare it with a column that holds as much water but has no surface. The **surface excess** $\Gamma$ of a dissolved substance is the amount that the first column has more than the second, divided by the area of its top. Its unit is mol/m². It can be negative.
:::

::: figure fig:lyr-excess-counted {fig=p8-04-excess-counted width=0.95}
Two columns with the same amount of water. The left one ends at the surface, and the right one is cut out of the inside. Left there are nine molecules of soap, right there are three. The excess is six.
:::

When the substance sits only in one full layer, $\Gamma$ is the crowd itself, and the area for each molecule is $a = 1/(\Gamma N_\mathrm{A})$. But the definition does not need a layer. It counts, and it does not ask how the molecules stand.

## The slope tells the number {#sec:lyr-the-slope-tells}

In the 1870s Josiah Willard Gibbs found that the excess is hidden in the slope of the tension. You need no picture of molecules for it. You need two ways to write down one energy.

::: theorem thm:lyr-gibbs (The equation of Gibbs for a surface) {lean="none: thermodynamics of a surface at constant temperature"}
At constant temperature the tension of a dilute solution changes with the concentration $c$ of the dissolved substance as
$$ \Gamma = -\frac{1}{mRT}\,\frac{\mathrm{d}\gamma}{\mathrm{d}\ln c}. $$ {#eq:lyr-gibbs}
For a substance that stays in one piece, $m=1$. For a salt that falls into two ions, with no other salt in the water, $m=2$.
:::

::: proof
Let the surface have the area $A$, and let it hold the excess $n=\Gamma A$ of the substance with the chemical potential $\mu$. The surface then has the Gibbs energy $G = \gamma A + \mu n$: a price for the area and a price for the molecules on it.

Now let a little more of the same surface be made, at the same $\gamma$ and $\mu$. This costs $\mathrm{d}G = \gamma\,\mathrm{d}A + \mu\,\mathrm{d}n$. But the rule for a product, used on the first formula, gives in general
$$ \mathrm{d}G = \gamma\,\mathrm{d}A + A\,\mathrm{d}\gamma + \mu\,\mathrm{d}n + n\,\mathrm{d}\mu. $$
Both are right for every small step. So the two terms that are left over must cancel, $A\,\mathrm{d}\gamma + n\,\mathrm{d}\mu = 0$, and
$$ \mathrm{d}\gamma = -\Gamma\,\mathrm{d}\mu. $$ {#eq:lyr-gibbs-mu}
In a dilute solution $\mathrm{d}\mu = RT\,\mathrm{d}\ln c$ (@eq:mix-ideal-mu). This is the case $m=1$.

A salt puts two ions into the water. The surface as a whole carries no charge, so both have the same excess $\Gamma$. Each of them has its own term $\Gamma RT\,\mathrm{d}\ln c$, and with no other salt in the water both concentrations are $c$. The sum is $2\Gamma RT\,\mathrm{d}\ln c$, and $m=2$.
:::

Say it in words. If a substance gathers at the surface, then adding more of it makes the surface cheaper. If it avoids the surface, then adding more of it makes the surface more expensive. The steeper the curve, the larger the crowd. There is no third case, and nobody asked what the molecules look like.

::: figure fig:lyr-why-factor-two {fig=p8-04-why-factor-two width=0.95}
Left: for each soap ion at the top there is one sodium ion close below. Adding more soap pushes on both. Right: when much table salt is in the water, there is always enough sodium. More soap changes only one of the two terms, and the factor goes back to 1.
:::

## A number for one molecule {#sec:lyr-a-number-for-one-molecule}

Sodium dodecyl sulfate is the best measured of all soaps of this kind. The repository has 30 values of its tension from a national table [@mukerjee1971]. Below its kink the points lie on a line when you plot $\gamma$ against $\ln c$.

::: figure fig:lyr-tension-against-ln-c {fig=p8-04-tension-against-ln-c width=1 interactive=lyr-tension-against-ln-c}
The tension of sodium dodecyl sulfate against the logarithm of its concentration [@mukerjee1971]. The line goes through the eight points below 7.6 mmol/L. Choose another window of points, and see what happens to the area for each molecule.
:::

::: example ex:lyr-gibbs (From a slope to an area)
The line through the eight points below 7.6 mmol/L falls by 16.9 mN/m when $\ln c$ grows by one ($R^2=0.9986$). How crowded is the surface at 25 °C?

*The excess.* The soap falls into two ions, so $m=2$ and
$$ \Gamma = \frac{\qty{0.0169}{}}{2\times\qty{8.314}{}\times\qty{298.15}{}} = \qty{3.4e-6}{mol/m^2}. $$

*The area.* $a = \dfrac{1}{\qty{3.4e-6}{mol/m^2}\times\qty{6.02e23}{mol^{-1}}} = \qty{4.9e-19}{m^2} = \qty{0.49}{nm^2}$.

*Look back.* With $m=1$ it would be 0.24 nm². Then the chains would stand almost as close as in the solid layer of stearic acid, though each head carries the same charge and pushes its neighbours away. With 0.49 nm² a chain has more than twice the ground that it needs. This is a flat liquid, like the oleic acid on the tray.
:::

Now look at the form of the curve, for it says something that surprises most people. The points lie on a *straight* line. The slope is the same at 5 mmol/L and at 7.5 mmol/L. So $\Gamma$ is the same. The surface was already full at 5 mmol/L, and all the soap that came later did not find a place there. And yet the tension went on falling, from 49 to 41 mN/m.

How can the price fall when the crowd does not grow? Look at @eq:lyr-gibbs-mu. The surface does not only save by taking more molecules. It saves on each molecule that it already has, because in a stronger solution a place inside is worth less. The more they press from below, the cheaper the surface gets.

::: remark
**How do we know?** The factor 2 looks like a trick. Can it be tested? Yes, in two ways. Put a lot of table salt into the water. Then $m$ has to become 1, and the slope of the new curve has to double if the surface stays as crowded as it was. Or take a soap whose head has no charge. It needs $m=1$ from the start, and its area must agree with the area on a tray. A factor that comes out of a proof has to pass such tests, like any other claim.
:::

## Some avoid the top {#sec:lyr-some-avoid-the-top}

Dissolve table salt in water, and the tension *rises*. It is a small effect. At 25 °C it is 1.6 mN/m for each mole in a litre [@levin2000]. What does the sign say?

The slope against $c$ is positive, so $\Gamma$ is negative. The salt keeps away from the surface. With $\mathrm{d}\ln c = \mathrm{d}c/c$ and two ions,
$$ \Gamma = -\frac{c}{2RT}\,\frac{\mathrm{d}\gamma}{\mathrm{d}c} = -\frac{\qty{1.6e-3}{N/m}}{2\times\qty{2479}{J/mol}} = \qty{-3.2e-7}{mol/m^2} $$
at 1 mol/L. In that solution this amount of salt sits in a layer of $3.2\times10^{-7}/1000$ m, or 0.32 nm. So the top looks as if it had one layer of pure water, as thick as one molecule.

::: figure fig:lyr-salt-avoids-the-top {fig=p8-04-salt-avoids-the-top width=0.95}
Salt water from the side. The ions keep a small distance from the surface. The clean layer is drawn with the thickness that the sum gives, 0.32 nm.
:::

Why? An ion holds water molecules around it on all sides and saves much energy with them. Close to the surface a part of this shell is missing. The ion is pushed back, as if a second ion of the same sign stood on the other side of the surface [@levin2000]. So the excess has two signs. A tail goes up, a small ion stays down, and the tension tells which.

## The crowd takes its time {#sec:lyr-the-crowd-takes-time}

In Chapter 1 there was a drop that hung from a needle. It was water with a little decyl punicine, 0.3 mmol/L, a molecule with a head and a tail of ten carbon atoms. In half an hour its tension fell from 48.6 to 44.9 mN/m, first faster and then more slowly (@sec:dro-hanging-drops) [@pfeufer2023]. Now we can say what falls and ask why it takes so long.

*What falls.* The tension falls while the surface takes up molecules, or while those that are there find a better order. The film pressure is already 23 mN/m at the first picture. So the surface was already crowded then, and what comes in the half hour is a small rest. The drop does not dry, for its volume stays the same.

*Why so slow?* The first idea is the way. The molecules must come from inside. Let us test it with a number. A full layer has about 3 µmol/m². In a solution of 0.3 mmol/L this amount sits in the first 10 µm below the surface. To swim 10 µm takes a molecule of this size about a tenth of a second. So the way is ten thousand times too short to explain the half hour.

Two other ideas are left. In a surface that is nearly full a newcomer must find a gap, and gaps get rare. Or a second substance is there, much rarer than the first and more at home at the surface. Test this one with the same sum. If it is a hundred times rarer, a full layer of it must come from a depth of a millimetre. For this the molecules need about half an hour. This fits. But a drop that is hardly three millimetres wide holds only enough of it for half a layer. So the second idea can be true, and it is not proved.

The measurement does not say which of the two it is. We say so because the first idea sounds so good. A number has thrown it out, and no other number has yet decided between the rest.

::: pitfall pit:lyr-most-is-inside (A full surface and a full glass)
The surface is full at 5 mmol/L. Do most of the soap molecules sit there? Divide: $\qty{3.4e-6}{mol/m^2}$ by $\qty{5}{mol/m^3}$ is 0.7 µm. The whole crowd at the top is as much soap as the first 0.7 µm of the water below it. In a glass that is 5 cm deep, only one molecule in 70,000 is at the top. The surface is crowded because it is thin, and not because the soap has left the water.
:::

::: check chk:how-crowded-is-the-surface
1. The tension of a solution does not change at all when more of a substance is added. What is its excess?
2. A soap without charge has a slope of −9.9 mN/m against $\ln c$ at 25 °C. Compute $\Gamma$ and $a$.
3. You forget the factor 2 for a soap that is a salt. Do you find the molecule too large or too small?
4. The points of @fig:lyr-tension-against-ln-c lie on a line that is almost flat to the right of the kink. A friend reads from it that the surface gets empty there. What is wrong with that?
:::

So far each layer lay still on its water. But a layer can leave. It can be taken away on a glass, and it can close around a drop of life.
