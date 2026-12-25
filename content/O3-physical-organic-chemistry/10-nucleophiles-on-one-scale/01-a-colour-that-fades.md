---
title: A Colour That Fades
---

How do you measure the speed of a meeting? You need to see one of the partners, and you need to see it go. So look for a cation with a strong colour.

## Six cations of one family {#sec:may-family}

Take a carbon atom with a plus, and put two benzene rings on it. This is the diphenylmethyl cation. The rings help the carbon atom to carry its charge, and because the electrons can move over the whole ion, it takes up visible light. The solution has a colour.

::: figure fig:may-family {fig=o3-10-family-of-cations width=1}
Six cations of one family, from the hottest to the calmest. Each has the same centre. Only the groups at the far ends of the rings differ. The number under each ion is its $E$, which gets its meaning in Section 10.2.
:::

The group of Mayr built its scale on such ions. Look at @fig:may-family and ask why. What changes from the first to the last ion, and what stays the same?

The groups at the far ends of the rings change. An oxygen atom there gives electrons into the ring, and a nitrogen atom gives more. So the plus is spread better and better, and the ion becomes calmer. But the place where a partner attacks is the carbon atom in the middle, and there nothing has changed: the same two rings, the same hydrogen atom, the same room. A partner that comes in sees a different *hunger* and the same *door*. That is what one wants from a row of test partners. With other groups at the door, one would measure two things at once.

::: figure fig:may-turn {fig=o3-10-cation-with-two-rings-turn width=1 interactive=cation-with-two-rings-turn}
The simplest ion of the family. The two rings would like to lie flat, but two of their hydrogen atoms are in the way of each other. So each ring turns a little, like the blade of a propeller. In the web edition you can turn it and look at the open carbon atom from both sides.
:::

## From the colour to a constant {#sec:may-trace}

When a partner gives its electron pair to the carbon atom, that atom has four neighbours. The two rings no longer talk to each other through it, and the colour is gone. So the light tells you how much of the cation is left ([[absorbance]]).

::: figure fig:may-three-views {fig=o3-10-three-views-fading width=1}
One event in three views. The eye sees a colour that goes. The particles meet, and the carbon atom gets its fourth neighbour. The symbols are two lines: one for the pair, and one for the rate.
:::

The partner is there in large excess, so its concentration hardly changes. You know this trick from P4 (@def:fad-isolation). The rate then has the shape of the first order,
$$ r = k_\mathrm{obs}\,[\text{cation}], \qquad k_\mathrm{obs} = k\,[\text{partner}] + k_0. $$ {#eq:may-kobs}
Here $k$ is what we want, the constant of the second order for this pair. The small rest $k_0$ is what the cation does without the partner, with the solvent for example.

::: figure fig:may-trace {fig=o3-10-colour-against-time width=1}
A model of one run: a curve computed with $k_\mathrm{obs} = 5.3$ s⁻¹ and a little noise from a computer. After each 0.13 s, half of the colour that was left is gone. The run is over in the time that you need to read this line.
:::

One run gives one $k_\mathrm{obs}$. It cannot tell you which part of it belongs to the partner. How do you find out? Change the concentration, and look whether $k_\mathrm{obs}$ follows. In a paper of 2012 the group showed such a set of five runs with a cation of a different family [@mayr2012].

::: figure fig:may-kobs {fig=o3-10-constant-against-partner width=1}
Five runs, one line. The points were read from a picture in the paper of 2012, so each may be off by about 0.2 s⁻¹. The slope is the constant of the pair.
:::

::: example ex:may-constant (From five runs to one constant)
*In @fig:may-kobs the partner has 0.010, 0.015, 0.020, 0.025 and 0.030 mol/L, and $k_\mathrm{obs}$ is 5.4, 7.7, 10.8, 13.2 and 15.7 s⁻¹. How large is $k$?*

*Solution.* The slope is what @eq:may-kobs calls $k$. From the first point to the last one it is $(15.7 - 5.4)/0.020 = 515$. A line through all five points gives $522 \pm 13$ L/(mol s), and the authors print 523.

*Check.* The line should start near zero, because the solvent does not touch this cation much. It starts at $0.1 \pm 0.3$ s⁻¹. That agrees with zero.
:::

What would have proved the picture wrong? A line that bends, for instance. If the partner formed a pair with the cation first and then thought about it, the points would level off at high concentration. They do not, so there is no sign of such a rest on the way. (That is all they say. Chapter 5 has more about steps that hide.)

## A clock for each speed {#sec:may-clocks}

The pair of the example was half done after 0.04 to 0.13 s. Many pairs are far slower, and many are far faster. Does one machine measure them all?

::: figure fig:may-machines {fig=o3-10-which-machine-for-which-speed width=1}
From a clock on the wall to an instrument for a millionth of a second, on one line. The bars show for which half-lives each way is good. The borders are rough.
:::

No. If the half-life is minutes, an ordinary spectrometer and a clock are enough. For a tenth of a second one needs a stopped flow, which mixes in about a thousandth of a second (@def:jum-stopped-flow). For a millionth of a second no mixer is quick enough, and one needs instruments that watch an ion from the moment when it appears. The group used all of these ways, and the shortest runs of the paper of 2012 took place on the scale of millionths and billionths of a second [@mayr2012].

There is a cheaper trick, too. Do you see it in @eq:may-kobs? If a run is too fast, take less of the partner. Half the concentration doubles the half-life. But this helps for two or three powers of ten and no more, because soon there is too little of the partner to be in excess.

::: figure fig:may-check-trace {fig=o3-10-check-trace width=1}
Two model runs with one cation and one partner, for @chk:may-trace.
:::

::: check chk:may-trace
1. Read the two half-lives in @fig:may-check-trace. Which run had more of the partner, and how many times as much?
2. In run 1 the partner had 0.020 mol/L. How large is $k$?
3. A line of $k_\mathrm{obs}$ against the concentration starts at 4 s⁻¹ and not at zero. Give two things that this can mean.
4. Why is it good for the scale that the groups of @fig:may-family sit at the far ends of the rings?
:::
