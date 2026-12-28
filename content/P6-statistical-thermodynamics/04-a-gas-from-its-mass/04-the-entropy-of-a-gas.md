---
title: The entropy of a gas
---

You have $q$ and you know how to make $Q$ from it. The rest is Chapter 3 once more. At the end stands the entropy of the litre of argon.

## From the sum to the entropy {#sec:mon-from-q}

::: derivation der:mon-sackur-tetrode (The entropy of a gas of single atoms) {lean="none: algebra with logarithms, on the approximation of Stirling for a large N"}
1. Take the logarithm of @eq:mon-no-names, with $\ln N! = N\ln N - N$:
$$ \ln Q = N\ln q - N\ln N + N = N\left(\ln\frac{q}{N} + 1\right). $$ {#eq:mon-ln-big-q}
2. The Helmholtz energy is $-kT\ln Q$ (@eq:prt-big-helmholtz):
$$ A = -NkT\left(\ln\frac{q}{N} + 1\right). $$ {#eq:mon-helmholtz}
3. The energy is $kT^2$ times the slope of $\ln Q$. In $\ln Q$ only $q$ knows the temperature. It grows as $T^{3/2}$, because $\Lambda$ falls as $1/\sqrt T$. The slope of $\tfrac32\ln T$ is $\tfrac32/T$, so
$$ U = \tfrac32NkT. $$ {#eq:mon-energy}
4. The entropy is $(U - A)/T$:
$$ S = Nk\left(\ln\frac{q}{N} + \frac52\right). $$ {#eq:mon-entropy}
:::

Step 3 gives a number that you know from P3: the kinetic energy of a gas (@eq:gas-kinetic). There it came from hits on a wall. Here it comes from points in a ball. The $N!$ played no part in it, for it does not change with the temperature. No heater can tell you if atoms have names. The entropy can.

The $\tfrac52$ has two parts. $\tfrac32$ is the energy, $U/T$. The 1 is what is left of the lost names.

::: law law:mon-sackur-tetrode (The formula of Sackur and Tetrode) {lean="none: the derivation before it"}
A mole of a gas of single atoms with the pressure $p$ has the entropy
$$ S_\mathrm{m} = R\left(\ln\frac{kT}{p\,\Lambda^3} + \frac52\right), \qquad \Lambda = \frac{h}{\sqrt{2\pi mkT}}. $$ {#eq:mon-sackur-tetrode}
It holds when the atoms feel each other little, when $q/N$ is large, and when each atom has only one state besides its flight.
:::

::: example ex:mon-argon (Argon with a pencil)
A mole of argon at 25 °C and 1 bar. @ex:mon-chairs has $q/N = 1.0056\times10^7$. The logarithm is 16.124. Then
$$ S_\mathrm{m} = \qty{8.3145}{J/(mol.K)}\times(\qty{16.124}{} + \qty{2.5}{}) = \qty{154.85}{J/(mol.K)}. $$
For the litre you need the number of moles: $1.6116/39.95 = 0.04034$. So its entropy is $0.04034\times154.85 = 6.25$ J/K. With one digit more in each step it is 6.246 J/K.

*Look back.* The mass went in, with the temperature, the pressure and three constants of nature. No heat was measured. And an error of one percent in the mass hardly matters. It changes the entropy by $\tfrac32R\times0.01 = 0.12$ J/(K mol).
:::

::: figure fig:mon-argon-steps {fig=p6-04-argon-step-by-step width=1}
The entropy of argon in five lines, from the mass of the atom to the mole.
:::

## What each factor does {#sec:mon-factors}

A logarithm turns factors into sums. So each change of the gas adds a fixed amount.

| Change | $q/N$ | Added to a mole, J/(K mol) |
| :-------------------------------- | :-------------: | -----------: |
| twice the mass | × 2.83 | 8.64 |
| twice the room, same temperature | × 2 | 5.76 |
| twice the temperature, same room | × 2.83 | 8.64 |
| twice the temperature, same pressure | × 5.66 | 14.41 |
| ten times the pressure | ÷ 10 | −19.14 |

Table: What a change does to the entropy of a gas of single atoms. The first one is $R\ln2^{3/2}$, the second $R\ln2$, and so on.

::: figure fig:mon-factors {fig=p6-04-what-each-factor-does width=1}
What is added when you double one thing. The twice as heavy atom has closer levels, the larger box has closer levels, and the hotter gas uses more of the old ones.
:::

::: example ex:mon-six-gases (Five gases on one line)
At 25 °C and 1 bar the formula gives:

| Gas | He | Ne | Ar | Kr | Xe |
| ------------------------- | -----: | -----: | -----: | -----: | -----: |
| Mass in u | 4.003 | 20.18 | 39.95 | 83.80 | 131.29 |
| Entropy in J/(K mol) | 126.15 | 146.33 | 154.85 | 164.09 | 169.69 |

You can check the last from the first. The mass is 32.8 times larger, so the entropy is larger by $\tfrac32R\ln32.8 = 43.5$ J/(K mol).

*Look back.* P3 showed you this line and could not say where it comes from (@sec:low-size). Now you know it. A heavy atom has more states below the same energy.
:::

::: figure fig:mon-against-mass {fig=p6-04-entropy-against-mass width=1}
The entropy of six gases of single atoms at 25 °C and 1 bar against the mass. The scale of the mass is a logarithm, so the formula is a straight line. All points are computed.
:::

::: figure fig:mon-change-the-gas {fig=p6-04-change-the-gas width=1 interactive=change-the-gas}
Entropy against temperature for helium, argon and mercury at 1 bar. In the moving figure you choose the mass, the temperature and the pressure.
:::

## The gas law as a gift {#sec:mon-gift}

You did not ask for the gas law, and it is here.

::: derivation der:mon-gas-law (The pressure of a gas) {lean="none: one derivative of a logarithm"}
1. The pressure is $kT$ times the slope of $\ln Q$ against the volume, at a fixed temperature (@eq:prt-pressure).
2. In @eq:mon-ln-big-q only $q$ knows the volume, and $q = V/\Lambda^3$. So $\ln Q = N\ln V$ and terms without $V$. The slope is $N/V$.
3. Then
$$ p = \frac{NkT}{V}. $$ {#eq:mon-gas-law}
:::

::: figure fig:mon-gift {fig=p6-04-gas-law-as-a-gift width=1}
From the number of states to the pressure. A room twice as large has twice as many states for each atom, and the pressure is the slope of the logarithm.
:::

Look at what is missing. There is no mass in the gas law, and no $h$. They were in $\Lambda$, and the slope against the volume did not see them. This is why all thin gases have the same law. It is also why people could find it long before anybody knew that a gas has levels.

## Is 154.85 a test? {#sec:mon-is-it-a-test}

You open a good table and look for argon. It says 154.845 J/(K mol), with a doubt of 0.003 [@janaf1998, p. 175]. Our formula gives 154.85. Is the formula proved?

No. Read the page of the table. It says how the number was made: from the mass of the atom, from the constants of nature, and from the levels of the electrons, which lie far too high to count at 25 °C. *It is the same calculation.* Even the doubt is only the doubt of the mass and of the constants. You compared the formula with itself.

::: figure fig:mon-is-it-a-test {fig=p6-04-is-154-a-test width=1}
Where the number in the table comes from. The two roads start at the same mass and go through the same formula.
:::

This is no trick of the people who made the table. They took the surer road. Heats have larger errors than the mass of an atom. But it means that a table can be right and still be no witness. **Is this a test?** Ask it each time when a theory and a table agree. You will need a number that was made with a heater, a balance or a pressure gauge, and without this formula. The next section has one.
