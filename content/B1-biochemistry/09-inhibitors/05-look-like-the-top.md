---
title: Look like the top
---

Many good brakes have an odd look. They resemble neither the substrate nor the product. They look like something that is half finished.

This is history and chemistry. Questions about a medicine belong to a doctor or a pharmacist. This section compares drawings and constants, and it gives no advice.

## What does an enzyme hold best? {#sec:inh-hold-best}

In Chapter 7 an enzyme made a reaction fast by lowering the hill between substrate and product. Say it in another way. The pocket holds the molecule *at the top of the hill* better than it holds the substrate. If it held the substrate best, the substrate would lie in a hole of energy, and the climb would be longer.

So the pocket is made for a shape that lives for less than a millionth of a millionth of a second. You cannot buy that shape. But suppose that there is a *stable* molecule with the same form, and with the same charges at the right places. The pocket would hold it firmly, and nothing would happen to it. It would be a brake, and a strong one [@wikipediatransitionanalog2026]. Such a molecule is called a *transition state analog*. Our own name for it is "a copy of the top".

No copy is perfect. A real top has bonds that are half made and half broken, and no stable molecule has those. A copy gets some of the shape and some of the charge.

## A sugar enzyme and its copy {#sec:inh-sugar-copy}

When a cell takes a sugar apart, two pieces with three carbons come out, and an enzyme turns one of them into the other. It is called *triose phosphate isomerase*, and Chapter 14 will need it. Its substrate has a phosphate at one end, which is a good handle, and a C=O group at the other. The enzyme takes a hydrogen ion from a carbon beside this C=O. For a moment two carbons and their oxygens lie flat, with a minus charge spread over them. Then the hydrogen ion goes back to another place.

Now take *phosphoglycolate*. It has the same phosphate handle, and at the other end a carbon with two oxygens, flat, with a minus charge spread over them. You see both in @fig:inh-check-copy. It has no hydrogen that the enzyme could take. So it sits there and does nothing.

How well does it sit? For one form of this enzyme $K_\mathrm{M}$ is 0.25 mmol/L and $K_\mathrm{I}$ of phosphoglycolate is 0.055 mmol/L [@hegazy2023]. A smaller number means a firmer seat, so the copy wins by a factor of 4.5. But be careful with such a sentence, for two reasons. $K_\mathrm{M}$ is not always the strength of holding (@mis:mmk-km-is-holding). And most of this substrate has taken up a water molecule and does not fit into the pocket. If you count only the small part that fits, its $K_\mathrm{M}$ is 0.012 mmol/L, and the copy no longer wins. The paper gives both numbers, and an honest page has to do so too.

## A statin on the seat {#sec:inh-statin}

In the early 1970s Akira Endo in Japan looked for a molecule that slows down the making of cholesterol. He studied about 6000 substances. Three of them, all from one mould on a sample of rice, slowed the enzyme [@wikipediaendo2026]. They were the first of a family that is called *statins* today [@endo2010].

The enzyme that they slow has a long name, *HMG-CoA reductase*. Its substrate has five carbons in a row and a sixth one on the side. One end is an acid, and the other end is a C=O group on a sulfur atom, which carries a large helper molecule. The enzyme brings a hydrogen with its two electrons to the carbon of this C=O group, and later a second one [@gesto2020]. Between the two steps the carbon has an OH group, a hydrogen, and still the sulfur. That is the half finished stage (@fig:inh-copy).

::: figure fig:inh-copy {fig=b1-09-copy-of-the-top width=1}
Three drawings to compare. *Left:* the substrate, with a flat C=O group on the sulfur. *Middle:* the half finished stage; the same carbon has four partners, and one of them is an OH group. *Right:* the end of a statin. The orange part repeats the middle drawing, with a CH₂ group where the sulfur was.
:::

Compare the middle and the right. The acid is there, the OH group on the third carbon is there, and the OH group on the fifth carbon stands where the half finished stage has one. But the statin has a carbon where the sulfur should be. Carbon cannot leave as sulfur can. The next step of the reaction has nothing to hold on to.

A crystal shows that this end lies on the seat of the substrate [@istvan2001; @pdb1hwk]. In @fig:inh-statin its acid touches a lysine and a serine, and its first OH group stands beside an aspartate. The rest of the molecule, grey in the picture, resembles nothing in the substrate. It lies in a groove beside the seat and holds on there. So a statin is two things in one: a copy that finds the seat, and a large rest that sits well.

::: figure fig:inh-statin {fig=b1-09-statin-in-the-seat width=0.97 interactive=statin-in-the-seat}
A statin in the pocket, from the file 1HWK. Orange carbons: the part that copies the half finished stage. Grey carbons: the rest. The dashed lines are the shortest contacts to the side chains around it. On the screen you can turn it and switch the copied part on and off.
:::

Statins come and go. They make no bond that stays, and in the tube more substrate pushes them out. This is the first kind of brake, from @sec:the-same-seat.

::: figure fig:inh-tight {fig=b1-09-how-tight width=0.97}
Three enzymes, each with its own substrate ($K_\mathrm{M}$, circle) and one guest on the same seat ($K_\mathrm{I}$, square or bar). One step on this scale is a factor of ten. Compare only within a row: each guest belongs to its own enzyme. The bar covers the values of several statins in one paper.
:::

Go through the rows of @fig:inh-tight. Fructose is a *product*, and it sits on invertase more loosely than sucrose does, 58.8 against 16.7 mmol/L. An enzyme that held its product firmly would work badly. Phosphoglycolate and its enzyme you have just seen. In the last row the $K_\mathrm{M}$ of the substrate is 0.014 mmol/L [@uniprothmgcoareductase2026]. The statins of one study had a $K_\mathrm{I}$ between 2 and 250 nmol/L [@carbonell2005].

What does a factor of ten in such a constant mean? With $\Delta G^\circ = RT\ln K$ it is $RT\ln 10$, 5.7 kJ/mol at 25 °C. This is one good hydrogen bond in water, or a few oily side chains that find a partner. No strange force is at work in a small $K_\mathrm{I}$, only ordinary contacts, added up.

::: example ex:inh-share-of-seats (How much guest is a lot?)
An invented inhibitor "I" has $K_\mathrm{I}$ = 10 nmol/L on an enzyme whose substrate has $K_\mathrm{M}$ = 10 µmol/L. The substrate is at 10 µmol/L. How much of I takes the rate from one half of the limit to one tenth?

*Solution.* With $[\mathrm{S}] = K_\mathrm{M}$ the share is $1/(2 + [\mathrm{I}]/K_\mathrm{I})$. It is one tenth when $[\mathrm{I}]/K_\mathrm{I} = 8$, so at 80 nmol/L.

*Check.* There is 125 times less of I than of substrate. The apparent $K_\mathrm{M}$ is $10 \times 9 = 90$ µmol/L, and $10/(10 + 90) = 0.1$.
:::

There is a limit to this example. It takes for granted that there is much more of the guest than of the enzyme. If a guest sits so firmly that each molecule of it finds a seat, you must count the seats too, and then our law of the same seat no longer holds.

::: figure fig:inh-check-copy {fig=b1-09-check-copied-part width=1}
For the check below. *Left:* the substrate of triose phosphate isomerase. *Middle:* the short-lived stage with a minus charge. *Right:* phosphoglycolate. The numbers mark three parts of it.
:::

::: check chk:look-like-the-top
1. Which numbered part of phosphoglycolate in @fig:inh-check-copy is the handle, and which part copies the short-lived stage? In what do they agree?
2. Why does nothing happen to phosphoglycolate in the pocket?
3. A brake looks like the top of the hill and sits on the seat of the substrate. Does a large excess of substrate help?
4. A constant $K_\mathrm{I}$ is a thousand times smaller than another one. How many kJ/mol is this at 25 °C?
:::
