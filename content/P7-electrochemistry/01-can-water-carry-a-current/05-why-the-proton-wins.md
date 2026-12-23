---
title: Why the proton wins
---

In the race of one hour the ion $\ce{H+}$ came almost five times as far as $\ce{K+}$. A bare proton could be fast, being so small. But there is no bare proton in water. It sits on a water molecule as $\ce{H3O+}$, and other water molecules hold on to it. By its load it should come in last.

## A relay with nobody running {#sec:mob-relay}

Volume P4 met the same riddle from the side of rates, and it has the picture (@sec:cro-two-protons). A proton moves over to the next water molecule along a hydrogen bond. Then *another* proton leaves that molecule on the far side. Look at @fig:mob-relay-of-protons. After two short steps the plus charge is two molecules further, and no molecule has changed its place. Theodor Grotthuss had the idea in 1806: each oxygen atom passes a hydrogen on and takes another one at the same time [@wikipediagrotthuss2026]. How the steps follow each other in detail is still debated.

::: figure fig:mob-relay-of-protons {fig=p7-01-relay-of-protons width=1}
Three moments of a relay. The coloured hydrogen is the one that moves next. The mark at the top follows the charge. The molecules stay where they are. A flat drawing, not to scale.
:::

A hydroxide ion does it backwards. It is a water molecule with one proton too few. A neighbour gives it one, and now the gap is at the neighbour. So the gap walks one way and the protons the other. In the race $\ce{OH-}$ was the second.

A good picture is not yet a reason. What would be different if $\ce{H+}$ walked like a ball? Warm water is thinner than cold water, so each ball gets faster in it. From 25 to 50 °C the viscosity falls by a factor of 1.63 [@iapws2011]. By the table of 1920, $\ce{K+}$ becomes faster by 1.54, nearly as much. And $\ce{H+}$ becomes faster by only 1.33 [@fowle1920, page 352]. In @fig:mob-warm-water-carries-better the potassium ion follows the water, and the proton goes its own way. This fits a carrier that is not dragged through the water. It is no proof of the relay, for it does not say what the proton does instead.

::: figure fig:mob-warm-water-carries-better {fig=p7-01-warm-water-carries-better width=1}
How much better two ions carry than at 25 °C. Points from Table 424 of [@fowle1920]. The line is one over the viscosity of water, computed with the formula of [@iapws2011]. A ball in a smooth liquid would stay on the line.
:::

Two warnings. The relay needs a chain of water molecules, so it works in water and in a few liquids like it, not in all liquids. And it does not make vinegar a good conductor. $\ce{H+}$ is the best carrier, but in vinegar only one acid molecule in 220 has one to give.

## Who carries which share? {#sec:mob-share}

In a salt both kinds of ion carry, and they are not equally quick. So they do not carry equal shares.

::: definition def:mob-transport-number (Transport number) {lean="none: a definition"}
The [[transport-number|**transport number**]] of an ion B is the part of the current that this kind of ion carries:
$$ t_\mathrm{B} = \frac{I_\mathrm{B}}{I} = \frac{c_\mathrm{B}\lambda_\mathrm{B}}{\sum_i c_i\lambda_i}. $$ {#eq:mob-share}
It has no unit. All transport numbers of a solution add up to 1.
:::

With one salt of the type 1:1 the concentrations drop out, and $t_+ = \lambda_+/(\lambda_+ + \lambda_-)$.

::: example ex:mob-share (Two shares, and what they do to an acid)
The systems are thin solutions of $\ce{HCl}$ and of $\ce{KCl}$ at 25 °C. Which share do the positive ions carry?

*The acid.* $t(\ce{H+}) = 350/425.5 = 0.82$. Chloride has the other 0.18.

*The salt.* $t(\ce{K+}) = 74.5/150.0 = 0.497$. So the two ions of potassium chloride carry half each, to within 1 percent.

*What the share does.* In thought, send one mole of electrons through a box of the acid. At one plate $\ce{H+}$ takes them and becomes hydrogen gas. At the other plate hydrogen gas becomes $\ce{H+}$ again. At the first plate one mole of $\ce{H+}$ disappears. How much of it comes along with the current? Only 0.82 mol. So 0.18 mol of $\ce{H+}$ is missing there in the end. Is there now too much minus? No: in the same time 0.18 mol of $\ce{Cl-}$ has walked away. The liquid beside the plate has lost 0.18 mol of the whole acid, and it is still neutral. The second plate has gained as much.
:::

::: figure fig:mob-share-of-the-current {fig=p7-01-share-of-the-current width=1}
Two rows of ions before and after. The positive row moved by four places and the negative row by one, as in hydrochloric acid. Four plus charges and one minus charge crossed the middle, so the share of the positive ions is 0.8.
:::

The rows of @fig:mob-share-of-the-current show the count. In the middle of the box nothing is lost: what leaves a piece of liquid at one side comes in at the other. Only the two ends change. There the liquid gets thinner at one plate and stronger at the other. A battery that you charge too fast has this trouble, and Chapter 9 computes how soon the plate runs dry.

::: figure fig:mob-check-share {fig=p7-01-check-share width=1}
The share of the positive ion in eight thin solutions at 25 °C, computed from the limiting conductivities. Question 1 at the end of this section uses it.
:::

## How to see a share {#sec:mob-border}

All sums of bricks stay the same if one adds 10 to each positive ion and takes 10 from each negative one. So how did anybody split 425.5 into 350 and 75.5? One has to see one kind of ion walk without the other.

Imagine a narrow standing tube as in @fig:mob-borders-that-move. Below is hydrochloric acid, and above it, carefully laid on, a salt with the same negative ion and a slower positive one. The current drives the positive ions down. The border between the two liquids moves with them, as fast as $\ce{H+}$ walks. Why does it not become a blur? Suppose that a fast $\ce{H+}$ stays behind among the slow ions. The slow liquid conducts badly, so the field in it is stronger. It pushes the late one forward until it is back with its own kind. A slow ion that runs ahead comes into a weak field, and it is caught up again. The border keeps itself sharp.

::: figure fig:mob-borders-that-move {fig=p7-01-borders-that-move width=1}
A tube with two solutions, before and after some time with a current. The border moved down with the hydrogen ions. All $\ce{H+}$ that was between the two marks has passed the lower mark. A drawing of an experiment, not to scale.
:::

Now count. While the charge $Q$ goes through, the border sweeps over the volume $V$. All $\ce{H+}$ of this volume has crossed the lower mark, $cV$ moles, and with it the charge $cVF$. This is the part $t_+Q$ of the whole. So
$$ t_+ = \frac{z_+ c\,V F}{Q}. $$ {#eq:mob-border}
With 0.1 mol/L of the acid and 10 C, a share of 0.82 gives $V = 0.823 \times 10/(100 \times 96{,}485) = \qty{8.5e-7}{m^3}$. That is 0.85 mL, which one can read on a glass tube with marks. The rest is patience and a constant temperature.

## Many ions at once {#sec:mob-many}

A real liquid has more than one salt. Each kind of ion adds its part:
$$ \kappa = \sum_\mathrm{B} c_\mathrm{B}\lambda_\mathrm{B}. $$ {#eq:mob-mixture}
With the limiting values this is an upper estimate, as in most of this chapter. The more salt, the more too high it is.

Put a pinch of table salt into the vinegar, 1.5 g in 200 mL. That makes 0.128 mol/L of $\ce{Na+}$ and as much $\ce{Cl-}$, while $\ce{H+}$ stays near 0.004 mol/L. The parts are $3.8 \times 350$ for $\ce{H+}$, $128 \times 50.9$ for sodium and $128 \times 75.5$ for chloride. The whole is 12 times what vinegar had, and the share of $\ce{H+}$ is down to 7 or 8 percent. The best runner carries almost nothing, because there are so few of it. *How many* wins over *how fast*.

Can you now read @fig:mob-conductance-scale? From the purest water to the best acid it goes over more than seven powers of ten. The mobilities of all ions fit into one single power. The rest is the number of ions.

::: figure fig:mob-conductance-scale {fig=p7-01-conductance-scale width=1}
The conductivity of six liquids at 25 °C on a scale of powers of ten. The values for pure water, drinking water and sea water are from [@wikipediaelectrolytic2026], the acid from [@hamer1970], and the two kinds of vinegar are computed in this chapter.
:::

Back to the questions of the first page. Ions carry the current, and the electrons end at the metal. The ions walk a few centimetres in an hour, and the lamp does not wait for them. A small ion is often the slow one, since it drags more water. The two kinds of ion share the work by their speed and their number. And the sour part of vinegar is fast because the charge changes its carrier at each step.

::: check chk:why-the-proton-wins
1. A bridge between two liquids should have a salt whose two ions are equally quick. Which one do you choose from @fig:mob-check-share? Chapter 2 shows what it is good for.
2. In $\ce{NaOH}$ the sodium ion has the share 0.21. Compute the share of sodium in $\ce{NaCl}$. Why is it different, although it is the same ion?
3. You add as much $\ce{NaOH}$ to hydrochloric acid as it needs to be neutral. Volume and number of ions hardly change. Does the conductivity rise, fall or stay?
4. A mixture has 1 mmol/L of $\ce{HCl}$ and 5 mmol/L of $\ce{KCl}$. Which ion carries the largest share?
:::
