---
title: How a cloud begins
---

Air rises over a field and cools. At some height it is cold enough that its vapour reaches the pressure $p_0$ of liquid water. The weather report calls this 100 percent. Now the drops should come. But a drop has to begin small, and we know what a small drop needs. So how can it begin at all?

## Not at 100 percent {#sec:crv-hundred-percent}

Take air that is clean, without any dust, and cool it slowly at the vapour that it has. At 100 percent nothing happens. At 150 percent nothing happens. At 20 °C you have to go to about 400 percent before drops appear by themselves [@sagan2026]. Such air holds four times more water than a pond would give to it, and still it is clear.

In real clouds the air never gets there. A table with values from many places has 0.2 to 0.8 percent *above* 100 for clouds, and less than 0.05 percent above for a fog in the plain of the river Po [@hammer2014]. So there are two questions. Why does clean air wait so long? And why does real air not wait?

## The hill {#sec:crv-the-hill}

Let us build a drop out of vapour and count its Gibbs energy. The vapour has the relative pressure $x$, and $x$ is larger than 1.

*The gain.* One mole of vapour that becomes flat liquid goes down by $RT\ln x$. A drop with the radius $r$ holds $\tfrac43\pi r^3/V_\mathrm{m}$ moles. So the gain is $\tfrac43\pi r^3\,RT\ln x/V_\mathrm{m}$, and it grows with the third power of $r$.

*The cost.* The drop needs an edge, and this costs $4\pi r^2\gamma$. The cost grows with the second power of $r$.

$$ \Delta G(r) = 4\pi r^2\gamma - \frac{4\pi r^3}{3}\,\frac{RT\ln x}{V_\mathrm{m}}. $$ {#eq:crv-hill}

::: figure fig:crv-hill-of-a-drop {fig=p8-02-hill-of-a-drop width=1 interactive=crv-hill-of-a-drop}
The Gibbs energy of a drop of water at 20 °C in vapour with $x = 4$, against its radius. The upper line is the price of the edge, the lower one the gain of the inside. The thick line is their sum. It has a hill.
:::

For small $r$ the square is larger than the cube, so the cost wins. For large $r$ the cube wins. In between the sum of @fig:crv-hill-of-a-drop goes over a hill. This is the whole reason why clean air waits. Every drop has to climb first, and only behind the top does it roll down by itself.

Where is the top? There the slope is zero:

$$ \frac{\mathrm{d}\Delta G}{\mathrm{d}r} = 8\pi r\gamma - 4\pi r^2\,\frac{RT\ln x}{V_\mathrm{m}} = 0. $$ {#eq:crv-hill-slope}

::: theorem thm:crv-critical-nucleus (The critical nucleus) {lean="none: a sum of two powers with one highest point; a plan for a proof stands in the plan of the volume"}
In vapour with the relative pressure $x > 1$ the hill has its top at the radius
$$ r^* = \frac{2\gamma V_\mathrm{m}}{RT\ln x} = \frac{l_\mathrm{K}}{\ln x}, $$ {#eq:crv-critical-radius}
and its height is a third of the price of the edge there:
$$ \Delta G^* = \frac{4\pi r^{*2}\gamma}{3} = \frac{16\pi\gamma^3V_\mathrm{m}^2}{3\,(RT\ln x)^2}. $$ {#eq:crv-barrier}
A drop with the radius $r^*$ is called the **critical nucleus**. A smaller one tends to shrink, and a larger one tends to grow.
:::

*Where the third comes from.* Put $RT\ln x/V_\mathrm{m} = 2\gamma/r^*$ into @eq:crv-hill. The gain at the top is $\tfrac43\pi r^{*3}\times2\gamma/r^* = \tfrac83\pi r^{*2}\gamma$. The cost is $4\pi r^{*2}\gamma$. The difference is $\tfrac43\pi r^{*2}\gamma$.

*A second way.* @eq:crv-critical-radius is an old friend. Turn it round, and it says $\ln x = l_\mathrm{K}/r^*$. That is the Kelvin equation. It must be so: at the top the drop is in balance with the vapour. But it is a balance like that of a ball on a hill. One molecule more, and it goes on growing. One molecule less, and it goes back.

The birth of a new phase over such a hill is called **nucleation**. It does not need drops of water. Bubbles in a hot liquid, crystals in a solution and ice in a cloud all have to climb. T2 Chapter 11 tells the same story for crystals.

## Sixty-six molecules {#sec:crv-sixty-six}

::: example ex:crv-cloud (The nucleus at $x = 4$)
Clean air at 20 °C holds four times the vapour of flat water. How large is the critical nucleus, how many molecules has it, and how high is the hill? Use $\gamma = \qty{72.7}{mN/m}$ and $V_\mathrm{m} = \qty{18.05}{cm^3/mol}$.

*Radius.* $l_\mathrm{K} = 2\times0.0727\times1.805\times10^{-5}/(8.314\times293.15) = \qty{1.077e-9}{m}$. With $\ln4 = 1.386$ we get $r^* = \qty{0.777}{nm}$.

*Molecules.* One molecule takes up $\qty{0.02997}{nm^3}$. The nucleus has $\tfrac43\pi(0.777)^3 = \qty{1.96}{nm^3}$, so it has 66 molecules.

*Hill.* $\Delta G^* = \tfrac43\pi(0.777\times10^{-9})^2\times0.0727 = \qty{1.84e-19}{J}$. With $kT = \qty{4.05e-21}{J}$ this is $45\,kT$.

*Second way.* The gain for each molecule is $kT\ln4 = 1.386\,kT$, so 65.6 molecules gain $90.9\,kT$. The edge has $\qty{7.59}{nm^2}$ and costs $\qty{5.52e-19}{J} = 136.4\,kT$. The difference is $45.5\,kT$.
:::

::: figure fig:crv-nucleus-in-molecules {fig=p8-02-nucleus-in-molecules width=1}
Sixty-six molecules of water as a ball. With one more it tends to grow, and with one less it tends to fall apart. The molecules are drawn as small balls in a chance heap.
:::

| $x$ | $r^*$, nm | molecules | hill, $kT$ |
| ---------- | ---------- | ---------- | ---------- |
| 1.1 | 11.3 | 200,000 | 9600 |
| 2 | 1.55 | 525 | 182 |
| 3 | 0.98 | 132 | 72 |
| 4 | 0.78 | 66 | 45 |
| 5 | 0.67 | 42 | 34 |
| 6 | 0.60 | 30 | 27 |

Table: The critical nucleus of water at 20 °C. Computed with the tension of [@iapws2014] and the density of [@iapws1992].

Look at @fig:crv-nucleus-in-molecules and you see that the theory asks for much trust. A heap of 66 molecules has 50 of them at its edge. To speak of its "surface tension" is bold. The theory is still a good guide, as long as you ask it for the size of a thing and not for the last digit.

## A cliff {#sec:crv-a-cliff}

::: figure fig:crv-hill-against-pressure {fig=p8-02-hill-against-pressure width=1}
The height of the hill at 20 °C against the relative pressure. Near $x = 1$ it has no limit. The dashed lines show the share $e^{-\Delta G^*/kT}$ that belongs to a height.
:::

Who carries the drop over the hill? The molecules hit each other and stick for a moment, in twos and threes. By chance a heap may get larger and larger. P4 Chapter 6 gave us the price of chance: the share of heaps that reach the height $\Delta G^*$ goes with $e^{-\Delta G^*/kT}$. This is a small number with a great temper. At $x = 4$ the hill is $45\,kT$, and $e^{-45} = 3\times10^{-20}$. At $x = 2$ it is $182\,kT$, and $e^{-182}$ is $10^{-79}$.

To get a rate, multiply this share with the number of molecules that could begin and with the number of hits. We take the formula of Becker and Döring as a group of physical chemists wrote it down for water. They also give a factor that corrects it to what is measured [@kim2004nuclei].

::: figure fig:crv-why-a-cliff {fig=p8-02-why-a-cliff width=1}
How many drops are born in one cubic centimetre of clean air at 20 °C in one second. Each step on the vertical axis is a factor of $10^{10}$. The correction comes from measurements in colder vapour, so at 20 °C it is a guess.
:::

@fig:crv-why-a-cliff is not a slope, it is a cliff. With the correction we get $2\times10^{4}$ new drops for each cubic centimetre and second at $x = 4$. At $x = 3$ there are $2\times10^{-8}$, one drop in two years. At $x = 2$ you would wait far longer than the age of the universe. So there is nearly a sharp border. Below it nothing happens, above it everything happens at once. This is why one can speak of "the" relative pressure at which clean air makes a fog, although the theory has no border in it.

## Dust gives a start {#sec:crv-dust}

::: figure fig:crv-dust-gives-a-start {fig=p8-02-dust-gives-a-start width=1}
Two ways to become a drop. Left: from nothing, over the hill. Right: water covers a grain of dust, and the new drop is large from its first moment.
:::

Now the second question. Why does real air not wait? Because it is dirty. It always holds fine grains of dust, salt and smoke. A grain that water wets takes a layer of water, and then it looks like a drop from outside. Nobody had to build this drop from single molecules. It begins behind the top of the hill.

How large must a grain be? Turn the Kelvin equation around. In a cloud with 0.5 percent above 100 the radius that is just at home is $r^* = l_\mathrm{K}/\ln1.005$. With 1.077 nm at 20 °C this is 0.22 µm. A wet grain that is larger than this grows to a cloud drop. If the grain holds salt, an even smaller one will do, because salt lowers the vapour pressure of its water (@exr:crv-salt-in-a-drop). So the number of drops in a cloud is about the number of good grains, and it is not the water that decides it.

::: figure fig:crv-glass-of-sparkling-water {fig=p8-02-glass-of-sparkling-water width=1}
A glass of sparkling water. The bubbles do not begin just anywhere. They come one after the other from the same few places, where a small pocket of gas sits in a scratch or in a fibre.
:::

You can see the same thing in a glass. In @fig:crv-glass-of-sparkling-water the bubbles rise in strings, and each string has its fixed place at the wall. The gas would like to leave the water everywhere, but a new bubble has a hill as well. The smallest bubble that can grow has a radius of about 0.7 µm in a glass of beer [@ligerbelair2021]. With the tension of water its hill would be $\tfrac43\pi r^{*2}\gamma = \tfrac43\pi(0.7\times10^{-6})^2\times0.072 = \qty{1.5e-13}{J}$, or 36 million $kT$. No chance will ever carry a bubble over it. All the bubbles that you see come from pockets of gas that were already there, in scratches of the glass and in small fibres of paper or cloth. When a bubble leaves, some gas stays behind in the pocket and begins the next one.

So the rule is the same for clouds, drinks and crystals. A new phase begins where something spares it the first steps. When you see it begin always at the same place, look for a grain, a scratch or a fibre.

::: check chk:crv-cloud
1. The relative pressure goes up from 2 to 4 at 20 °C. By which factor does the critical radius change? And the hill?
2. Why is a heap of 30 molecules at $x = 4$ more likely to fall apart than to grow, although the change from vapour to liquid sets energy free?
3. Air over the sea holds few grains of dust, and air over a city holds many. Both have the same amount of water. Which cloud has the larger drops?
4. A glass has been washed and wiped dry with a cloth. A second one has been washed and has dried in the air without a cloth. Which one will show more strings of bubbles?
:::
