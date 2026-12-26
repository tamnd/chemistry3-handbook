---
title: Lift a Proton
---

## What a pump must do {#sec:rsp-pump}

A fall of 0.39 V is worth 75 kJ/mol. If nobody uses it, it becomes heat, as in a flame. The chain uses it. Its machines carry H⁺ through the wall, from inside to outside, *against* the crowd that is already there.

::: definition def:rsp-proton-pump (Proton pump) {lean="none: a definition, with nothing to prove"}
A **proton pump** is a machine in a membrane that takes up H⁺ on one side and lets it go on the other side, against its tendency to flow back. It needs a process that pays. In the respiratory chain electrons pay that fall to a higher potential. In a leaf light pays, and in other pumps ATP pays.
:::

How do you build one? Think of a lock on a canal, with two gates. A ship goes in below, the lower gate closes, the water rises, and the upper gate opens. Which rule must the keeper never break? *Never both gates open at once!* Then all the water of the upper canal runs down, and no ship gets anywhere.

::: figure fig:rsp-three-things {fig=b2-10-three-things-a-pump-does width=1}
What a pump does: take up on one side, turn, let go on the other side. The place for the H⁺ is never open to both sides.
:::

A proton pump has the same three duties (@fig:rsp-three-things).

1. **Take up inside.** A group in the protein must hold the H⁺ firmly, though there are few H⁺ in the water. In the language of B1 it needs a high $pK_\mathrm{a}$ now.
2. **Turn.** The way to the inside closes, and the way to the outside opens.
3. **Let go outside.** The same group must now hold the H⁺ *loosely*, though many H⁺ are waiting there. Its $pK_\mathrm{a}$ must be lower than before.

A fall of an electron must drive the change between 2 and 3. An electron is a charge. When it comes near, a neighbour holds its H⁺ more firmly, and when it leaves, less firmly. You know this from amino acids: a charge beside a group moves its $pK_\mathrm{a}$. So an electron that hops can pull a proton along, if the gates close at the right moment.

## Two ways to do it {#sec:rsp-two-ways}

The chain has two quite different answers. @fig:rsp-two-ways has them side by side.

::: figure fig:rsp-two-ways {fig=b2-10-two-ways-to-lift width=1}
Left, a carrier takes H⁺ on one side and gives it away on the other. Right, a protein changes its shape around an H⁺.
:::

**A carrier brings it.** Remember what Q does. It takes two H⁺ with its two electrons, and it lets them go when it gives the electrons away (@eq:rsp-q). Now let one machine fill Q near the *inner* face of the wall, and let another machine empty $\ce{QH2}$ near the *outer* face. Then each round brings two H⁺ across, and no gate is needed. The whole art lies in the *places*.

**A protein changes its shape.** Complex I and Complex IV do it in this way. In Complex I the electrons run down a long arm that stands in the inner room. The H⁺ go through the other arm, which lies in the wall.

::: figure fig:rsp-long-arm {fig=b2-10-long-arm width=1}
The arm of Complex I that stands in the matrix, as a thread through 3480 amino acids (6ZK9, from sheep). In it the flavin and the clusters. The numbers are the hops in Å, from edge to edge. The arm in the wall is not in this file.
:::

@fig:rsp-long-arm is measured, not invented [@kampjut2020]. From the flavin to the seventh cluster it is seven hops: 5.8, 10.7, 10.2, 8.3, 13.3, 9.1 and 10.2 Å. All of them are shorter than 14 Å, the limit for such a hop [@martinmatyushov2017]. There is an eighth cluster on the other side of the flavin, 11.8 Å away, and it is not on the road.

And where is the worth of the fall set free? The clusters stand at about −250 mV, and only the last one stands at −150 mV. Then comes Q. So the large drop comes at the very end, when Q takes the electrons [@kampjut2022]. The pumping places lie in the wall, up to 200 Å away from there! Something must carry the push over this distance. Most groups think that the protein opens and closes, and that charges in a long row shift from one to the next. How this goes in detail is still debated.

::: remark rem:rsp-open-question (A place where the book has to stop)
For Complex IV there are two proposals, and they have been argued about for 30 years. They differ in the way that the pumped H⁺ takes through the protein. A review of 2023 says that the matter is under serious debate [@shimada2023]. So we tell you what goes in and what comes out, for that is measured. We do not draw a mechanism as if it were known.
:::

## Two rounds of Q {#sec:rsp-q-round}

Complex III has the clever version of the first way. It has *two* places for Q, one near the outer face and one near the inner face. And it does something odd with the two electrons of $\ce{QH2}$: it sends them in different directions.

::: figure fig:rsp-q-goes-round {fig=b2-10-q-goes-round width=1 interactive=q-goes-round}
Two rounds of Q at Complex III. In each round one $\ce{QH2}$ gives two H⁺ to the outside, one electron to cytochrome *c*, and one electron back through the wall. On the site you go through it step by step, and the count is beside it.
:::

*First round.* A $\ce{QH2}$ arrives at the outer place. It lets two H⁺ go to the outside. One electron goes down to a cytochrome *c*. The other one crosses the wall to the inner place, over two haems. There an empty Q takes it and waits, half loaded.

*Second round.* Another $\ce{QH2}$ arrives at the outer place and does the same. Again two H⁺ go out, and one electron goes to a second cytochrome *c*. The other electron crosses the wall, too. The waiting Q now has two electrons. It takes two H⁺ *from inside* and becomes a full $\ce{QH2}$ again.

Now add it up. Two $\ce{QH2}$ went in and one came back. So the sum has only one:

$$ \ce{QH2} + 2\,\text{cyt}\,c\,(\ce{Fe^3+}) + 2\,\ce{H+}_\text{inside} \longrightarrow \ce{Q} + 2\,\text{cyt}\,c\,(\ce{Fe^2+}) + 4\,\ce{H+}_\text{outside} . $$ {#eq:rsp-three}

Four H⁺ outside for one $\ce{QH2}$! Without the second round there would be two [@wikipediaoxphos2026]. The trick costs a detour of one electron, and it doubles the harvest.

## Ten for one {#sec:rsp-ten}

Each machine has its count, always for two electrons.

::: figure fig:rsp-ten-protons {fig=b2-10-ten-protons width=1}
The protons for one pair of electrons. One column counts H⁺ that appear outside, and the other one counts charges that cross the wall.
:::

- Complex I: four.
- Complex III: four.
- Complex IV: two.
- Complex II: none. Its fall of 7.7 kJ/mol cannot pay for any.

That makes ten for each NADH. A pair that comes in from succinate misses Complex I, so it gets six. These numbers are measured, and they are the ones that most reviews use today [@wikipediaoxphos2026]. The books of the whole chain are

$$ \ce{NADH} + \ce{H+} + \tfrac{1}{2}\,\ce{O2} + 10\,\ce{H+}_\text{inside} \longrightarrow \ce{NAD+} + \ce{H2O} + 10\,\ce{H+}_\text{outside} . $$ {#eq:rsp-books}

::: figure fig:rsp-map {fig=b2-10-map-chain width=1}
The map of the volume, with the streets of this chapter. Ten H⁺ stand outside for each NADH.
:::

## Can it pay? {#sec:rsp-can-it-pay}

::: example ex:rsp-can-it-lift (Can each fall lift its protons?)
To move one mole of H⁺ out costs about 17.4 kJ in a mitochondrion at work. (Chapter 11 explains the number. Take it as given today.) Can each of the three falls pay for its H⁺?

*Solution.* Divide each worth by 17.4 kJ/mol.

| Machine | Worth | Pays for | H⁺ that appear outside |
| --- | ---: | ---: | ---: |
| Complex I | 75.3 kJ/mol | 4.3 | 4 |
| Complex III | 34.7 kJ/mol | 2.0 | **4?** |
| Complex IV | 110.0 kJ/mol | 6.3 | 2 |

Complex III pays for two and delivers four. Is that a gift?

*Check.* No. The 17.4 kJ are mostly the price of moving a *charge* through the wall. So count charges and not H⁺. At Complex III four H⁺ appear outside. But two of them came out of $\ce{QH2}$, and their two *electrons* went inwards through the wall. Two electrons in are worth as much as two charges out. Not four charges cross, but two. At Complex IV it is the other way round. Two H⁺ go out. In addition two electrons come from the outer side and meet two H⁺ from the inner side. So four charges cross.

| Machine | Charges | Price | Left over |
| --- | ---: | ---: | ---: |
| Complex I | 4 | 69.6 kJ/mol | 5.7 kJ/mol |
| Complex III | 2 | 34.8 kJ/mol | about 0 |
| Complex IV | 4 | 69.6 kJ/mol | 40.4 kJ/mol |
| all | 10 | 174 kJ/mol | 46 kJ/mol |

Now each line can pay.
:::

Look at the last column. Complexes I and III work close to the balance. They could nearly run backwards, and Complex I really does it when somebody pushes hard enough [@kampjut2022]. Complex IV has 40 kJ/mol left. So it runs in one direction only, and it pulls the whole chain with it. If you were to build a chain, would you not put the waste at the end, too?

::: example ex:rsp-ten-protons (What the wall keeps)
How large a part of the worth of NADH is held in the ten H⁺? And how large is it for succinate?

*Solution.* For NADH it is $10 \times 17.4 = 174$ of 220 kJ/mol, that is 79 percent. From succinate to oxygen the fall is $0.82 - 0.03 = 0.79$ V, or 152 kJ/mol. Six H⁺ hold 104 kJ/mol, that is 69 percent.

*Check.* The rest, 46 and 48 kJ/mol, becomes heat. The two numbers are nearly equal. That is what you should expect: the loss sits at Complex IV, and both roads go through it. Succinate has another 7.7 kJ/mol at Complex II that lift nothing, and it is spared the loss of 5.7 kJ/mol at Complex I.
:::

One warning belongs here. The falls are standard values, and the 17.4 kJ are a value of a working mitochondrion. We put both into one sum. It shows the size of things and no more. In a cell the rungs move (@sec:nad-real-potential).

::: check chk:rsp-pumps
@fig:rsp-check-pumps shows four pumps that somebody has drawn.

1. Which of them would really pump?
2. What does the one with two open gates do?
3. A pump works well, and the electrons stop. What should its gates do?
:::

::: figure fig:rsp-check-pumps {fig=b2-10-check-pumps width=1}
For @chk:rsp-pumps. Four drawings of a pump. H⁺ is crowded outside, at the top.
:::
