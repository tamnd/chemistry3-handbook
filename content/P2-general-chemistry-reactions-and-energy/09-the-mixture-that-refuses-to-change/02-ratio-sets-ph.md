---
title: The ratio sets the pH
---

Here are three beakers. In the first are \qty{10}{mmol} of ethanoic acid and \qty{10}{mmol} of ethanoate in 100 mL. In the second is the same in 200 mL. In the third are \qty{3}{mmol} of each in 100 mL. Which one has the lowest pH?

None. All three have 4.76 (@fig:buf-three-beakers). You may not like this. There is more acid in the first beaker than in the third, so why is it not more acidic? The answer has been in front of you since the last chapter. You only have to turn one equation round.

::: figure fig:buf-three-beakers {fig=p2-09-three-beakers width=1}
Three beakers with one ratio. A ball with a small one is \qty{1}{mmol} of the acid, and a ball with a minus sign is \qty{1}{mmol} of the base. Water and the sodium ions are left out.
:::

## Turn the acid constant round {#sec:buf-turn-round}

::: derivation der:buf-ratio (The pH of a buffer) {lean="none: one equation solved for h, and one logarithm"}
Take any weak acid $\ce{HA}$ with its base $\ce{A-}$, and write $h$ for $[\ce{H3O+}]$ in mol/L as before.

1. The acid is at equilibrium: $K_\mathrm{a} = h\,[\ce{A-}]/[\ce{HA}]$.
2. Solve for $h$. The two partners change places:
$$ h = K_\mathrm{a}\,\frac{[\ce{HA}]}{[\ce{A-}]}. $$ {#eq:buf-h}
3. Take minus the logarithm on both sides. The minus turns the fraction over, because minus the logarithm of 5 is the logarithm of $\frac{1}{5}$:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\ce{A-}]}{[\ce{HA}]}. $$ {#eq:buf-ratio}
4. Both partners swim in the same glass. So the volume in $[\ce{A-}]/[\ce{HA}] = (n_\mathrm{A}/V)/(n_\mathrm{HA}/V)$ cancels, and you may put the two *amounts* into the fraction.
:::

This is the acid constant with a logarithm on it, and nothing more. Books call it the *Henderson-Hasselbalch equation*. If you forget it, write down $K_\mathrm{a}$ and solve for $h$.

Read it aloud. The pH is the $\mathrm{p}K_\mathrm{a}$, plus a correction that depends only on how the partners are shared. Equal parts have the ratio 1, the logarithm is zero, and the pH is the $\mathrm{p}K_\mathrm{a}$. That was our three beakers.

::: example ex:buf-add-acid (4.67 and 4.85 with a pencil)
The beaker has \qty{10.0}{mmol} of each partner, and \qty{1.0}{mmol} of strong acid goes in.

*First the reaction, in millimoles.* The base falls to $10.0 - 1.0 = 9.0$. The acid grows to $10.0 + 1.0 = 11.0$.

*Then the ratio.*
$$ \mathrm{pH} = \qty{4.76}{} + \log_{10}\frac{\qty{9.0}{}}{\qty{11.0}{}} = \qty{4.76}{} - \qty{0.09}{} = \qty{4.67}{}. $$

With \qty{1.0}{mmol} of strong base it is the other way round, $4.76 + \log_{10}(11.0/9.0) = 4.85$. In water the same acid gives $-\log_{10}(0.0010/0.101) = 2.00$. The full balance of the charges from Chapter 8 gives 4.67, 4.85 and 2.00 too.
:::

A usual slip is to skip the first step and to put the added acid straight into the fraction. The strong acid is not a partner. It turns one partner into the other, and only then may you divide.

## Steps of ten, once more {#sec:buf-steps}

@fig:buf-ratio-line draws the equation. Against the logarithm of the ratio it is a straight line, and it rises by one step of pH for each factor of ten. Where is the pH least worried by a change of the ratio? You cannot see it here, because on this axis the line is equally steep everywhere. Keep the question for the next section.

::: figure fig:buf-ratio-line {fig=p2-09-ratio-line width=0.9}
The pH of an ethanoate buffer against the ratio of base to acid, from @eq:buf-ratio. The axis counts factors of ten. The bars above it show how 100 particles are shared.
:::

Some points are worth knowing by heart. With ten times more base than acid you are one step above the $\mathrm{p}K_\mathrm{a}$. With twice as much you are 0.30 above. At a hundred to one there is one molecule of the acid for each hundred ions, and soon the glass has one partner only.

So a weak acid makes good buffers in a band around its $\mathrm{p}K_\mathrm{a}$, about one step to each side. For another pH you need another acid. @fig:buf-pick-a-partner lays the bands of seven acids side by side.

::: figure fig:buf-pick-a-partner {fig=p2-09-pick-a-partner width=1}
Which pair for which pH? Each bar goes from ten times more acid to ten times more base. The $\mathrm{p}K_\mathrm{a}$ values are for 25 °C [@iupac2026; @bates1949].
:::

::: example ex:buf-make (A buffer for pH 5.00)
Plan 500 mL with \qty{0.20}{mol/L} of both partners together and pH 5.00.

*Which acid?* Its $\mathrm{p}K_\mathrm{a}$ should be near 5.00. Ethanoic acid has 4.76. Good.

*Which ratio?* $\log_{10}([\ce{A-}]/[\ce{HA}]) = 5.00 - 4.76 = 0.24$, so $[\ce{A-}]/[\ce{HA}] = 10^{0.24} = 1.74$. More base than acid, as it must be above the $\mathrm{p}K_\mathrm{a}$.

*How much?* All together there are $0.500 \times 0.20 = \qty{0.100}{mol}$. One part in 2.74 is acid, and this is $0.100/2.74 = \qty{0.0365}{mol}$. The other \qty{0.0635}{mol} are ethanoate. Sodium ethanoate has \qty{82.03}{g/mol}, so you weigh 5.21 g. The acid comes from a bottle with \qty{1.00}{mol/L}, and it is 36.5 mL. Then water up to 500 mL.

*Test.* $4.76 + \log_{10}(0.0635/0.0365) = 5.00$.
:::

## Where the equation stops being true {#sec:buf-three-conditions}

A formula that is so easy to use is also easy to misuse. We made it from one equilibrium, and we put in the amounts from the recipe. That needs three things.

**The recipe must still be true in the glass.** We mixed equal amounts and said that they are equal in the solution. But a little of the acid splits, and that makes some $\ce{A-}$. In a strong buffer this is a drop in the sea. Dilute it, and one day it is not. @fig:buf-ratio-fails (a) shows the exact pH. Down to \qty{0.001}{mol/L} of each partner the mixture of equals stays within 0.02 of 4.76. At \qty{0.00001}{mol/L} it is at 5.27, on its way to the pH of water. The rule is easy: both concentrations must be large against $h$ and against $[\ce{OH-}]$.

**The $\mathrm{p}K_\mathrm{a}$ must be the right one for the temperature.** From 25 to 50 °C that of ethanoic acid goes up by 0.03 only [@iupac2026]. That of the ammonium ion falls by 0.71 [@bates1949, Table 3].

**The solution must be thin enough that ions do not feel each other.** This is the condition that is broken most often, and by the most careful people. Two chemists at the National Bureau of Standards, Roger Bates and S. F. Acree, made sixteen mixtures of $\ce{H2PO4-}$ and $\ce{HPO4^2-}$ in nearly equal parts, each with some salt, and they measured the pH in all of them [@bates1943, Table 8]. In thin solutions they found the $\mathrm{p}K_\mathrm{a}$ 7.198. Our equation then says 7.19 for each mixture. @fig:buf-ratio-fails (b) shows what they got.

::: figure fig:buf-ratio-fails {fig=p2-09-ratio-fails width=1}
Two ways to fail. (a) Computed: two ethanoate buffers that somebody dilutes. The dashed lines are @eq:buf-ratio. (b) Measured at 25 °C: phosphate mixtures with a ratio of nearly one [@bates1943, Table 8]. The more ions, the lower the pH. Note how small the steps on this axis are.
:::

With \qty{0.09}{mol} of each partner in a kilogram of water the pH is 6.63, more than half a step below the line. Each ion pulls a small cloud of opposite charge around itself. An ion with two charges, $\ce{HPO4^2-}$, gains most from this, so there is more of it than the simple constant says, and with it more $\ce{H3O+}$. For ethanoate with its one charge the shift is smaller, but the second decimal of our 4.76 is a pencil value. In a laboratory you mix by the recipe, and then you measure.

What survives all this? If you add a little acid, the *change* of the pH comes out well, because the crowd of ions is nearly the same before and after. And that change is what a buffer is for.

::: check chk:ratio-sets-ph
1. A buffer has three times more $\ce{NH3}$ than $\ce{NH4+}$. What is its pH? The $\mathrm{p}K_\mathrm{a}$ is 9.25.
2. You want pH 7.4. Is ethanoate a good choice? Which ratio would you need? Which pair is better?
3. A buffer of \qty{0.050}{mol/L} acid and \qty{0.050}{mol/L} base is diluted with the same volume of water. What happens to the pH?
4. A friend adds \qty{2.0}{mmol} of $\ce{HCl}$ to \qty{8.0}{mmol} $\ce{HA}$ and \qty{8.0}{mmol} $\ce{A-}$ and writes $\log_{10}\frac{8.0}{8.0 + 2.0}$. What did he forget?
:::

Now go back to the three beakers. They have one pH, and nothing in this section tells them apart. But put \qty{5}{mmol} of acid into each. The first two go to 4.28. The third, which had only \qty{3}{mmol} of base, falls to 1.7 (@fig:buf-five-millimoles). So the ratio cannot be the whole story.

::: figure fig:buf-five-millimoles {fig=p2-09-five-millimoles width=1}
The same three beakers after \qty{5}{mmol} of strong acid, in millimoles. The third beaker had base for three of the five.
:::
