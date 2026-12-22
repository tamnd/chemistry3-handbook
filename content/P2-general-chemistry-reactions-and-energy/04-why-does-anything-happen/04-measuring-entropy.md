---
title: Measuring entropy
---

Nobody can count the arrangements in a glass of water. But you can warm the water, and each joule that goes in at a known temperature adds a known amount of entropy. So we measure entropy as you measure the water in a bucket that you fill yourself: start with it empty and add up what goes in. For this we need two things, an empty bucket and a careful sum.

## The start is at zero kelvin {#sec:why-from-zero}

Cool a crystal. Its packets of energy leave, one after the other, and with each packet the number of ways gets smaller. At 0 K the last packet is gone. If the crystal is perfect, each atom sits in its own place, and there is one way to do that. With $W = 1$ the entropy is $k_\mathrm{B}\ln 1 = 0$.

::: law law:why-third-law (The third law of thermodynamics) {evidence=lab:why-ice-entropy lean="none: a law of nature"}
The entropy of a perfect crystal goes to zero when its temperature goes to 0 K.
:::

This gives the scale of entropy a true zero. Enthalpy has nothing like it. In Chapter 3 we had to choose a zero for $\Delta_\mathrm{f}H^\circ$, and we gave it to the elements. The entropy of iron is not zero at room temperature, and the table says so.

## Adding up the heat {#sec:why-adding-up}

You cool a piece of ice as far as you can, hang it in a vacuum so that no other heat comes in, and warm it with a small electric heater. You know the energy of the heater, and a thermometer in the ice shows the rise. The energy for one mole and one kelvin is the [molar heat capacity]{.idx} $C_{p,\mathrm{m}}$, in J/(mol K). It is the heat capacity of Chapter 3 for one mole. In 1936 William Giauque and John Stout did this with ice from 15 K up to the melting point [@giauque1936]. We could not read their table, because the paper is not open. We use a formula instead that was fitted to the measurements of many laboratories, and theirs are among them [@iapws2009; @feistel2006]. @fig:why-ice-heat-capacity shows it.

::: figure fig:why-ice-heat-capacity {fig=p2-04-ice-heat-capacity width=0.8}
The heat capacity of ice, from the formula of [@iapws2009]. The points are values of the formula every ten kelvin, and not single measurements. A value of the formula at one temperature can be wrong by about 2 percent. Below 15 K the curve is dashed: there the formula follows a law of theory, $C_{p,\mathrm{m}} \propto T^3$.
:::

Near 0 K ice takes in almost no heat. Its atoms take energy in packets of a fixed size, and in the cold a packet is too large to be had. Diamond is so stiff that its packets are large even at room temperature.

Now add up. Take the step from 200 K to 210 K. In the middle of it $C_{p,\mathrm{m}}$ is \qty{28.89}{J/(mol K)}, so the ice takes in \qty{288.9}{J/mol}. By @eq:why-heat-over-t its entropy goes up by $\qty{288.9}{J/mol}/\qty{205}{K} = \qty{1.41}{J/(mol K)}$. This is the dark strip in @fig:why-cp-over-t. Its width is the step in temperature, and its height is $C_{p,\mathrm{m}}/T$. Put all the strips side by side, make them as thin as you like, and their sum is the area under the curve:

$$ S(T) - S(0) = \int_0^{T} \frac{C_{p,\mathrm{m}}}{T}\,\mathrm{d}T. $$ {#eq:why-area}

If $C_{p,\mathrm{m}}$ is the same all the way from $T_1$ to $T_2$, you do not need a drawing. The area is

$$ \Delta S = C_{p,\mathrm{m}} \ln \frac{T_2}{T_1}. $$ {#eq:why-warming}

::: figure fig:why-cp-over-t {fig=p2-04-cp-over-t width=1}
The entropy of ice as an area. One strip of ten kelvin adds 1.41 J/(mol K), and all of them up to 273 K add 37.95. The corner below 15 K, where theory stands in for a measurement, has 0.30.
:::

::: example ex:why-water-from-below (Water at 25 °C, from below)
Three steps lead from ice near 0 K to water at 25 °C. The ice warms up to its melting point, which gives the area \qty{37.95}{J/(mol K)}. It melts, which gives \qty{21.99}{J/(mol K)}, as in @ex:why-ice. The water warms up with $C_{p,\mathrm{m}} = \qty{75.29}{J/(mol K)}$ [@wagman1968], which by @eq:why-warming gives
$$ \qty{75.29}{J/(mol K)} \times \ln\frac{\qty{298.15}{K}}{\qty{273.15}{K}} = \qty{6.59}{J/(mol K)}. $$
The sum is
$$ \qty{37.95}{J/(mol K)} + \qty{21.99}{J/(mol K)} + \qty{6.59}{J/(mol K)} = \qty{66.53}{J/(mol K)}. $$
:::

@fig:why-entropy-steps goes on to the vapour. A gas has far more room than a liquid, so far more ways, and the jump at the boiling point is the largest step of all.

::: figure fig:why-entropy-steps {fig=p2-04-entropy-steps width=0.8}
The entropy of one mole of water at normal pressure, from 0 K to 400 K. It grows while the water warms up, and it jumps where the water melts and boils. The jump at 373 K is five times as high as the one at 273 K. It is computed from the heat at 25 °C, with heat capacities that stay the same. The curve does not start at zero, and the next pages say why.
:::

## Something is missing {#sec:why-ice-keeps}

A result is worth more when a second way leads to it. For water there is one, and it comes from above. The vapour is a gas of single molecules. The light that they take in shows the sizes of the packets with which they turn and vibrate, and from these sizes the number of ways can be computed. Here the entropy comes from a count and no thermometer is read. A. R. Gordon did this in 1934, and his number is \qty{188.81}{J/(mol K)} for the vapour at 25 °C and 1 bar [@feistel2006, section 3; changed from calories and from 1 atm].

::: example ex:why-water-from-above (Water at 25 °C, from above)
Vapour that stands above water at 25 °C has a pressure of only \qty{3.170}{kPa} [@iapws1992]. So the vapour first spreads out from 1 bar, which is 100 kPa, to this pressure. As in @ex:why-two-flasks, more room gives more entropy:
$$ R \ln\frac{\qty{100}{kPa}}{\qty{3.170}{kPa}} = \qty{28.70}{J/(mol K)}. $$
Then it turns into water and gives out \qty{44.01}{kJ/mol} at 298.15 K, so it loses \qty{147.61}{J/(mol K)}. What stays is
$$ \qty{188.81}{J/(mol K)} + \qty{28.70}{J/(mol K)} - \qty{147.61}{J/(mol K)} = \qty{69.90}{J/(mol K)}. $$
:::

From below we found 66.53 and from above 69.90. The two should agree, and they differ by \qty{3.37}{J/(mol K)}. Can the heater and the thermometer explain that? Giauque and Stout gave about \qty{0.2}{J/(mol K)} as the uncertainty of their sum [@feistel2006, section 4.2], and the gap is about 15 times as large. Or take the 2 percent of @fig:why-ice-heat-capacity and let every value be wrong to the same side. Then the area moves by 0.76, which is still less than a quarter of the gap. The way from below counts only what the ice takes in on the way up. If the ice still has more than one arrangement at 0 K, the sum misses it.

In 1935 Linus Pauling said what the ice keeps [@feistel2006, section 3]. In ice each oxygen atom has four others around it, and on each line between two of them sits one hydrogen atom. It is nearer to one end than to the other. Each oxygen atom has two hydrogen atoms near it, which are its own, and two that are far. Many patterns obey this rule, and @fig:why-residual-entropy shows a piece of one.

::: figure fig:why-residual-entropy {fig=p2-04-residual-entropy width=1}
Oxygen atoms are red, hydrogen atoms are white. (a) Each line has one hydrogen atom, and each oxygen atom has two of them near. In real ice the four lines point to the corners of a tetrahedron, but the count is the same. (b) Of the 16 ways to place the atoms on four lines, these six have two near and two far.
:::

::: derivation der:why-residual (The entropy that ice keeps) {lean="none: an estimate, which takes the oxygen atoms as independent"}
Take $N$ molecules of water in ice. Each has four lines and shares each of them with a neighbour, so there are $2N$ lines. A hydrogen atom has two places on its line. Without the rule that makes $2^{2N} = 4^N$ ways.

Now look at one oxygen atom. Its four lines have $2^4 = 16$ patterns, and six of them obey the rule. So we keep the fraction $6/16$ for each of the $N$ atoms:
$$ W = 4^N \left(\tfrac{6}{16}\right)^N = \left(\tfrac{3}{2}\right)^N. $$
For one mole the entropy is
$$ S = R \ln\tfrac{3}{2} = \qty{3.37}{J/(mol K)}. $$ {#eq:why-residual}
:::

This is the entropy that was missing. The count treats the oxygen atoms as if they did not depend on each other. A more careful count gives 3.41 [@iapws2009]. So the ice of the laboratory is not the perfect crystal of the third law. When it freezes, the hydrogen atoms stay in one of the many patterns, and in the cold they cannot move to change it. Such an entropy is called a [residual entropy]{.idx}.

Is this a fair test of $S = k_\mathrm{B}\ln W$? Our own sum is not a clean one. The people who made the ice formula also gave it the entropy of liquid water from a table, so the formula knew a part of the answer [@feistel2006, table 5]. But in 1974 another laboratory measured the heat again, and between its sum from below and the count from above $3.4 \pm 0.2$ was missing [@feistel2006, section 3]. Pauling's count needs no heater. You draw dots on lines and count to six, and you get 3.37. That is a strong reason to trust the counting of ways.

## Reading the table {#sec:why-standard-entropies}

The entropy of one mole of a substance at a pressure of 1 bar is its [standard entropy]{.idx} $S^\circ$. Tables give it at 25 °C, with the residual part included. For water they have \qty{69.91}{J/(mol K)} [@wagman1968] and, in a table of 1989, $69.95 \pm 0.03$ [@cox1989].

@fig:why-standard-entropies has a pattern that you can use without a table. A gas has much more entropy than a solid or a liquid of similar particles. A large molecule has more than a small one, because it has more ways to vibrate and to turn. A stiff solid such as diamond has little.

::: figure fig:why-standard-entropies {fig=p2-04-standard-entropies width=1}
Standard entropies at 25 °C in J/(mol K) [@wagman1968]. The gases have the most. In each group the entropy grows down the list, and so do the size and the mass of the particles, with few exceptions.
:::

For a reaction you take the entropies of the products and subtract those of the reactants, each times its number in the equation, as with the enthalpies in Chapter 3. The elements do not drop out here, because their entropy is not zero.

::: example ex:why-limestone-entropy (A stone that gives off a gas)
Burning lime means heating limestone until it falls apart. The mineral of limestone is calcite, and cr stands for a crystal:
$$ \ce{CaCO3(cr, \text{calcite}) -> CaO(cr) + CO2(g)}. $$
With the values of @fig:why-standard-entropies the entropy changes by
$$ \Delta S^\circ = (\qty{39.75}{} + \qty{213.74}{} - \qty{92.9}{})\ \unit{J/(mol K)} = \qty{160.6}{J/(mol K)}. $$
Most of it belongs to the gas. When you see more moles of gas on the right side than on the left, you can expect $\Delta S^\circ > 0$ before you open a table.
:::

One warning belongs to ions in water. You cannot measure one ion without a partner, so the table gives $\ce{H+}$ the value zero and compares the others with it. That is why $\ce{Mg^2+}$ has $-138.1$ in the table. The minus sign comes from this comparison, and from the water that the ion holds in place around it. No pure substance has an entropy below zero.

::: check chk:measuring-entropy
1. A mole of water warms up from 25 °C to 100 °C. By how much does its entropy go up?
2. The enthalpy of formation of iron is zero, and its standard entropy is 27.28 J/(mol K). Why is only one of them zero?
3. Guess the sign of $\Delta S^\circ$ for $\ce{N2(g) + 3 H2(g) -> 2 NH3(g)}$. Then compute it with 191.61, 130.68 and 192.45 J/(mol K).
4. A crystal is made of rods. Each rod can lie in two directions, and in the cold it cannot turn. What entropy does a mole of it keep at 0 K, if the directions are random?
:::
