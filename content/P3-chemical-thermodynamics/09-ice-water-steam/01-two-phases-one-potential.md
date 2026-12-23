---
title: Two Phases, One Potential
---

A jug with ice and water stands in a room at exactly 0 °C. Come back after an hour, or after a week. There is as much ice as before, and as much water. Now warm the room by one degree. After some time all the ice is gone. Cool the room to one degree below zero, and in the end all the water is ice.

One temperature lets both forms stay. A little to the left or to the right, and only one of them is left at the end. Why is there no slow change from a jug of water to a jug of ice, with 80 percent ice at −1 °C and 95 percent at −2 °C?

## What is a phase? {#sec:ice-phase}

First we need a word for the forms.

::: definition def:ice-phase (Phase)
A **phase** is all the matter of a system that has the same composition and the same physical state: the same density, the same structure, the same properties. Where two phases meet, there is a border, and the properties jump there.
:::

Ten ice cubes in a glass are *one* phase, because it is the same ice in all ten. The water between them is a second phase. The air above is a third one, and only one, although it has many gases in it: gases mix completely. Oil on water makes two liquid phases. Graphite and diamond are two solid phases of one element. So you count kinds and not pieces.

What decides between two phases? Take a small amount $\mathrm{d}n$ of water out of a phase $\alpha$ and put it into a phase $\beta$, at constant temperature and pressure. The phase $\alpha$ loses $\mu_\alpha\,\mathrm{d}n$, and the phase $\beta$ gains $\mu_\beta\,\mathrm{d}n$.

::: derivation der:ice-equal-potential (When do two phases stay side by side?)
The Gibbs energy of the whole system changes by
$$ \mathrm{d}G = (\mu_\beta - \mu_\alpha)\,\mathrm{d}n. $$ {#eq:ice-transfer}

*Step 1.* At constant $T$ and $p$ a change goes by itself only if $G$ gets smaller. This is the rule of the slope from Chapter 6.

*Step 2.* If $\mu_\beta < \mu_\alpha$, then $\mathrm{d}G$ is negative for $\mathrm{d}n > 0$. Matter goes from $\alpha$ to $\beta$. If $\mu_\beta > \mu_\alpha$, it goes the other way.

*Step 3.* If neither way lowers $G$, there is no net change. That needs
$$ \mu_\alpha(T,p) = \mu_\beta(T,p). $$ {#eq:ice-equal}
:::

Look at the jug again. For a pure substance $\mu$ depends on $T$ and $p$ and on nothing else. It does not depend on how much of the phase there is. So when a quarter of the water has frozen, the difference $\mu_\beta - \mu_\alpha$ is as large as at the start. It is still there when three quarters have frozen. The change goes on until one phase is used up.

That is the answer to the question at the top, and it is not so everywhere. In a mixture the potential of a substance falls when the substance gets thinner. There a change can stop half way, with a little of each side left. In Chapter 12 a reaction does that. Pure ice does not get thinner while it melts. It is all or nothing.

## Three lines {#sec:ice-three-lines}

Now let the temperature change, at constant pressure. From Chapter 6 you know the slope of $\mu$ for one mole of a pure substance: it is $-S_\mathrm{m}$. An entropy is positive, so all lines go down. How steeply? One mole of ice at 0 °C has 41 J/(mol K) [@iapws2009]. Melting adds 22, so water has 63 at the same temperature. Warming to 100 °C adds 24, and boiling adds 109. So steam has 196 J/(mol K). @fig:ice-mu-lines draws the three lines.

::: figure fig:ice-mu-lines {fig=p3-09-mu-lines-of-water width=1}
The chemical potential of ice, water and steam at 1 atm. All lines go down, and steam falls fastest, because its entropy is largest. The thick line is the lowest one at each temperature. Below, the part near 0 °C, with the line of water laid flat.
:::

At low temperatures ice has the lowest line. The line of water is steeper, so it comes down to the line of ice and crosses it at 0 °C. The line of steam is far steeper again. It crosses the line of water at 100 °C. At each temperature the substance goes to the line that is lowest. The order can only be ice, water, steam: a form with more entropy wins when it gets hotter.

How large are the differences? Between ice and water the slopes differ by 22.0 J/(mol K). So one degree below zero ice is lower by 22 J/mol, and at −10 °C by 0.21 kJ/mol. That is small. $RT$ is 2.2 kJ/mol there. But 22 J/mol is enough, since nothing pulls the other way.

At the crossing the two entropies are different, and that costs heat. When one mole goes from ice to water at 0 °C, its entropy grows by 22.0 J/(mol K). The heat for it is $T\,\Delta S = 273.15 \times 22.0 = 6010$ J. The temperature stays at 0 °C as long as both phases are there. @fig:ice-heat-steps follows one mole of ice from −20 °C until all of it is steam. The whole way takes 54.9 kJ. Boiling takes 40.65 kJ of them, that is 74 percent.

::: figure fig:ice-heat-steps {fig=p3-09-heat-without-warming width=1}
One mole of water, 18 g, at 1 atm. It takes heat all the time. On the two flat parts the temperature waits until the last bit of the old phase is gone.
:::

## Is it quiet at the crossing? {#sec:ice-traffic}

"No net change" is not "nothing happens". Think of water and its vapour in a closed bottle at 25 °C. Molecules of the vapour hit the surface of the water all the time. From the pressure, 3169 Pa, the gas theory of P1 gives $1.1 \times 10^{22}$ hits on one square centimetre in one second. The surface has room for about $10^{15}$ molecules. If each hit sticks, the whole surface changes its molecules ten million times in a second. In balance as many leave as arrive, and the level of the water stays where it is (@fig:ice-traffic).

::: figure fig:ice-traffic {fig=p3-09-traffic-at-a-border width=1}
Water and vapour in balance, not to scale. The arrows down are molecules that go into the liquid, the arrows up are molecules that leave. There are as many of one kind as of the other. The level does not move, and the traffic never stops.
:::

## Now press {#sec:ice-press}

The other slope of $\mu$ is the volume: when the pressure rises at constant temperature, $\mu$ of a pure substance rises by $V_\mathrm{m}\,\mathrm{d}p$. One mole of ice takes 19.65 cm³ and one mole of water 18.02 cm³ at 0 °C. Ice takes *more* room. So pressure lifts the line of ice more than the line of water.

Take 200 bar, the pressure in a full steel bottle of gas. It is 199 bar more than before.

- *Ice* rises by $19.65 \times 10^{-6} \times 199 \times 10^5 = 391$ J/mol.
- *Water* rises by $18.02 \times 10^{-6} \times 199 \times 10^5 = 359$ J/mol.

At 0 °C the ice now lies 32 J/mol above the water, and it melts. The crossing has moved to a lower temperature. Between the slopes there are 22.0 J/mol for each kelvin, so it moves by $32.5/22.0 = 1.5$ K. @fig:ice-moved-crossing shows it.

::: figure fig:ice-moved-crossing {fig=p3-09-pressure-moves-the-crossing width=1}
The two lines near 0 °C, at 1 bar and at 200 bar, seen against the line of water at 1 bar. Pressure lifts both. It lifts ice more, because a mole of ice takes more room, and the crossing goes to −1.5 °C.
:::

So each pair of temperature and pressure has its own values of $\mu$. Draw $\mu$ over a floor with $T$ on one side and $p$ on the other, and each phase is a sheet that hangs over the floor (@fig:ice-two-planes). Two sheets cut each other in a line. On this line the two phases have the same potential, and there both can stay. Everywhere else one of them is lower. The line on the floor is a border on a map, and the map is a **phase diagram**. It has the axes $T$ and $p$, and each place on it tells which phase is lowest there.

::: figure fig:ice-two-planes {fig=p3-09-two-planes-cross width=1 interactive=p3-two-planes}
The potential of ice and of water as two sheets over $T$ and $p$. The sheet of water has its true slopes. The distance from it to the sheet of ice is drawn ten times too large, or you could not see it. For this reason the ice seems to climb to the warm side, although in truth both sheets fall. They cut in one line. Its shadow on the floor is the border between ice and water. In the moving figure you slide the pressure and see the cut.
:::

::: check chk:ice-lines
@fig:ice-check-lines shows the potentials of the three phases A, B and C of an invented substance at 1 bar.

1. Which phase do you find at 200 K, at 300 K and at 400 K?
2. Which of the three has the largest entropy?
3. Is there a temperature at which B and C can stay side by side?
4. At a higher pressure all three lines rise, and the line of B rises most. What happens to the range of temperatures where B is the lowest?
:::

::: figure fig:ice-check-lines {fig=p3-09-check-which-phase width=0.85}
For @chk:ice-lines. Three phases of an invented substance.
:::

Two lines on paper gave 1.5 K for 200 bar. It would be good to have a formula that does not need a new drawing for each pressure. The formula is short, and it is older than the word entropy.
