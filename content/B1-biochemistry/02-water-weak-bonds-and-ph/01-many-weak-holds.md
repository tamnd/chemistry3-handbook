---
title: Many weak holds
---

Somebody breaks an egg into a hot pan. In a minute the clear part turns white and firm, and no cooling makes it clear again. The egg white is a solution of proteins, and each of them is a chain folded into a ball. Heat has undone the folding, and the loose chains have caught each other. Did the heat break the chains? It did not. A C-C bond costs about 350 kJ/mol, and a pan has far too little for that. So whatever held the balls in shape was something weaker than a bond. What was it?

You met the candidates one by one in *Chemistry 3.0*, Volume P1. Here they are together, because in a cell they act together.

::: figure fig:wat-five-forces {fig=b1-02-five-forces-one-page width=1}
Five ways in which two groups can hold on to each other in water, each with small molecules or atoms and with the distance between the atoms that matter. The broken lines are pulls and not bonds. In the last frame there is no line, because nothing pulls: the two oily molecules stay together because of the water around them. The pale clouds in the first and the last frame show the real size of the molecules. Shapes and distances are to scale inside each frame, the last frame is drawn smaller than the others, and the pairs are placed by hand.
:::

*Contact.* Any two molecules that touch pull on each other, because their electron clouds lean together (@sec:clouds-that-lean). Two argon atoms give 1.2 kJ/mol at the best distance, 0.38 nm. One such contact is nothing. But a large molecule has thousands of them.

*Hydrogen bond.* A hydrogen on O or N points at a lone pair of the neighbour, and the two heavy atoms are about 0.3 nm apart. Depending on the place, it is worth 6 to 30 kJ/mol [@bionumbershbond2026].

*Charge and dipole.* A charged group turns the water around it, and each of these water molecules is held by tens of kilojoules. @ex:sti-ion-in-water found 59 kJ/mol for the first one.

*Two charges.* A plus and a minus attract each other. The strength depends more than anything else on what lies between them. We compute it in a moment.

*Oil in water.* Two oily groups in water stay together, although they pull on each other no more than they pull on water. This is the odd one out, and it has @sec:why-oil-hides to itself.

## What is weak? {#sec:wat-what-is-weak}

Weak compared with what? The molecules of a warm liquid hit each other all the time, and the size of these kicks is given by $RT$. At 25 °C it is 2.48 kJ/mol, and at 37 °C it is 2.58 kJ/mol. A hold of much less than $RT$ is shaken open at once. A hold of many $RT$ stays closed for a long time.

There is a handy step between the two. If a hold is worth 5.7 kJ/mol, it is closed ten times as often as open. With 11.4 kJ/mol it is a hundred times, and with 17.1 a thousand times. This is $RT \ln 10$ at 25 °C, and you will use it more often than any other number of this chapter.

::: figure fig:wat-field {fig=b1-02-field-weak-forces width=1}
The weak forces and a C-C bond on one scale. Each step to the right is a factor of ten. The grey line marks the kicks of the heat, $RT$ at 25 °C. The bars show the range that one finds for different molecules and places. The bar of two charges runs from water to the inside of an oil. A dot is one value from the text.
:::

@fig:wat-field shows a wide empty space between the weak holds and the C-C bond. Life at 37 °C stands on the left side of this space. There a hold can open and close again within a tiny part of a second, and no chemical reaction is needed.

## Water weakens charges {#sec:wat-water-weakens}

Two charges at a distance $r$ have the energy

$$ E = \frac{\qty{1389}{kJ/mol}}{\varepsilon_\mathrm{r}} \times \frac{1}{r}, \qquad r \text{ in Å}. $$ {#eq:wat-coulomb}

This is the law of Coulomb for one plus and one minus elementary charge, for one mole of such pairs. It is the size of the energy, and the sign is minus because they attract each other. New here is the number $\varepsilon_\mathrm{r}$ below the line, the *relative permittivity*. It says how many times the matter between and around the charges weakens the pull. In a vacuum it is 1. Water has 78.4 at 25 °C, and hexane, an oil, has 1.9 [@wikipediapermittivity2026].

Why is it so large for water? Each molecule of water is a small dipole. Around a plus charge the oxygen ends turn inward, and around a minus charge the hydrogen ends do. So each charge wears a coat of the opposite sign, and from outside hardly anything is left of it. A molecule of hexane has no ends that could turn.

::: example ex:wat-coulomb (Two charges in water and in a protein)
A group with a plus charge and a group with a minus charge are 3.0 Å apart, which is 0.30 nm. What is their pull worth in water, and what where the permittivity is 4?

*Solution.* In water it is $1389/(78.4 \times 3.0) = 5.9$ kJ/mol. Where the permittivity is 4, it is $1389/(4 \times 3.0) = 116$ kJ/mol.

*Check.* The distance is the same, so the ratio must be $78.4/4 = 20$, and $116/5.9 = 20$. In water the pair is worth hardly more than the 5.7 kJ/mol for one factor of ten. Measured pairs of small ions in water give 5 to 6 kJ/mol, nearly the same for all kinds [@wikipediasaltbridge2026]. That our simple formula hits this number so well is partly luck, as you will see.
:::

So the answer to the question at the start of the chapter is 20 times. In an oil with a permittivity near 2 it would be 40 times.

::: figure fig:wat-weakens {fig=b1-02-water-weakens-charges width=0.95}
The pull between one plus and one minus charge against their distance, computed with @eq:wat-coulomb for three surroundings. The grey line is $RT$ at 25 °C. In water the curve falls below it at 0.7 nm. In an oil the pair would feel each other over many times that distance.
:::

Read the *range* from @fig:wat-weakens. In water, two charges that are 0.7 nm apart are worth one $RT$, and further away they hardly notice each other. In oil that distance would be 28 nm. Water does two things: it makes the pull small, and it makes it short.

Now the limits of the formula, because it looks more exact than it is. The permittivity is a property of a large amount of matter. At 0.3 nm no molecule of water fits between the two charges, so what does 78.4 mean there? And the 4 for the protein is a common choice and no constant of nature. Dry powders of protein have 2 to 4. A charged group that was put into the core of a protein behaved as if the number there were 12, and an X-ray picture showed why: some water had followed it in [@dwyer2000]. With 12 the pair of our example is worth 39 kJ/mol. So take from the example the *direction* and the rough size, and leave the digits.

There is one more thing that 116 kJ/mol does not tell. Before two charges can meet inside a protein, both must leave the water, and they lose the coats that they wore there. That costs much, often more than the pair gives back. This is why most charged groups stay outside.

## The trade of a hydrogen bond {#sec:wat-trade}

The same care is needed for hydrogen bonds. A hydrogen bond of 20 kJ/mol between two parts of a chain sounds like a strong hold. But where were these two parts before? They were in water, and each of them had a hydrogen bond *with water*. The chain gives up two of these, forms one inside, and the two freed water molecules form one with each other. Two are broken and two are made.

$$ \text{part}\cdots\text{water} + \text{part}\cdots\text{water} \longrightarrow \text{part}\cdots\text{part} + \text{water}\cdots\text{water} $$

The gain is what is left over, and it is often only a few kilojoules, with either sign. So in water a hydrogen bond says less about *how strongly* things are held and more about *how they fit*. A group that is buried without a partner has lost its bond with water and got nothing for it, and this is expensive. A chain folds so that hardly any group is left without a partner. Chapter 4 builds its two great patterns out of this rule.

## Why a hundred weak ones win {#sec:wat-hundred}

A few kilojoules here and a few there: how can this hold a ball of thousands of atoms together for hours?

Take a hook that you invent for the purpose. It is worth 6 kJ/mol when it is closed. At 25 °C the ratio of closed to open is $e^{6/2.48} = 11$, so one time in 12 you find it open. It is a poor hook. Now put a hundred of them in a row, like the small hooks of a tape. At any moment about eight are open somewhere. But the two sides part only when *all* are open at once.

$$ \qty{0.082}{}^{100} = 10^{-109} $$

Compare this with one strong bond of 350 kJ/mol. The same sum gives $e^{-350/2.48} = 10^{-61}$. By this count the row of poor hooks is the safer one, by far.

::: figure fig:wat-velcro {fig=b1-02-velcro-of-many width=1}
Left, one strong hold. Right, a row of weak ones, of which a few are open at each moment. Below each stands the chance to find everything open at once. The hooks and their 6 kJ/mol are invented for this page.
:::

The number itself means nothing that you could ever wait for. What matters are two other things. First, the row can be *opened on purpose*. Pull at one end, and the hooks go one after another, each for a small price. A strong bond has no such end. Second, the row is touchy. Make each hook only 5 percent weaker, 5.7 instead of 6 kJ/mol. One hook hardly shows it. For the whole row it is 30 kJ/mol, and that is a factor of 180,000. This is why the egg white does not soften slowly like butter. A few degrees more, a bit of acid, and all of the holds give way together.

Where does this count stop being right? It treats each hook as free from the others. In a real molecule an open hook is likely to have an open neighbour, because the two parts are further apart there. The odds are then not $0.082^{100}$. But both conclusions stay: a row is far safer than its hooks, and a small change in each hook is a large change for the row.

::: check chk:many-weak-holds
1. @fig:wat-find shows two molecules side by side and five marked contacts. Name the force at each of them.
2. A hold is worth 17 kJ/mol. How many times more often is it closed than open at 25 °C?
3. Two charges are 5 Å apart in water. Is their pull larger or smaller than $RT$?
4. In water, a chain forms a hydrogen bond of 20 kJ/mol between two of its parts. Why does this not make the fold 20 kJ/mol more stable?
:::

::: figure fig:wat-find {fig=b1-02-check-find-the-forces width=0.9}
Two parts of large molecules side by side in water, with five marked places A to E. Charges are written with their sign.
:::
