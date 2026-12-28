---
title: A few electrons and their places
---

Silicon has a full band and a gap of 1.12 eV. By the last section it should be silent, and close to the lowest temperature it is. But you do not live there. At 300 K the atoms shake, and now and then one shake is large enough to lift an electron over the gap.

## A pair, not one {#sec:mse-pairs}

What does the electron leave behind? An empty seat in a band that was full. So *two* things change (@fig:mse-pair). Above, one electron has an ocean of free seats. Below, a crowd of electrons has got one free seat, and now this crowd can move too.

::: figure fig:mse-pair {fig=m2-08-one-pair-is-made width=1}
Warmth lifts one electron over the gap. Two things can move now, the electron above and the empty seat below.
:::

Think of a full row in a cinema with one empty seat at the left end. The neighbour moves over. Now *his* seat is empty, and the next one moves over. Each person has moved by one seat to the left. The empty seat has walked through the whole row to the right (@fig:mse-hole).

::: figure fig:mse-hole {fig=m2-08-hole-walks-the-other-way width=1 interactive=hole-walks-the-other-way}
Eight seats and seven electrons. The electrons step to the left, and the empty seat goes to the right. In the moving picture you make the steps.
:::

You could follow all the electrons of the row. It is much shorter to follow the empty seat. The seat moves against the electrons, so it moves as a positive charge would. This is so useful that the empty seat got a name of its own.

::: definition def:mse-electron-hole (Electron hole) {concept=electron-hole lean="none: a definition of a word, with nothing to prove"}
An **electron hole** is an empty seat in a band that is nearly full. In a current it moves like a particle with the charge $+e$. It is no particle that you could take out of the crystal, and it is no missing atom.
:::

Electrons in the conduction band and electron holes in the valence band are together called *carriers*, because they carry the current. In physics books you find only "hole". We keep the long name, because in this volume a hole is a place between balls.

## Why the half {#sec:mse-why-half}

How many pairs are there? The price of one pair is the whole gap, $E_\mathrm{g}$. By the rule of Boltzmann (@eq:cha-boltzmann) you would write a factor $\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. That is wrong by a 2 in the exponent, and with these exponents a 2 is no small matter.

::: derivation der:mse-half (Where the 2 comes from) {lean="none: an argument with a balance of two rates, which is a model and not a theorem"}
Pairs are made all the time, and pairs vanish all the time (@fig:mse-why-two).

*Making.* One jump makes one pair and costs the whole gap. So pairs are made at a rate
$$ r_\text{made} = a\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}. $$

*Vanishing.* An electron falls back when it meets an electron hole. With $n$ electrons and $p$ electron holes in each cubic centimetre, the rate of such meetings is
$$ r_\text{gone} = b\,n\,p. $$

*Balance.* When nothing changes any more, the two rates are equal, so $np = (a/b)\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. In a pure crystal each electron above has left one empty seat below, so $p = n$ and $np = n^2$. Take the square root:
$$ n \propto \mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}. $$ {#eq:mse-carriers}

*Back.* The 2 is there because *one* payment makes *two* carriers. The factors $a$ and $b$ change with the temperature too, but slowly, and we leave them out.
:::

::: figure fig:mse-why-two {fig=m2-08-why-the-two width=1}
Making a pair needs one jump over the whole gap. To vanish, two must find each other.
:::

You know this kind of root from chemistry. When a weak acid falls apart into two pieces, the root of a constant comes in for the same reason: one thing goes away and two come.

::: example ex:mse-factor-at-room (Three stones at 300 K)
*How small is the factor $\mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}$ for germanium (0.665 eV), silicon (1.12 eV) and diamond (5.47 eV)?*

*Measure the gap in units of $2k_\mathrm{B}T$.* At 300 K this unit is $2 \times 0.02585 = 0.0517$ eV. Germanium has 12.9 units, silicon 21.7 and diamond 105.8.

*Take the exponential.* That gives $2.6 \times 10^{-6}$, $3.9 \times 10^{-10}$ and $1.1 \times 10^{-46}$.

*Compare with a count.* In silicon at 300 K, a cubic centimetre has about $10^{10}$ electrons in the conduction band [@wikipediachargecarrierdensity2026; @wikipediadoping2026]. It also has $5 \times 10^{22}$ atoms, so there is one such electron for five million million atoms. The factor counts seats close to the edge of the band, and $10^{10}/(3.9 \times 10^{-10})$ says that there are $2.6 \times 10^{19}$ of them.

*Back.* Take the same number of seats for diamond. Then one electron needs $1/(2.6 \times 10^{19} \times 1.1 \times 10^{-46}) = 3.5 \times 10^{26}$ cubic centimetres. That is a diamond with a third of the volume of the Earth. The little current that a real diamond lets through has other reasons, such as foreign atoms.
:::

## Ten degrees {#sec:mse-ten-degrees}

Now we can explain the trick from the start of the chapter.

::: example ex:mse-ten-degrees (From 300 to 310 K)
*How many times more carriers has a pure solid after ten degrees?*

*Write the ratio.* In a ratio all that we left out goes away:
$$ \frac{n(T_2)}{n(T_1)} = \exp\!\left[\frac{E_\mathrm{g}}{2k_\mathrm{B}}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]. $$

*The bracket.* $1/300 - 1/310 = 1.075 \times 10^{-4}$ for each kelvin.

*Silicon.* $1.12/(2 \times 8.617 \times 10^{-5}) = 6499$ K. The exponent is $6499 \times 1.075 \times 10^{-4} = 0.699$, and the factor is 2.0.

*The others.* Germanium gets 1.5, and diamond gets 30.

*Back.* The larger the gap, the stronger the answer to warmth. That sounds as if diamond were the winner. But 30 times nothing is still nothing.
:::

A measured table says the same. Near 20 °C the resistivity of silicon falls by 7.5 percent for each degree, and that of germanium by 4.8 percent [@wikipediaresistivityphysics2026]. Our formula gives 7.6 and 4.5 percent. For one line of algebra that is not bad.

## The metal goes the other way {#sec:mse-opposite}

And copper? It has one free electron for each atom, cold or hot. Warmth cannot add any, because nothing was missing. What warmth does change is the way of each electron. The atoms shake more, and an electron runs a shorter stretch before it is thrown off its course. That stretch is its *free path* (@sec:met-drift). So a hot metal has the same number of carriers, and each of them gets less far.

A current needs both, many carriers and a long free path. @fig:mse-two-lines shows the two apart.

::: figure fig:mse-two-lines {fig=m2-08-two-lines-that-cross width=1 interactive=two-lines-that-cross}
Number of carriers, free path and conductivity, each as a multiple of its value at 300 K. The free path falls as $1/T$ in both, which is a rule of thumb. In the moving picture you change the temperature and the gap.
:::

In germanium the free path also gets shorter. Between 200 and 500 K it falls by a factor of 2.5. In the same stretch the number of carriers grows 100,000 times. Nobody notices the 2.5.

So *hot means better* is a rule for one of the two kinds only, and "everything moves faster" is not the reason. It is the number that grows.

This gives the best test for a metal. Do not ask how well the solid conducts. Ask what it does when you warm it. The single number can deceive you, because conductivities run over an enormous range (@fig:mse-powers). From fused quartz to silver it is a factor of $5 \times 10^{25}$. The width of an atom, times this factor, is half a light year.

::: figure fig:mse-powers {fig=m2-08-twenty-five-powers width=1}
Conductivities of twelve solids at 20 °C [@wikipediaresistivityphysics2026]. Each step on the line is a factor of ten. Those of silicon and germanium are for clean crystals.
:::

We write the conductivity as $\kappa$. Most papers on solids write $\sigma$ for it. Its unit is siemens for each metre, S/m. In graphite it matters how you hold the piece: along the sheets it conducts about 700 times better than across.

## Straight on log paper {#sec:mse-log-paper}

There is a neat way to see a gap. Take the logarithm of @eq:mse-carriers:
$$ \ln n = \text{constant} - \frac{E_\mathrm{g}}{2k_\mathrm{B}}\cdot\frac{1}{T}. $$ {#eq:mse-log}

Plot $\ln n$ against $1/T$, and you get a straight line. Its slope is $-E_\mathrm{g}/2k_\mathrm{B}$. A steep line is a large gap (@fig:mse-log-paper). It is the same trick as with the rate of a reaction in @law:fas-arrhenius, only that the energy is now half a gap.

::: figure fig:mse-log-paper {fig=m2-08-straight-on-log-paper width=1}
The factor $\mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}$ of three solids with one net. Powers of ten go up, and $1/T$ goes to the right, so the hot side is on the left. All lines begin at 1.
:::

So a thermometer and a meter for the current are enough to measure a gap. You need no light and no picture of the atoms. In @lab:mse-gap-from-heat you do it with numbers of real germanium.

::: check chk:mse-metal-or-not
::: figure fig:mse-check-metal {fig=m2-08-check-metal-or-not width=1}
Two solids are warmed. The conductivity of each is 1 at 300 K.
:::

1. Which curve in @fig:mse-check-metal is a metal, and what falls in it, the number of carriers or the free path?
2. A pure solid has a gap of 1.0 eV, another one of 2.0 eV. Both are warmed from 300 to 310 K. In which one does the number of carriers grow by the larger factor? Which one has more carriers afterwards?
3. "In silicon there are as many electron holes as electrons in the conduction band." Why is this true for a pure crystal?
4. Why do we need the free path for the metal but can nearly forget it for germanium?
:::
