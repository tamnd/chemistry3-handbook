---
title: A gas that warms itself
---

"No bridge" is not the whole truth. There is a footpath between the two ladders, and it is long. In the warm gas nearly nobody takes it. In the cold liquid some do, and each one who comes down sets heat free.

## One step down {#sec:oph-one-step}

At 20 K the ortho molecules sit on $J = 1$ and the para molecules on $J = 0$. When an ortho molecule becomes para, it goes down by one step.

::: example ex:oph-one-step (The height of the step)
The step is $1\times2\times k\theta_\mathrm{r}$. For one mole this is
$$ 2R\theta_\mathrm{r} = 2\times\qty{8.3145}{J/(K mol)}\times\qty{85.35}{K} = \qty{1419}{J/mol}. $$
In the language of light it is 118.6 cm⁻¹.

*Look back.* The paper of 1948 has 339 cal/mol for this step, and with 4.184 J for a calorie this is 1418 J/mol. At 20 K the step is worth 8.5 times $kT$. No wonder that nearly all molecules end up below it, if they can.
:::

::: figure fig:oph-step {fig=p6-06-one-step-down width=1}
One step from ortho to para, in the units of four trades: for one molecule and for one mole.
:::

::: example ex:oph-heat-of-change (The heat of the whole change)
Fresh cold hydrogen is three quarters ortho. If all of it steps down, one mole of hydrogen sets free
$$ \tfrac34\times\qty{1419}{J/mol} = \qty{1064}{J/mol}. $$

*Look back.* Is this much? To boil one mole of the liquid takes 903 J [@woolley1948]. *The hydrogen can set more heat free than it needs to boil away.*
:::

::: figure fig:oph-boiling {fig=p6-06-heat-against-boiling width=1}
Left: the heat that one mole of fresh liquid hydrogen sets free when all ortho has become para. Right: the heat that it takes to turn one mole of the liquid into gas.
:::

At which temperatures does it matter? @fig:oph-heat-free compares normal hydrogen with hydrogen that had a long rest at the same temperature. At 100 K the change sets free 178 J for each mole, and at 200 K only 4 J. At room temperature there is nothing to change.

::: figure fig:oph-heat-free {fig=p6-06-heat-of-the-change width=1}
The heat that normal hydrogen sets free when it is left to rest at the temperature $T$, for one mole. The dashed line is the heat of boiling at 20.4 K.
:::

## The bottle of the first page {#sec:oph-bottle}

Now the riddle of @fig:oph-opening is a small calculation. We need the speed. The paper of 1948 has it. In the liquid an ortho molecule becomes para only when it meets another *ortho* molecule, for only ortho has a magnet to disturb its neighbour. So the speed goes with the square of the ortho share $x$. In each hour $x$ falls by 0.0114 $x^2$ [@woolley1948]. This is the rate law of the second order from P4 (@law:fad-any-order):
$$ \frac1x = \frac1{\qty{0.75}{}} + \qty{0.0114}{}\,t, $$
with the time $t$ in hours.

After 24 hours $1/x = 1.3333 + 0.2736$, so $x = 0.622$. The share fell by 0.128. The change set free $0.128\times1419 = 181$ J for each mole, and this heat boils one fifth of a mole. (The liquid that has gone needs no more heat. So the exact answer is a bit less, 18 %. @exr:oph-one-percent goes on from here.)

After ten days $x$ is 0.246, and 55 % of the liquid is gone. In the end, when all is para, 69 % is gone. No wall, however good, helps against heat that comes from inside.

What do people do? They let the change happen *before* they fill the bottle, at a place where the heat does no harm. For this they need a bridge between the ladders.

## Who can turn a spin over? {#sec:oph-why-slow}

Why is the change so slow? A collision pushes both ends of the molecule. It can start a turn or stop it. But to go from ortho to para, one proton must turn its spin over and the other one must not. A collision has no handle for this (@fig:oph-slow). The handle must be magnetic, and it must grip one end of the molecule more strongly than the other end.

::: figure fig:oph-slow {fig=p6-06-why-so-slow width=1}
A collision between two para molecules. The turning changes, and the spins stay as they are.
:::

Another ortho molecule nearby is a weak magnet of this kind. That is the speed of the liquid. A much better handle is a surface with *unpaired electrons*. The magnet of an electron is 658 times as strong as that of a proton [@codata2022]. A molecule that sits close to it feels a strong field at one end and a weaker one at the other end (@fig:oph-fast). The two spins get out of step, and a triplet can become a singlet. Charcoal and some oxides of iron do this [@wikipediaspinisomers2026]. Such a surface is a catalyst of the plainest kind. No bond breaks, and nothing changes but a sign.

::: figure fig:oph-fast {fig=p6-06-what-makes-it-fast width=1}
A molecule of hydrogen beside a surface with unpaired electrons. The field at the near end is stronger than at the far end. So the two spins do not stay together.
:::

::: check chk:oph-warm-storage
Turn it round. Para hydrogen that comes from the cold liquid is warmed slowly over such a surface (@fig:oph-check-warm). In which direction does the change go now? Does it give heat or take heat? What could that be good for?
:::

::: figure fig:oph-check-warm {fig=p6-06-check-warm-storage width=1}
Two streams of cold para hydrogen that become warm. The upper one meets a surface with unpaired electrons, and the lower one does not.
:::
