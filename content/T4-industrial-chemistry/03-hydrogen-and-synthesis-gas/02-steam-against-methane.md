---
title: Steam against methane
---

Methane is a quiet molecule. It has four strong bonds and no weak place. Steam is quiet as well. If you put both together, each of them stays what it is. And still this is the reaction that makes half of the hydrogen of the world.

## Two signs {#sec:rfm-two-signs}

::: definition def:rfm-steam-reforming (Steam reforming) {lean="none: a definition, with nothing to prove"}
**Steam reforming** is the reaction of a hydrocarbon with steam to hydrogen and carbon monoxide. For methane it is
$$ \ce{CH4 + H2O <=> CO + 3 H2} , \qquad \Delta H^\circ = \qty{+206.1}{kJ/mol} , \quad \Delta S^\circ = \qty{+214.6}{J/(K.mol)} . $$ {#eq:rfm-reforming}
:::

Look at the two signs, for the whole section is in them.

The heat has a plus. Six bonds of methane and water break, and the new ones do not pay for them. So each mole takes 206 kJ from outside.

The entropy has a plus, too. Two molecules go in, and four come out. More molecules of gas have more ways to spread.

These two pull in opposite directions. The heat votes for "stay", and the entropy votes for "go". In $\Delta G^\circ = \Delta H^\circ - T\,\Delta S^\circ$ the vote of the entropy is multiplied by the temperature. In the cold it hardly counts. In the heat it wins.

::: figure fig:rfm-two-signs {fig=t4-03-two-signs-two-lines width=1}
The Gibbs energy of two reactions against the temperature. In the grey part the products win, when each gas has 1 bar. The line of the shift belongs to Section 3.3.
:::

In @fig:rfm-two-signs the line of reforming begins at $+142$ kJ/mol and falls, by 21 kJ for each 100 degrees. Somewhere it must cross zero. Where?

::: proposition prop:rfm-turning (The turning temperature) {lean="none: a step from the definition of the Gibbs energy; the constant heat and entropy are an assumption"}
Suppose $\Delta H^\circ$ and $\Delta S^\circ$ of a reaction do not change with the temperature, and suppose they have the same sign. Then $K = 1$ at
$$ T_1 = \frac{\Delta H^\circ}{\Delta S^\circ} . $$ {#eq:rfm-turning}
If both are positive, the products win above $T_1$. If both are negative, they win below it. If the signs differ, there is no such temperature.
:::

The proof is one line. $K = 1$ means $\ln K = 0$, so $\Delta G^\circ = 0$, and $\Delta H^\circ = T\,\Delta S^\circ$.

::: example ex:rfm-where-it-turns (Where does it turn?) {assume="constant-H-S"}
*The question.* At which temperature does this reaction turn round?
$$ \ce{CH4(g) + H2O(g) <=> CO(g) + 3 H2(g)} $$

*The numbers.* $\Delta H^\circ = 206.1$ kJ/mol $= 206{,}100$ J/mol, and $\Delta S^\circ = 214.6$ J/(K mol).

*The division.*
$$ T_1 = \frac{\qty{206100}{}}{\qty{214.6}{}} \ \text{K} = \qty{960}{K} = \qty{687}{\degree C} . $$

*The other reaction.* The shift of the next section has $-41.2$ kJ/mol and $-42.1$ J/(K mol). This gives 979 K or 705 °C, and it wins *below* this temperature.

*Look back.* Two numbers from a table, one division, and you know that this plant needs a fire. No experiment was needed. Take care with the units: heats come in kJ and entropies in J, and a slip there puts you at one kelvin.
:::

::: figure fig:rfm-where-it-turns {fig=t4-03-where-it-turns width=1 interactive=rfm-where-it-turns}
Four pairs of signs. Two of them have a turning temperature. In the moving version you set the heat and the entropy, and the line turns.
:::

How far can you trust this number? It is a rough guide. Heat and entropy change a little with the temperature, because hot gases take up heat, and three hydrogen and one carbon monoxide take up more than methane and steam. When one counts this, $K = 1$ comes at about 619 °C, almost 70 degrees earlier. The data lab at the end of this chapter goes a part of this way with you. The direction stays the same, and so does the lesson: in a warm room nothing, in a red-hot tube nearly all. From here on, all curves count the heat capacities, and also that these change with the temperature [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026].

## How much is left? {#sec:rfm-left}

$K = 1$ does not mean "half of it". How much methane reacts depends on the pressure and on the steam as well. Here is the law:
$$ K = \frac{p_{\mathrm{CO}}\; p_{\mathrm{H_2}}^3}{p_{\mathrm{CH_4}}\; p_{\mathrm{H_2O}}} \cdot \frac{1}{(p^\circ)^2} , \qquad p^\circ = \qty{1}{bar} . $$ {#eq:rfm-law}
Four pressures stand above the line and two below it. If you press the whole gas to twice the pressure, the top grows 16 times and the bottom 4 times. The fraction has become four times too large, and the reaction must run back until it fits again. *Pressure harms reforming.*

::: figure fig:rfm-methane-left {fig=t4-03-methane-left width=1}
The share of the methane that has reacted when the gas has come to rest, for three pressures. The three squares are the numbers of the example.
:::

So in the question at the beginning of the chapter it is the tube with 25 bar that has more methane left. At 1 bar and 850 °C you look for the rest of the methane in vain: it is less than one part in a thousand. At 25 bar 20 percent are still there (@fig:rfm-methane-left).

If your answer was "the same, because $K$ is the same", you were half right. $K$ *is* the same in both tubes. It depends on the temperature and on nothing else. But the same $K$ allows different mixtures, and the pressure chooses among them.

::: example ex:rfm-tube-at-25-bar (A tube at 25 bar)
*The question.* One mole of methane and three moles of steam come to rest at 850 °C and 25 bar. A program has solved @eq:rfm-law together with the law of the shift: 0.802 mol of the methane has reacted, and 0.311 mol of carbon dioxide is there. What is in the gas? Does it fit $K = 524$?

*The moles.* Methane: $1 - 0.802 = 0.198$. Carbon atoms that reacted: 0.802, and 0.311 of them are carbon dioxide, so carbon monoxide is 0.491. Each methane that reacted gave 3 hydrogen, and each carbon dioxide one more: $3 \times 0.802 + 0.311 = 2.717$. Steam: $3 - 0.802 - 0.311 = 1.887$. The sum is 5.604 mol.

*The pressures* are the shares times 25 bar: 0.883 bar of methane, 8.418 of steam, 2.190 of carbon monoxide and 12.12 of hydrogen.

*The law.*
$$ \frac{\qty{2.190}{} \times \qty{12.12}{}^3}{\qty{0.883}{} \times \qty{8.418}{}} = 525 . $$
It fits.

*Other temperatures.* The same sum gives 56 percent at 750 °C, 80 percent at 850 °C and 89 percent at 900 °C.

*Look back.* A mixture that you did not compute yourself can still be checked by you, with four numbers and one line. Do this with every program.
:::

What helps, if the pressure must stay? Two things. The first is heat, as the curves show. The second is steam. It stands below the line in @eq:rfm-law, so more steam pushes more methane over.

::: figure fig:rfm-steam-helps {fig=t4-03-steam-helps width=1 interactive=rfm-steam-helps}
The same share against the moles of steam for one mole of methane, at 25 bar. In the moving version you set the steam, the temperature and the pressure.
:::

The number on the lower axis is called the *steam to carbon ratio*, S/C. From 1 to 2 it wins 19 percent of the methane, from 4 to 5 only 5 (@fig:rfm-steam-helps, the line for 850 °C). Each mole of steam has to be boiled and heated, so one stops where the next mole costs more than it brings. Plants take 2.5 to 3 [@wikipediasteamreforming2026].

## Tubes in a fire {#sec:rfm-tubes}

Now you can guess the machine. It has to bring 206 kJ to every mole of methane, at 850 °C, without letting the fire touch the gas. An encyclopedia gives 800 to 900 °C and 20 to 30 bar as the usual range [@wikipediasteamreforming2026].

::: figure fig:rfm-tubes {fig=t4-03-tubes-in-a-furnace width=1}
A furnace, cut open, and one tube drawn larger. The gas inside never meets the flame outside. The picture shows an idea and has no scale.
:::

The gas goes through many narrow tubes, and flames burn between them (@fig:rfm-tubes). Why narrow ones? The heat must come through the wall. A thin tube has much wall for little gas. The wall is the difficult place: it is hotter than the gas, it has 25 bar on its inner side, and even good steel slowly stretches there over the years. *The metal of the tube, and not the equilibrium, says how hot a reformer may be.*

Inside the tube lie small rings of a ceramic with nickel on them. The rings have holes, so that the gas gets through and finds much surface.

::: figure fig:rfm-ring-of-nickel {fig=t4-03-ring-of-nickel width=1}
What the nickel does, drawn as an idea. The hydrogen atoms leave the carbon one by one, and an oxygen atom from water takes it away.
:::

Methane cannot break into its parts in one jump, not even at 850 °C. On nickel it comes apart in small steps (@fig:rfm-ring-of-nickel). A hydrogen atom moves over to the metal, then the next one, until the carbon atom sits there bare. Then an oxygen atom from water picks it up, and carbon monoxide flies off. The nickel is free again. How such a surface works in detail is the subject of volume T5.

But what if no oxygen atom comes? Then the bare carbon stays. A second one sits down beside it, and a third.

::: figure fig:rfm-carbon-on-ring {fig=t4-03-carbon-on-the-ring width=1}
A ring with enough steam and a ring with too little. The black coat covers the nickel, and the gas finds no way through.
:::

This is the second reason for the steam. It keeps the nickel clean (@fig:rfm-carbon-on-ring). With too little steam a coat of carbon grows, and the tube gets blocked [@wikipediasteamreforming2026]. A blocked tube gets no fresh gas to cool it, and its wall gets too hot. So the graph of @fig:rfm-steam-helps does not tell the whole story. A ratio of 1.5 may look cheap there, and it can cost a tube.

## Why press at all? {#sec:rfm-press}

Here is the odd thing. Pressure harms the reaction, and every plant presses. Are the engineers wrong?

::: figure fig:rfm-why-pressure {fig=t4-03-why-high-pressure width=1}
Two ways to a gas with 25 bar. The upper bars are the least work for one mole of methane, and the lower ones are the share that reacts at 850 °C.
:::

Ask who comes next. Ammonia, methanol and a refinery all want hydrogen under pressure. Somebody has to press, so the question is only *when*. Before the reaction there is 1 mol of methane, and the pipe often brings it with pressure already. The water is pressed as a liquid, and this costs next to nothing. After the reaction there are 4 mol of hydrogen. To press one mole of a gas from 1 to 25 bar takes at least $RT \ln 25 = 8.0$ kJ at 25 °C, whichever gas it is. So before the reaction it costs 8 kJ, and after it 32 (@fig:rfm-why-pressure).

There is a second reason: a gas at 25 bar needs a twenty-fifth of the room. The tubes, the vessels and the pipes get smaller.

What is lost is repaired with heat and with steam. *A plant does not look for the best equilibrium. It looks for the best sum.* You will meet the same thought in Chapter 4, with the opposite sign.

::: check chk:rfm-reforming
1. A reaction has $\Delta H^\circ = +120$ kJ/mol and $\Delta S^\circ = +150$ J/(K mol). At which temperature does it turn, and on which side do the products win?
2. Read from @fig:rfm-methane-left: how much methane reacts at 700 °C and 25 bar? Which temperature gives the same share at 1 bar?
3. A friend says: "A better catalyst would let more methane react at 850 °C." What do you answer?
4. Name the two things that steam does in the tube.
:::
