---
title: One Gives, One Takes
---

Take one liquid, ethanal, and a little base. There is no second substance to react with. And still the molecules begin to join in pairs. In this section you follow one pair, atom by atom, and you count.

## The same molecule in two roles {#sec:ald-two-roles}

In a glass of ethanal with a base, a few molecules have given a proton and are enolates now. The others have not. So two sorts of molecules swim side by side: a few with a rich carbon atom, and many with a poor one. That is all it takes (@fig:ald-three-views).

::: figure fig:ald-three-views {fig=o2-07-three-views-aldol width=1}
Three views of one event. In the glass a clear liquid slowly turns yellow. Two molecules become one. The line in symbols says that no atom is lost.
:::

::: definition def:ald-aldol-reaction (Aldol reaction) {lean="none: a definition, with nothing to prove"}
In an **aldol reaction** the enolate of one molecule attacks the carbon atom of C=O in another one. The product has an OH group on the beta carbon of a C=O group. The molecule that becomes the enolate is the *giver*, and the other one is the *taker*.
:::

The name is short for *ald*ehyde and alcoh*ol*, because the product of ethanal is both [@wikipediaaldol2026]. Giver and taker are words of this book. They say who gives the pair of electrons.

A word about the substance before we go on. Ethanal boils at room temperature, its vapour catches fire, and it harms the eyes and the lungs. All that follows here happens on paper.

## Three frames {#sec:ald-three-frames}

::: figure fig:ald-frames {fig=o2-07-aldol-frames width=1 interactive=aldol-frame-slider}
Two molecules of ethanal, step by step. The carbon atoms of the giver are orange and those of the taker are blue, from the first frame to the last. Move through the frames, and watch where the new bond lies.
:::

Read @fig:ald-frames from the left.

1. *Move H.* The base takes a proton from the alpha carbon of the giver. An enolate is left.
2. *Move E.* The pair comes back from oxygen, and the pair of C=C reaches out to the carbon atom of the taker. The π pair of the taker goes up to its oxygen atom. The new bond is there.
3. *Proton traffic.* The $\ce{O-}$ takes a proton from water. The base is back, and it can begin again.

The word is "H, E". You know both moves. The only news is the partner: in Chapter 6 it was a bromide or a proton, and here it is a second C=O. Nothing has to leave, because a π pair can step aside and a single bond cannot.

Does the base get used up? No. It takes one proton in the first frame and gets one from water in the last. So a little of it is enough for much ethanal.

## Keep the colours {#sec:ald-colours}

Most mistakes with this reaction are mistakes in counting. A learner draws a chain, forgets a branch, and the product has one carbon atom too few. Two colours are the cure (@fig:ald-colours).

::: figure fig:ald-colours {fig=o2-07-colour-both-partners width=1}
Three aldols, each with its two partners in colour. The new bond is the only one between the two colours. It joins the alpha carbon of the giver to the C=O carbon of the taker.
:::

Look at the second row. The giver is propanal, and its alpha carbon already has a $\ce{CH3}$ group. This group does not take part, and it does not vanish. It hangs on the chain as a branch. So the longest chain in the aldol of propanal has five carbon atoms, and the sixth is the branch.

::: model mod:ald-cut-between-alpha-and-beta (The place of the new bond) {lean="none: a rule for reading drawings, it follows from the definition"}
In an aldol the new bond lies between the alpha carbon and the beta carbon, counted from the C=O that is left. All carbon atoms of both partners are in the product. The giver keeps its C=O, and the C=O of the taker becomes the C−OH.
:::

::: example ex:ald-count-propanal
**Propanal with itself.** *Draw the aldol of two molecules of propanal and give its name.*

*Solution.* Write the giver with its C=O at the right end: $\ce{CH3-CH2-CHO}$. Its alpha carbon is the $\ce{CH2}$. Take one H away. Now write the taker, and join its CHO carbon to this place. The oxygen atom of the taker becomes OH, and its carbon atom keeps its H:
$$\ce{CH3CH2-CH(OH)-CH(CH3)-CHO}$$
Count from the CHO: C1 is CHO, C2 has the branch, C3 has the OH, and C4 and C5 follow. The name is 3-hydroxy-2-methylpentanal.

*Check.* There are $3 + 3 = 6$ carbon atoms. The formula is $\ce{C6H12O2}$, two times $\ce{C3H6O}$, so nothing was lost. The OH is at C3, and C3 is beta. Good.
:::

The product has two carbon atoms with four different groups. So there are four forms in space, and a base in a flask makes all of them. In this chapter we do not count them apart. How to make one of them is a long story, and it belongs to volume O5.

## It goes both ways {#sec:ald-both-ways}

Nothing in the three frames forbids the way back. A base can take the proton of the OH, the pair of $\ce{O-}$ comes down, the bond between alpha and beta opens, and the two partners are free again. This is the *retro-aldol* reaction. So there is a balance, and a balance needs a number.

For two molecules of ethanal in water at 25 °C, J. Peter Guthrie measured the way back and gave the constant [@guthrie1974]:
$$K = \frac{[\text{aldol}]}{[\text{ethanal}]^2} = \qty{4.0e2}{L/mol}.$$

::: example ex:ald-how-much
**How much aldol?** *A solution has at the start \qty{1.0}{mol/L} of ethanal. How much of it has become the aldol when all has come to rest? And how much in a solution of \qty{0.010}{mol/L}? Forget all later reactions.*

*Solution.* Call the amount of aldol $d$. It has used $2d$ of the ethanal, so $d = 400\,(1.0 - 2d)^2$. This equation of second degree has the solution $d = 0.483$. Two times this is 0.965, so 97 % of the ethanal is used. With 0.010 in place of 1.0 the same way gives $d = 0.0035$, and 70 % is used.

*Check.* Put the first number back: $0.483/(1 - 0.965)^2 = 0.483/0.00121 = 400$. Good. And the thin solution has less aldol, as it must be when two molecules become one.
:::

The energy that belongs to this constant is $-RT\ln 400 = \qty{-14.9}{kJ/mol}$ at \qty{1}{mol/L}. We read only the summary of this paper, and it does not say how the water that sits on a part of the ethanal was counted (@sec:add-share).

Now acetone. It has six alpha hydrogens and could give and take as well. But in pure acetone at 0 °C with a base that does not dissolve, only 20 % of the ketone turns into its aldol, 4-hydroxy-4-methylpentan-2-one, and then the balance is reached [@eisenacher2022]. When it is warmer, it is even less. Pure acetone has about \qty{13.5}{mol/L}, so the constant is
$$K = \frac{\qty{0.101}{} \times \qty{13.5}{}}{(\qty{0.798}{} \times \qty{13.5}{})^2} \approx \qty{0.012}{L/mol},$$
at least 30,000 times smaller than for ethanal at 25 °C (@fig:ald-up-down).

::: figure fig:ald-up-down {fig=o2-07-aldol-uphill-downhill width=1}
Two balances. For ethanal the aldol lies \qty{15}{kJ/mol} lower than its partners, for acetone \qty{10}{kJ/mol} higher, both counted for \qty{1}{mol/L}. The height of the pass is not measured here. It is drawn as a dashed line.
:::

Why? You know both reasons from Chapter 1. The C=O of a ketone is pushed by two alkyl groups and gains less when a partner adds (@sec:mov-push). And the new carbon atom is crowded: it has two $\ce{CH3}$ groups, an OH and a chain. The order "aldehyde before ketone" is the order of the *takers*, and here you see it in a constant.

::: figure fig:ald-check-draw {fig=o2-07-check-draw-the-aldol width=1}
Three aldehydes for @chk:ald-draw. Each of them meets a second molecule of its own sort.
:::

::: check chk:ald-draw
1. Draw the aldol of each aldehyde in @fig:ald-check-draw with itself. How many carbon atoms does each product have?
2. In which of the three products does the alpha carbon have no H left?
3. Mark in $\ce{CH3CH(OH)CH2CHO}$ the carbon atoms of the giver and those of the taker.
4. A friend says: "The OH of the aldol comes from the hydroxide, for that is what I put in." Which atom of which molecule is it?
5. A solution of the aldol of ethanal in water gets a little base. What do you find in it after a day, besides the aldol?
:::
