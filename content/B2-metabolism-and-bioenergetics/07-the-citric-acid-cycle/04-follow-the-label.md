---
title: Follow the Label
---

Two carbon atoms go in and two come out. It is the most natural thing in the world to think that they are the same two. Now we look.

## A mark that changes nothing {#sec:cit-label}

::: definition def:cit-label (Labelled atom) {lean="none: a definition"}
A **labelled atom** is an atom of an isotope that is rare in nature, put at one known place of a molecule. It does the same chemistry as its common brother, and a machine can find it later.
:::

For carbon there are two. Carbon-13 is stable, and a mass spectrometer finds it because it is heavier. Carbon-14 decays, and a counter finds the decays. For a cell both are carbon. You have met the idea as *isotopic labelling* in O3, and A2 shows how the masses are read.

An acetyl group has two places for a label. We call them the *carboxyl carbon*, the one of the C=O, and the *methyl carbon*, the one of the $\ce{CH3}$. We need both, because they have different fates.

## Two coloured carbon atoms {#sec:cit-two-colours}

::: figure fig:cit-two-colours {fig=b2-07-two-coloured-carbons width=1 interactive=two-coloured-carbons}
Where the two carbon atoms of one acetyl group are. Each picture shows the four-carbon molecule at the end of a turn. A split disc means that one half of the molecules has the atom here and the other half there.
:::

Go around with them, slowly, with @fig:cit-stations beside you.

*Turn 1.* The two new carbon atoms hang on citrate as one of its arms. The enzyme of step 2 moves the OH, and it always moves it to the *other* arm, the old one. So the C=O of step 3 arises in the old part. The $\ce{CO2}$ of step 3 was a carboxylate of oxaloacetate. The $\ce{CO2}$ of step 4 was the other one. Both came from oxaloacetate. *Neither of our two carbon atoms has left.* That is the answer to the question of the first page: none.

*Then comes the mixing.* Succinate is the same from both ends. You can turn it round, and nobody could say that you did. So when the OH arrives in step 7, it goes to one side in half of the molecules and to the other side in the other half.

*Turn 2.* The carboxyl carbon now sits in one of the two carboxylates of oxaloacetate. Which one does not matter, for both carboxylates of oxaloacetate leave in the next turn. So after turn 2 it is gone, all of it, in every molecule. The methyl carbon sits in the middle, at one of the two inner places. It stays for the whole second turn. But the turn moves it. If it was in the C=O of oxaloacetate, it ends in the middle again. If it was in the $\ce{CH2}$, it ends in a carboxylate.

*Turn 3 and all later ones.* The half that sits in a carboxylate leaves. The other half is mixed again by succinate. So in each turn half of what is left goes out.

::: example ex:cit-label (What is left after each turn?)
Start with 1000 acetyl groups. How many of their carboxyl carbon atoms, and how many of their methyl carbon atoms, are still in the circle after 1, 2, 3, 4 and 5 turns?

| After turn | Carboxyl carbon | Methyl carbon |
| ---: | ---: | ---: |
| 1 | 1000 | 1000 |
| 2 | 0 | 1000 |
| 3 | 0 | 500 |
| 4 | 0 | 250 |
| 5 | 0 | 125 |

*What this means:* the first one waits one turn and then leaves with all its brothers. The second one leaves like a radioactive atom, half and half and half. And nothing in the atom has changed. It is chance, thrown by the two like ends of succinate.
:::

::: figure fig:cit-share {fig=b2-07-share-left width=1}
The share of the labels that is still in the circle. Computed from the way of the atoms, for a circle from which nothing is taken out on the way.
:::

## A mug with one handle {#sec:cit-mug}

Did you stumble over a sentence? "The enzyme always moves the OH to the old arm." But citrate has two arms that look the same, both $\ce{-CH2COO-}$. How can an enzyme know which one is new?

This question held people up for years. When the first labels showed that the two arms do have different fates, it looked as if citrate could not be in the circle at all. In 1948 Alexander Ogston cleared it up, and all he needed was a thought. An enzyme is not a flask. It is a hand. It touches citrate at several points at once, and then the two arms sit at different places of the pocket [@wikipediaogston2026].

Take a mug with one handle and nothing printed on it. Its left side and its right side are alike. But hold it in your right hand and drink: you always drink from the same side. The mug has not changed. Your hand has made the two sides different [@wikipediaogston2026].

::: figure fig:cit-halves {fig=b2-07-halves-look-the-same width=1}
Two kinds of "the same". Succinate can be turned round so that each end lies where the other one was, and no hand can tell. Citrate cannot: with the OH and the third carboxylate in their places, the two arms are like the two sides of a mug.
:::

Then why does no hand tell the ends of succinate apart? Because it can be turned round (@fig:cit-halves). If you put it in the pocket with the left end first or with the right end first, the same thing lies in the pocket. For citrate this is not so. If you turn it round, the OH points the other way.

## What was measured {#sec:cit-measured}

So far it was all drawn on paper. Do the atoms obey? In 1990 Robert Wolfe and Farook Jahoor printed a test with volunteers. Their body got acetate with a carbon-13, once at the carboxyl place and once at the methyl place, and a machine counted how much came back as $\ce{CO2}$ [@wolfe1990]. (We read the summary and not the whole paper.)

- Of the carboxyl carbon, 81 percent came back, give or take 6.5.
- Of the methyl carbon, 53 percent, give or take 7.4.

If the two carbon atoms were burned together, these two numbers would be equal. They are not, and the difference has the right sign: the methyl carbon stays longer. But neither number is 100 percent. In our drawing all carbon atoms go out in the end. What does a real cell do that the drawing does not? The next section has the answer, and in @exr:cit-one-leak you will compute one of the two numbers from the other.

::: figure fig:cit-history {fig=b2-07-history-circle width=1}
How the circle was found, piece by piece. The years are those of the reports, from the lecture of Hans Krebs [@krebs1953] and from the articles on Ogston and on coenzyme A.
:::

::: check chk:cit-label
@fig:cit-check-label shows three curves for the share of a label that is still in the circle.

1. Which curve belongs to the carboxyl carbon of acetyl, and which one to its methyl carbon?
2. The third curve belongs to nobody in this chapter. How would the circle have to work, if a carbon atom of acetyl followed it?
3. How many turns does it take until less than one in a hundred of the methyl carbon atoms is left?
4. A friend marks the $\ce{CO2}$ that leaves in the first turn. What does this tell him about the acetyl group?
:::

::: figure fig:cit-check-label {fig=b2-07-check-label width=1}
For @chk:cit-label. The number of the turn is on the lower axis. All three curves are computed.
:::
