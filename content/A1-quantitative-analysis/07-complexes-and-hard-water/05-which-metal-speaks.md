---
title: Which Metal Speaks?
---

EDTA takes nearly every metal with two or more charges. That is a gift when there is one metal in the glass, and a burden when there are two. The claw does not choose. So the chemist has to.

## Let the pH choose {#sec:edt-choose-ph}

The table of lowest pH values in @sec:edt-lowest-ph can be read in two directions. It says from where a metal can be titrated. And it says where a metal is still silent. At pH 5 zinc is held with $10^{10.07}$ and magnesium with $10^{2.36}$. Titrate a mixture of the two at pH 5, and only zinc answers. Magnesium swims about in the same glass, as much of it as you like, and the claws pass it by.

How far apart must two metals be? A feeling is not enough here, because a silent metal in large amounts may still take a claw or two.

::: derivation der:edt-six-units (Six units apart) {lean="none: a derivation on paper with one approximation"}
Metal 1 is to speak, and metal 2 is to be silent. Both have the concentration $c$. Metal 2 holds some of the free claws. For it these claws count as free, and for metal 1 they are lost, as a claw with protons is. So the constant of metal 1 shrinks once more:
$$ K''_1 = \frac{K'_1}{1 + K'_2 c} . $$ {#eq:edt-neighbour}
If metal 2 holds many claws, the 1 can be left out, and $K''_1 c = K'_1/K'_2$. For a good end this must be at least $10^6$ (@eq:edt-ten-to-six). So the two constants have to be six units apart:
$$ \log_{10} K'_1 - \log_{10} K'_2 \ge 6 . $$ {#eq:edt-six-units}
If metal 2 holds hardly any claws, $K'_2 c$ is far below 1, and only the old condition is left: $K'_1 c \ge 10^6$.
:::

Zinc and magnesium at pH 5 are 7.7 units apart, and that is plenty. Zinc and calcium are 5.8 apart, which is a little under the line. Now look at calcium and magnesium. At every pH they are 1.9 units apart, because the protons take the same share from both. No pH in the world parts them in this way. Aluminium and zinc are even worse, with 0.2.

## Let one fall out {#sec:edt-fall-out}

Calcium and magnesium need another idea, and you have met it in Chapter 2 (@sec:sep-take-out). A laboratory raises the pH to 12 with a strong base. Such a base burns skin and eyes, so this too is work with goggles and a trained person. At pH 12 the hydroxide of magnesium dissolves only in traces, with $K_\mathrm{sp} = 6.9 \times 10^{-12}$ (@ex:sto-mgoh2). With 0.010 mol/L of hydroxide ions, no more than
$$ [\ce{Mg^2+}] = \frac{\qty{6.9}{} \times 10^{-12}}{(\qty{0.010}{})^2} = \qty{6.9}{} \times 10^{-8}\ \mathrm{mol/L} $$
can stay in the water. The water of the lower village had $9.0 \times 10^{-4}$. So of ten thousand magnesium ions, not even one is left. The others sit in a fine white solid at the bottom of the flask, and a claw at pH 12 leaves them there for the short time of a titration (@fig:edt-magnesium-out). Calcium hydroxide is far more soluble, and calcium stays.

Do the same sum for pH 10, and you get a surprise. With $1.0 \times 10^{-4}$ mol/L of hydroxide ions the limit is $6.9 \times 10^{-4}$ mol/L, a little less than the lower village has. So pH 10 is not far inside the safe side. It is the border. The claws help, for each one that closes takes a magnesium ion out of this sum. But a flask with the buffer in it should not stand and wait.

::: figure fig:edt-magnesium-out {fig=a1-07-magnesium-falls-out width=1}
The same water at pH 10 and at pH 12. Left, both metals swim and both get a claw. Right, magnesium is in the solid, and only calcium answers.
:::

::: example ex:edt-two-metals (Two metals in two runs)
50.00 mL of water from the lower village take 12.50 mL of EDTA with 0.0100 mol/L at pH 10. A second portion of 50.00 mL takes 8.00 mL at pH 12.

**Run at pH 12.** Only calcium: $0.0100 \times 8.00/50.00 = 1.60$ mmol/L. That is $1.60 \times 40.08 = 64$ mg/L of calcium.

**Run at pH 10.** Both: 2.50 mmol/L.

**The difference.** $2.50 - 1.60 = 0.90$ mmol/L of magnesium, or $0.90 \times 24.305 = 22$ mg/L.

**Control.** Magnesium is a small difference between two larger numbers. If each volume is right to 0.05 mL, the difference has $\sqrt{0.05^2 + 0.05^2} = 0.07$ mL. That is 1.6 percent of 4.50 mL, though each volume is good to 0.6 percent or better.
:::

::: figure fig:edt-two-runs {fig=a1-07-two-runs-two-metals interactive=choose-the-conditions width=1}
Two accounts for one water. The run at pH 10 counts both metals, and the run at pH 12 counts calcium. In the web edition you choose a glass with two metals, the pH and a mask, and you see who answers.
:::

The dye has to be another one, too. Calmagite is blue only between pH 8.5 and 11 [@harveyedta2026]. Murexide is one that is used for calcium up to pH 13 [@harveyedta2026].

## Hide it {#sec:edt-hide-it}

The third way is a mask (@def:sep-masking). It is a partner that holds the metal you do not want even more firmly than EDTA does, or that is there in such an amount that EDTA has no chance. You have seen this work by accident in @sec:edt-ammonia, where the ammonia of the buffer took five units from zinc and nine from copper. Take a stronger partner on purpose, and a metal is gone from the account while it still swims in the glass.

Aluminium beside zinc is the classic case for it. No pH parts them, but fluoride sits down round aluminium and does not touch the zinc. Section 2.5 has the picture, and it also has the warning: fluorides are poisonous, and with an acid they make hydrofluoric acid, which goes through the skin (@sec:sep-masking). This is work for trained people in a laboratory that has written rules for it.

## The way back {#sec:edt-way-back}

And aluminium with no neighbour at all? Even then it is difficult. It reacts slowly with EDTA, and it blocks the dye [@yang2006]. Two good reasons to give up. The way out is to come from the other side.

::: definition def:edt-back-titration (Back titration) {lean="none: a definition, with nothing to prove"}
In a **back titration** one adds a known amount of the reagent that is surely too much. When it has reacted, one titrates what is left over. The difference has gone into the sample.
:::

Now the slowness does no harm, for the claws get all the time they need, and a laboratory warms the flask to help them. When every aluminium ion has its claw, a solution of zinc comes out of the burette. Zinc is quick. It takes the free claws one by one. Could it not steal a claw from the aluminium, with a constant that is as large? In a long time it could. But a claw that closes slowly and holds firmly opens more slowly still, and the titration is over before. When the free claws are gone, the first zinc ion that finds none turns the dye. The dye never meets a free aluminium ion (@fig:edt-way-back).

::: figure fig:edt-way-back {fig=a1-07-way-back width=1}
The way back, as three bars of the same scale. All the EDTA that went in, the part that zinc finds again, and the difference. The difference is the aluminium, and its claws stay closed while the zinc comes.
:::

::: example ex:edt-back (Aluminium in a tablet)
A tablet against heartburn holds hydroxides of aluminium and magnesium. A laboratory has dissolved it and works at pH 5. A small measured part of the solution gets 25.00 mL of EDTA with 0.0100 mol/L. After the slow reaction, 9.35 mL of zinc with 0.0100 mol/L are needed for the rest.

**What went in.** $25.00 \times 0.0100 = 0.2500$ mmol of EDTA.

**What was left over.** $9.35 \times 0.0100 = 0.0935$ mmol.

**The aluminium.** It has taken the difference, 0.1565 mmol. That is $0.1565 \times 26.982 = 4.22$ mg.

**And the magnesium?** At pH 5 its $\log_{10} K'$ is 2.36, against 9.87 for aluminium. It is silent [@yang2006].

**Control.** The result does not need the reaction to be quick or the dye to work with aluminium. It needs both solutions to be right, because it is a difference. If the EDTA were in truth 0.0098 mol/L, the aluminium would come out 3 percent too high.
:::

::: check chk:edt-plan-it
@fig:edt-check-plan has three mixtures and four plans.

1. Which plan fits which mixture? One plan is left over.
2. Why does the plan that is left over fail for all three?
3. Iron(III) and aluminium are in one glass at pH 2. $\log_{10} K'$ is 11.64 for iron and 2.84 for aluminium. Who speaks?
:::

::: figure fig:edt-check-plan {fig=a1-07-check-plan-it width=1}
For the check. Three mixtures, with the metal that is wanted underlined, and four plans.
:::

With the pH, a solid, a mask and a way back, you can make most metals speak or keep silent. And what about the friend who still says: "But the constant is ten to the eleven"?
