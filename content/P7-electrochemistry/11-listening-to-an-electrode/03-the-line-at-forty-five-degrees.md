---
title: The line at forty-five degrees
---

So far the partners were always there when an electron wanted to cross. But a partner that has reacted is gone, and the next one has to come from the liquid. It has no legs and no map. It stumbles about, and that takes time (Chapter 9). What does a wave feel of this?

## A hollow that follows {#sec:imp-hollow}

Let the potential swing up and down. In one half of the swing the metal uses up some of the reduced partner, and in the other half it gives it back. So the concentration at the metal swings as well. This swing spreads into the liquid, but it does not get far. Before a hollow has walked away, a hill comes after it and fills it.

::: figure fig:imp-a-hollow-that-follows {fig=p7-11-a-hollow-that-follows width=1}
How the concentration near the metal swings, at eight moments of one wave. Left: 100 Hz. Right: 1 Hz, with the same current wave of 0.2 mA/cm². The slow wave reaches ten times as far and swings ten times as high. Computed with $D = 7\times10^{-10}$ m²/s; the scale upward is the same on both sides.
:::

How far does it get? In the time $t$ a walk gets about as far as $\sqrt{Dt}$. The time that a wave leaves is about $1/\omega$. The exact calculation gives the depth
$$ \ell = \sqrt{\frac{2D}{\omega}}, $$ {#eq:imp-depth}
and one $\ell$ away from the metal the swing has fallen to 37 percent. With $D = 7\times10^{-10}$ m²/s that is 1.5 µm at 100 Hz, 15 µm at 1 Hz and 150 µm at 0.01 Hz. A hundred times slower means ten times as far. There is the root again.

## A late answer of an eighth of a turn {#sec:imp-why-forty-five}

::: law law:imp-slow-walk (What a walk answers) {lean="none: a solution of Fick's second law for a wave, checked by putting it in"}
When both partners walk to a flat metal through a still liquid that is deep enough, the walk adds the impedance
$$ Z_\mathrm{w} = \sigma_\mathrm{w}\,\frac{1-\mathrm{i}}{\sqrt\omega}, \qquad \sigma_\mathrm{w} = \frac{RT}{F^2\sqrt2}\left(\frac{1}{c_\text{ox}\sqrt{D_\text{ox}}} + \frac{1}{c_\text{red}\sqrt{D_\text{red}}}\right). $$ {#eq:imp-warburg}
*It holds* for a small wave, for one electron, and as long as $\ell$ is much smaller than the depth of the still liquid.
:::

It is called the [Warburg impedance]{.idx}, after Emil Warburg, who wrote about it in 1899 [@warburg1899]. In the graph its two parts are equal at each frequency. So it is a straight line at 45°, and slower waves lie farther out.

Why just 45°? A resistor answers with no delay, and a layer with a quarter of a turn. The walk stands in the middle, with an *eighth* of a turn. That is no accident.

::: derivation der:imp-why-an-eighth (Half of a quarter turn) {lean="none: Fick's second law for a turning arrow"}
*The wave at the metal.* Let the current be $j_1\mathrm{e}^{\mathrm{i}\omega t}$. We look for a swing of the concentration that dies away into the liquid:
$$ \Delta c(x,t) = c_1\,\mathrm{e}^{-kx}\,\mathrm{e}^{\mathrm{i}\omega t}. $$

*The rule of the walk.* Fick's second law says that the change in time is $D$ times the bend. The slope in time brings the factor $\mathrm{i}\omega$, and the bend brings $k^2$. So
$$ \mathrm{i}\omega = Dk^2, \qquad k = \sqrt{\mathrm{i}}\,\sqrt{\omega/D}. $$

*The root of a quarter turn.* Which arrow gives $\mathrm{i}$ when you multiply it by itself? Angles add, so it must have half the angle, 45°. It is $\sqrt{\mathrm{i}} = (1+\mathrm{i})/\sqrt2$, and $k = (1+\mathrm{i})/\ell$ with the depth of @eq:imp-depth.

*The stream.* At the metal the stream of partners is $Dkc_1$, and it carries $F$ for each mole. So $c_1 = j_1/(FDk)$. We divide by $k$, and so the swing of the concentration comes an eighth of a turn *after* the current.

*The voltage.* By the law of Nernst a small change of the concentration shifts the potential by $RT\,\Delta c/(Fc)$. This gives for each partner
$$ \frac{RT}{F^2c}\,\frac{1}{Dk} = \frac{RT}{F^2c\sqrt D}\,\frac{1}{\sqrt{\mathrm{i}\omega}} = \frac{RT}{F^2c\sqrt{2D}}\,\frac{1-\mathrm{i}}{\sqrt\omega}. $$
The parts of both partners add.
:::

::: figure fig:imp-why-forty-five {fig=p7-11-why-forty-five width=1}
Three answers to the same current. A resistor answers at once. A layer answers a quarter of a turn late, because it has to add up the charge. A walk does half of each, and it answers an eighth of a turn late.
:::

Do you see why it is a half? A layer adds up the charge that comes, and nothing leaves it. A hollow in a liquid also adds up. But while it does so, the walk carries a part away, and more of it the longer it takes. So it keeps only the root of what a layer would keep.

## Circle and line together {#sec:imp-together}

Each partner that crosses must first come. So the walk lies in a row with the step, and both lie beside the layer:
$$ Z = R_\mathrm{s} + \frac{1}{\mathrm{i}\omega C_\mathrm{d} + \dfrac{1}{R_\mathrm{ct} + Z_\mathrm{w}}}. $$ {#eq:imp-randles}
This is often called the [Randles circuit]{.idx}, after J. E. B. Randles, who worked on fast reactions at electrodes in 1947 [@randles1947].

::: figure fig:imp-circle-and-line {fig=p7-11-circle-and-line width=1}
The step and the walk in one spectrum. The half circle ends in a line at 45°. Drawn backward, the line meets the axis a little to the left of the foot of the arc. Computed with the numbers of @ex:imp-way-decides.
:::

::: example ex:imp-way-decides (Where the walk takes over)
Both partners have 1.0 mmol/L and $D = 7\times10^{-10}$ m²/s, and $R_\mathrm{ct} = 25.7$ ohm cm². At which frequency does the walk weigh as much as the step?

*Solution.* The first factor of $\sigma_\mathrm{w}$ is $RT/(F^2\sqrt2) = 1.88\times10^{-7}$, in SI units. With $c = 1.0$ mol/m³ and $\sqrt D = 2.65\times10^{-5}$, each partner has $1/(c\sqrt D) = 3.78\times10^4$, and both have twice this. So
$$ \sigma_\mathrm{w} = \qty{1.42}{}\times10^{-2}\ \text{ohm m}^2\,\text{s}^{-1/2} = 142\ \text{ohm cm}^2\,\text{s}^{-1/2}. $$
The level part of $Z_\mathrm{w}$ equals $R_\mathrm{ct}$ when $\sqrt\omega = 142/25.7 = 5.53$. So $\omega = 30.5\ \text{s}^{-1}$, and $\nu = \qty{4.9}{Hz}$.

*Read it.* Above 5 Hz the step at the metal is the slow part. Below 5 Hz the way is. The top of the arc is at 310 Hz, far enough away, so the arc and the line can be told apart.
:::

They cannot always be told apart. Take a fast step or a thin solution, and the walk begins before the half circle is complete. Then you see a hump that leans over, or only a line.

::: figure fig:imp-turn-the-supply {fig=p7-11-turn-the-supply width=1 interactive=turn-the-supply}
What the concentration and the exchange current do to the spectrum. Little supply makes the line begin early, and a quick step makes the arc small. In a real liquid the concentration also changes the exchange current. Here you turn each of them on its own. Computed from @eq:imp-randles.
:::

## Which part is slow? {#sec:imp-which-part}

This was the question of Chapter 7 and of Chapter 9, and now one curve answers it for all speeds at once. Take a frequency and look where the curve is. On the left, the liquid is what hinders the wave. In the arc, the layer and the step share the work. On the line it is the way.

This also tells you what will hinder a *direct* current. That is a wave with the frequency zero, so walk along the curve to its slow end. Say that the electrode stands in a deep, still liquid. If the last thing that you see is a line at about 45° that still climbs, then the way decides, and stirring will help. If the curve comes down to the axis after the arc and stays there, the step decides, and only a better metal or a higher temperature will help.

Two cases look alike and are not. A line that stands *upright* says that nearly nothing crosses, as at the capacitor. And in a stirred liquid the line at 45° also bends down to the axis. There you must compare the widths of the two parts (@exr:imp-thin-layer).

How long do you have to wait for the slow end? One swing at 0.01 Hz takes 100 s. People take a few swings for each point, and in this time the electrode must not change. So the slow end is the dear part of a spectrum, and it is also the part where errors sit.

::: figure fig:imp-check-who-is-slow {fig=p7-11-check-who-is-slow width=1}
Three electrodes for the questions below, all with the same scale. The dots mark 1 Hz. Computed.
:::

::: check chk:the-line-at-forty-five-degrees
1. In @fig:imp-check-who-is-slow, which part hinders a wave of 1 Hz the most: the liquid, the step or the way? Answer for each electrode.
2. For which of the three would you buy a better metal? For which one a stirrer?
3. How far into the liquid does a wave of 0.1 Hz reach?
4. You make both partners a hundred times as concentrated. By what factor does the line at 1 Hz get shorter?
:::
