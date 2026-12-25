---
title: Cut Two by Two
---

## A handle for the chain {#sec:ket-handle}

Palmitic acid has one end that can react, its $\ce{COOH}$. All the rest is $\ce{CH2}$ after $\ce{CH2}$, and a methyl group at the far end. So everything has to begin at the acid.

But the acid itself is a bad start. In water at pH 7 it has lost its H⁺, and the two oxygen atoms share the charge. A particle that brings a lone pair finds no poor carbon atom there. A cell does here what it did with the acetyl group: it hangs the acid on the sulfur atom of coenzyme A.

$$ \ce{RCOO-} + \ce{ATP} + \ce{CoA-SH} \longrightarrow \ce{RCO-S-CoA} + \ce{AMP} + \mathrm{PP_i} $$ {#eq:ket-activate}

Look at the bill. ATP does not become ADP this time but AMP, and *two* phosphate groups go off together as PP$_\mathrm{i}$. Water then cuts this pair in two. To make ATP from AMP again, a cell needs two phosphate bonds and not one. So we write down a price of 2 ATP, once for each chain.

Now the chain has a name with a handle, *palmitoyl coenzyme A*, and the thioester gives it the two gifts of @sec:cit-thioester: take my C=O, or take my H.

::: figure fig:ket-door {fig=b2-08-door-of-the-mitochondrion width=1}
The way into the mitochondrion. The long chain changes its handle at the outer membrane, goes through the inner one on carnitine, and changes back inside. Carnitine goes out again for the next chain.
:::

One more thing has to happen before the cutting. The scissors are inside the mitochondrion, and the inner membrane lets no long chain with coenzyme A pass. So the chain changes its handle at the door. It goes over to a small molecule called *carnitine*, passes through a gate with it, and gets a new coenzyme A inside (@fig:ket-door). Short chains get in without this service [@wikipediabetaoxidation2026]. It is a good place for a guard, and Chapter 13 comes back to it.

## Where would you cut? {#sec:ket-where}

Think as in Chapter 7. A C−C bond can break if the pair that stays behind finds a place at once. The place is a C=O, and it must stand at the right distance.

Number the carbon atoms from the thioester: C1 is the C=O, C2 is alpha and C3 is beta. You want to cut between C2 and C3, so that two carbon atoms fall off. Which atom keeps the pair? If it is C2, the pair can slide into the C=O of the thioester. So far, so good. But then C3 has lost its pair, and somebody must bring it a new one. A bare $\ce{CH2}$ takes no pair from anybody. *A C=O does.*

That is the plan: *build a C=O at the beta carbon, and then cut beside it.* The path has its name from this place.

## Four acts {#sec:ket-four-acts}

::: figure fig:ket-four-acts {fig=b2-08-four-acts interactive=cut-the-chain width=1}
One round. Two H go to a square tray, water comes, two H go to a round tray, and a new coenzyme A cuts. The chain is two carbon atoms shorter, and it has its handle already. On a screen you can take a whole chain apart, act by act.
:::

1. **Take two H.** One comes from C2 and one from C3, and a C=C is left between them. The electrons go to FAD, a square tray. The new double bond is a *trans* one, so the chain stays straight.
2. **Add water.** The OH goes to C3 and the H to C2. Why there? The C=C stands beside the C=O of the thioester, and this makes C3 poor in electrons. The oxygen atom of the water attacks there. You know it as an addition to a C=C that a C=O has prepared.
3. **Take two H again.** This time they come from the OH and from its carbon atom. The OH becomes a C=O, and NAD⁺, a round tray, takes the electrons.
4. **Cut.** The sulfur atom of a *new* coenzyme A attacks the C=O at C3. The pair of the bond C2−C3 goes to C2 and from there into the C=O of the thioester. An H⁺ comes to C2. Off goes acetyl coenzyme A.

| Act | What happens at C2 and C3 | Tray |
| --- | ---------------------------------- | -------------- |
| 1 | $\ce{CH2-CH2}$ becomes $\ce{CH=CH}$ | $\ce{FADH2}$ |
| 2 | $\ce{CH=CH}$ becomes $\ce{CH2-CH(OH)}$ | |
| 3 | $\ce{CH(OH)}$ becomes C=O | NADH |
| 4 | the bond between them breaks | |

Do you recognise act 4? It is the Claisen condensation, run backward (@def:ald-claisen-condensation). There an ester lost its partner, two chains joined, and a second C=O stood at the beta place. Here such a molecule comes apart, and sulfur does the work of the oxygen.

And see what the cell has saved. The chain that is left does not end as a bare acid. Coenzyme A sits on it already. So the next round begins at once, and nobody pays 2 ATP again.

::: definition def:ket-beta-oxidation (β-oxidation) {lean="none: a definition"}
**β-oxidation** is the path that shortens a fatty acid on coenzyme A by two carbon atoms in each round. Two H are taken away, water is added, two H are taken away again, and a new coenzyme A cuts between the alpha and the beta carbon. Each round gives one acetyl coenzyme A, one $\ce{FADH2}$ and one NADH.
:::

For a chain of $n$ carbon atoms one round is

$$ \mathrm{C}_n\text{-CoA} + \ce{FAD} + \ce{NAD+} + \ce{H2O} + \ce{CoA-SH} \longrightarrow \mathrm{C}_{n-2}\text{-CoA} + \text{acetyl-CoA} + \ce{FADH2} + \ce{NADH} + \ce{H+} $$ {#eq:ket-one-round}

Where is the $\ce{O2}$? Nowhere. As in the citric acid cycle, the path only fills trays.

## You have seen this before {#sec:ket-same-acts}

Take two H, add water, take two H. Put the second half of the citric acid cycle beside it (@fig:ket-same-acts). Succinate becomes fumarate, fumarate takes water and becomes malate, and malate becomes oxaloacetate. First a square tray, then nothing, then a round tray, in the same order.

::: figure fig:ket-same-acts {fig=b2-08-same-three-acts width=1}
Above, the last steps of the citric acid cycle. Below, acts 1 to 3 on a fatty chain. The part that changes is the same, and so are the trays.
:::

This is no accident of our drawing. It is what one *can* do with a $\ce{CH2-CH2}$ beside a C=O. Three small steps make a C=O from it, and none of them is hard. A learner has six steps to keep in mind, or one idea.

Why does act 1 use FAD, and not NAD⁺? The two $\ce{CH2}$ groups hold their H more tightly than a CH(OH) does. On the ladder of Chapter 4, their pair of electrons stands lower. From there it can fill a square tray, but not a round one.

## A mark at the end {#sec:ket-knoop}

How did anybody find this out, long before the enzymes were known? In 1904 Franz Knoop had a clever idea [@wikipediaknoop2026]. He could not mark an atom, as you did in Chapter 7. So he marked the *end of the chain*. He used fatty acids with a ring of benzene at the far end. An animal does not burn this ring. It comes out again, with whatever is left of the chain.

Knoop gave such acids to dogs and looked for the ring in their urine. Today such an experiment needs a permission, and there are better ways. But look at the logic.

- When the chain had an *odd* number of carbon atoms, the ring came out with *one* of them, as benzoic acid.
- When the number was *even*, the ring came out with *two* of them, as phenylacetic acid.

(In both cases the body had put glycine on the acid, so what he found in the urine were hippuric acid and phenaceturic acid [@wikipediabetaoxidation2026].)

::: figure fig:ket-mark {fig=b2-08-mark-at-the-end width=1}
Two chains with a ring at the end. The cuts begin at the acid and take two carbon atoms each. A chain of five leaves one carbon atom on the ring, and a chain of four leaves two.
:::

Try other rules on @fig:ket-mark. If the carbon atoms were taken off one by one, both chains would end in the same way. If they went in threes, chains of four and of seven would be alike, and four and six would not. Only *two by two* makes the odd ones all alike and the even ones all alike.

::: law law:ket-two-by-two (A chain is cut in pairs) {lean="none: an empirical rule" evidence=lab:ket-strip-of-sixteen}
A fatty acid is taken apart from its acid end, two carbon atoms at a time. A straight chain with an even number $n$ of carbon atoms gives $n/2$ acetyl groups in $n/2 - 1$ rounds. *Limits:* the evidence for the pairs is the experiment of 1904, and the paper strip only shows the count. A chain with an odd number leaves three carbon atoms at the end. A double bond in the chain needs one or two extra steps.
:::

::: check chk:ket-next-cut
@fig:ket-check-cut shows a fatty acid with a ring at the end, on its coenzyme A.

1. Number the carbon atoms from the thioester. Where does the first cut fall, and where the next ones?
2. What is left on the ring at the end?
3. Somebody puts an acid with two more $\ce{CH2}$ groups into the same animal. Does the answer to 2 change? And with one more?
:::

::: figure fig:ket-check-cut {fig=b2-08-check-next-cut width=1}
For @chk:ket-next-cut. A chain with a ring at its far end.
:::
