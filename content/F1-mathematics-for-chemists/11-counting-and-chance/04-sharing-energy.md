---
title: Sharing energy
---

Five atoms share five packets of energy. What do you expect to find: one packet on each atom? It is the fair way. You find it in one look out of 126.

Nature has nothing against fairness. But there is only one way to be fair, and there are 125 ways not to be.

You know the packets from @sec:why-packets. An atom in a solid takes up its energy of vibration in packets of one size, and so does a bond that swings. We call anything that can hold such packets a *place*. We also take over the assumption @mod:why-equal-arrangements: all ways to share the same total energy are equally likely. The rest is counting.

## Five packets, five places {#sec:cha-five-packets}

How do you count the ways without a list? Write them as a row of signs. A dot is a packet, and a bar is the step to the next place. In @fig:cha-quanta-share four of the ways have their rows below them.

::: figure fig:cha-quanta-share {fig=f1-11-quanta-share width=1}
Four of the 126 ways to share five packets among five places. Below each is the same way as a row: five dots, and four bars between the five places.
:::

Each way is one row, and each row is one way. A row has nine signs, and four of them are bars. So this is the question of the marks on places from the start of the chapter, and @eq:cha-ways answers it:
$$ W = \frac{9!}{4!\,5!} = 126. $$

@fig:cha-quanta-count sorts the 126 ways into kinds.

::: figure fig:cha-quanta-count {fig=f1-11-quanta-count width=1}
The seven kinds of sharing and the number of ways of each. The richest place stands first. The even sharing is the last one, and it has a single way.
:::

Now look at one place only, say the first. How often does it have nothing? Then the other four hold all five packets, and they can do so in 56 ways. How often does it have all five? Then the others hold nothing, and for this there is one way. *A place that takes much leaves little to arrange for the rest.* The whole list is 56, 35, 20, 10, 4 and 1, which adds up to 126. @fig:cha-quanta-bars has it in percent, beside a common guess.

::: figure fig:cha-quanta-bars {fig=f1-11-quanta-bars width=1}
The chance to find 0 to 5 packets on one place when five places share five. (a) A common guess. (b) The count over all 126 ways.
:::

The most common number of packets on a place is not the mean. It is zero. The mean is one packet, and 44 % of the places have none.

::: pitfall pit:cha-poor (They want to be low)
"Most of them are at the bottom because low energy is stable." This sounds like chemistry, and it is wrong here. The total energy is fixed. If one place goes down, another one goes up. No place has a preference. An empty place is common because it leaves more ways to all the others.
:::

## A hundred places {#sec:cha-hundred-places}

Let us watch it happen. @fig:cha-quanta-shuffle starts with 100 places and one packet on each. At each pass the program draws two places, and the first gives a packet to the second, if it has one. The program does not care who is rich.

::: figure fig:cha-quanta-shuffle {fig=f1-11-quanta-shuffle width=1}
One hundred packets on 100 places, simulated with the seed 3. A pass moves one packet from one place to another, both drawn by chance. White places are empty.
:::

The fair start is gone after a hundred passes, and it does not come back. It is one way of $4.5\times10^{58}$. After ten thousand passes 50 places are empty, 27 have one packet and 8 have two. The mean over many such squares is a half, a quarter and an eighth. The packets go on moving, and every number in the squares changes. Only the *pattern* stays.

An exact count agrees: 49.7, 25.1, 12.6 and 6.3 %. Each step up costs a factor of about one half. A row with a fixed factor is an exponential, and on a logarithmic axis it is a straight line, as in @fig:cha-quanta-exponential.

::: figure fig:cha-quanta-exponential {fig=f1-11-quanta-exponential width=1}
One thousand places. (a) One packet for each place on average. (b) The same crowd, a richer one with 3 packets for each place, and a poorer one with a third of a packet, on a logarithmic axis. The numbers at the lines are the packets for each place.
:::

The rich crowd keeps ¾ at each step, and the poor one keeps only ¼. So the slope of the line says how rich the crowd is. We have a word for this. We say how *hot* it is.

## Where the exponential comes from {#sec:cha-exponential}

Why is the factor the same at each step? Because the crowd is large. Think of one place, and call all the others the store, as in @fig:cha-store.

::: figure fig:cha-store {fig=f1-11-store width=1}
One place takes 0, 1, 2 or 3 packets from a large store. Each packet lowers the number of ways of the store by the same factor $x$. Here $x$ is one half, as for one packet on each place.
:::

::: derivation der:cha-boltzmann (The price of energy)
1. Let the place take one packet. The store now has fewer ways. Call the factor $x$, so that $W_0$ becomes $x\,W_0$.
2. Let it take a second one. The store is so large that one packet less does not change its state. So the factor is $x$ again, and $x^2\,W_0$ ways are left. After $j$ packets there are $x^j\,W_0$.
3. All ways of the whole are equally likely, and the place holds its $j$ packets in one way only. So the chance to find $j$ packets on it goes as $x^j$.
4. What is $x$? The store gives away the energy $E$ as heat, at the temperature $T$. By @eq:why-heat-over-t its entropy falls by $E/T$. By @eq:why-boltzmann the entropy is $k_\mathrm{B}\ln W$. So $\ln W$ falls by $E/(k_\mathrm{B}T)$, and $W$ gets the factor $\mathrm{e}^{-E/(k_\mathrm{B}T)}$.
5. The chance of one arrangement of a molecule that costs the energy $E$ is therefore
$$ P \propto \mathrm{e}^{-E/(k_\mathrm{B}T)}. $$ {#eq:cha-boltzmann}
:::

::: lean der:cha-boltzmann
**A computer checked this.** Lean checked the counting in steps 1 to 3, first for a store that is not large. When $N$ places share $q$ packets, there are $\binom{N+q-1}{q}$ ways. One more packet on a place that holds $j$ of them changes its chance by the factor $\frac{q-j}{q-j+N-2}$. So in a small store the factor changes a little with $j$. Then Lean let the store grow, with $m$ packets for each place on average. The chance of $j$ packets comes to $x^j(1-x)$ with $x = \frac{m}{m+1}$. It also checked that a row with one fixed factor from each value to the next is an exponential. Step 4 is physics and went in as it is: the entropy is $k_\mathrm{B}\ln W$, and it falls by $E/T$.
:::

This is the [law of Boltzmann]{.idx}. Look at what went into it: a large store with one temperature, and a count. Nothing was said about what the molecule is. It may be an atom in a crystal, a swinging bond or a flying molecule, and the store may be the water around it. That is why one formula stands in so many chapters. You have met it in @eq:gas-tail and in the law of Arrhenius, @eq:fas-arrhenius. Volume P5 is built on it.

The slope of a crowd now has its name as well. A place with packets of the size $E$ has $x = \mathrm{e}^{-E/(k_\mathrm{B}T)}$, so a rich crowd is a hot one. And if you know the packet and count the places, you can read the temperature. No thermometer has to touch the crowd.

Two limits. The formula is for *one* arrangement of the molecule. If several have the same energy, count them all, as @eq:gas-maxwell does with its factor $v^2$. And the store must be large. With five packets the factors were $\frac{35}{56}$, $\frac{20}{35}$, $\frac{10}{20}$, $\frac{4}{10}$ and $\frac14$. They fall, because each packet made this small store much poorer.

## How far up the ladder? {#sec:cha-ladder}

The formula compares two energies. One is $E$, and the other is $k_\mathrm{B}T$. For one mole the second one is $RT$, which is 2.48 kJ/mol at 25 °C. A level that lies one $RT$ higher has 37 % as many molecules. At 2.3 $RT$ it is a tenth, and at 4.6 $RT$ a hundredth.

::: example ex:cha-iodine (Which bonds swing?)
The packet of the bond in $\ce{I2}$ has 2.551 kJ/mol, and that of the bond in $\ce{N2}$ has 27.87 kJ/mol [@huberherzberg2026]. How many molecules have at least one packet at 25 °C?

For iodine $x = \mathrm{e}^{-2.551/2.479} = 0.357$. The shares are 1, $x$, $x^2$ and so on, divided by their sum. This sum is $1/(1-x)$, so 64.3 % have no packet, and 35.7 % have one or more.

For nitrogen $x = \mathrm{e}^{-27.87/2.479} = 0.000013$. Of a million molecules 13 have a packet.

*Look back.* A share of $x$ has one packet or more. This is no accident: it is the ladder without its lowest rung, and that is the same ladder again, with the factor $x$. We took all packets of one bond as equal. The real ones of iodine get smaller by about 0.6 % at each step.
:::

@fig:cha-boltzmann-levels shows both bonds as ladders, with one packet from rung to rung.

::: figure fig:cha-boltzmann-levels {fig=f1-11-boltzmann-levels width=1 interactive=boltzmann-levels}
One hundred molecules on the ladder of their vibration, by @eq:cha-boltzmann. A dot is a molecule. The first rung of nitrogen is out of reach for a crowd at 25 °C.
:::

At 600 K the dots of iodine have climbed, but the lowest rung stays the fullest. It is so at every temperature. More heat makes the rungs more equal, and it never turns the order round.

For nitrogen the ladder might as well not exist. When the gas gets a little warmer, the bonds cannot take the energy, and it goes into flight and tumbling.

And if the levels lie closer together than those of iodine? @fig:cha-one-curve has all cases on one curve.

::: figure fig:cha-one-curve {fig=f1-11-one-curve width=1}
The number of molecules on the upper of two levels, divided by the number on the lower one, against the distance $E$ of the levels. The points are for 25 °C. Below about 0.01 $k_\mathrm{B}T$ the two are nearly equal, and above 5 $k_\mathrm{B}T$ the upper one is nearly empty.
:::

::: example ex:cha-spins (Thirty-two in a million)
The nucleus of a hydrogen atom has two levels in a magnet. In a field of 9.4 T their distance is $h\nu$ with $\nu = \qty{400}{MHz}$, and that is \qty{2.65e-25}{J} [@codata2022]. How unequal are they filled at 25 °C?

At 25 °C $k_\mathrm{B}T$ is $4.12\times10^{-21}$ J, and the ratio is $E/(k_\mathrm{B}T) = 6.44\times10^{-5}$. For so small a number $\mathrm{e}^{-u}$ is $1 - u$. Of a million nuclei 500,016 are on the lower level and 499,984 on the upper one. The surplus is 32.

*Look back.* An NMR spectrometer sees only the surplus. All the rest cancels in pairs. That is one reason why it needs more sample than a mass spectrometer, and why its magnets are so strong.
:::

::: check chk:sharing-energy
1. Three places share three packets. How many ways are there? What is the chance that the first place is empty?
2. In the last square of @fig:cha-quanta-shuffle you find a place with many packets. Is there something special about it? What will you see there after another ten thousand passes?
3. A crowd has $x = \tfrac12$. How many times as many places have no packet as have three? Which share has three or more?
4. A reaction needs molecules above 40 kJ/mol. By what factor does $\mathrm{e}^{-E/(RT)}$ grow from 298 K to 308 K? And for 80 kJ/mol?
5. You want 64 surplus nuclei in a million and not 32. Name two different ways to get them.
:::

The chances of this section fall from the first bar on. Those of the coins rise to a top and fall again on both sides. Is there one curve behind all the hills, as there is one behind all the slopes?
