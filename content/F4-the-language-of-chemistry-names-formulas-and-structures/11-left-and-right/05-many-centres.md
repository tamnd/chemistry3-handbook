---
title: Many Centres
---

Carvone has one centre, and there are two carvones. Menthol from peppermint has three centres. How many menthols are there? Guess a number before you read on.

## Each centre doubles the count {#sec:han-doubling}

Begin with one centre. It can be *R* or *S*, and that gives two forms. Now add a second centre. It can also be *R* or *S*, and it can be so for each of the first two forms. That makes four. A third centre doubles the count again. @fig:han-doubling is a tree that grows in this way.

::: figure fig:han-doubling {fig=f4-11-one-to-sixteen width=1}
Each centre splits every branch in two. The branch with the letters *RSRR* is the open form of D-glucose, which comes a little later.
:::

::: derivation der:han-two-to-the-n (The number of forms) {lean="none: a count of letters; the text says when it fails"}
A molecule has $k$ centres, and at each of them there are two possible letters. The choice at one centre does not limit the choice at another. So the number of rows of letters is
$$ \underbrace{2 \times 2 \times \dots \times 2}_{k} = 2^k. $$ {#eq:han-two-to-the-n}
If two different rows always mean two different molecules, this is also the number of forms.
:::

Read the last sentence once more. It has an "if". We come back to it, because for some molecules it is not true.

The double bonds of Section 11.4 count in the same way. A double bond that needs a letter has two possible letters too. So $k$ is the number of centres and of such double bonds together.

::: example ex:han-menthol (The eight menthols)
Menthol is 5-methyl-2-(propan-2-yl)cyclohexan-1-ol. The centres are carbon 1, 2 and 5 of the ring, so @eq:han-two-to-the-n gives $2^3 = 8$ forms. They are all in @fig:han-menthol-eight.

The menthol of peppermint is (1*R*,2*S*,5*R*) [@pubchem2026]. You can find the letters yourself. At carbon 1 the tournament is $\ce{OH}$, then carbon 2 with (C, C, H), then carbon 6 with (C, H, H), then H. The $\ce{OH}$ is on the full wedge, so H is behind the page. From $\ce{OH}$ over carbon 2 to carbon 6 you go with the clock: *R*.

*Which one is its mirror image?* A mirror changes the hand of every centre, so all three letters change: (1*S*,2*R*,5*S*). The other six forms are neither menthol nor its mirror image.
:::

::: figure fig:han-menthol-eight {fig=f4-11-menthol-eight width=1}
Eight forms on one skeleton. Each drawing in the lower row is the mirror image of the drawing above it. The form in the box is in peppermint.
:::

Eight forms make four pairs of mirror images. Within a pair the two substances melt and boil at the same temperatures, as the two carvones do. Between the pairs that is not so. Take the first two drawings of the upper row. In one the $\ce{OH}$ and the big group are on opposite faces of the ring, and in the other on the same face. The distances between the atoms are different, so these are two substances in every respect.

## The sugar with sixteen forms {#sec:han-glucose}

::: example ex:han-glucose (The letters of D-glucose)
In the open chain of glucose, carbon 1 is $\ce{CHO}$ and carbon 6 is $\ce{CH2OH}$. Carbons 2, 3, 4 and 5 are centres. So a chain like this has $2^4 = 16$ forms.

You know the ladder of D-glucose from Chapter 6. Its $\ce{OH}$ groups are right, left, right, right. Section 11.3 showed how to read a letter from a cross. At each rung of this chain the ranks are $\ce{OH}$, the carbon above, the carbon below, and H. H is on a side line, so the answer is turned round.

*An $\ce{OH}$ at the right.* From the right to the top and down to the bottom you go against the clock. Turned round, that is *R*. An $\ce{OH}$ at the left is *S*. So D-glucose is (2*R*,3*S*,4*R*,5*R*).

*Exchange the groups at one rung.* At carbon 2 you get mannose, (2*S*,3*S*,4*R*,5*R*). At carbon 4 you get galactose, (2*R*,3*S*,4*S*,5*R*). Each is another sugar with its own name.
:::

In D-glucose the letters look like the directions of the ladder: *R* for right and *S* for left. Is that a rule? No. It holds because at every rung the carbon above beats the carbon below. In the cross of L-cysteine the $\ce{NH2}$ is at the left, as in L-alanine, and the letter is *R*, because there the lower carbon wins. So do the tournament first.

## When the count fails {#sec:han-meso}

Tartaric acid is in grapes. Its formula is $\ce{HOOC-CH(OH)-CH(OH)-COOH}$. It has two centres, so @eq:han-two-to-the-n promises four forms. @fig:han-tartaric has all four rows of letters. Look for the two drawings that show the same molecule.

::: figure fig:han-tartaric {fig=f4-11-tartaric-three width=1}
Four crosses of tartaric acid. The broken line in the last two divides each into two halves.
:::

::: example ex:han-tartaric (Three tartaric acids)
*The first two crosses* are (2*R*,3*R*) and (2*S*,3*S*). Every letter has changed, and no turn of the paper brings one onto the other. They are mirror images and two substances. The acid of grapes is the first one [@pubchem2026].

*The last two crosses* are (2*R*,3*S*) and (2*S*,3*R*). Again every letter has changed, so the second is the mirror image of the first. But now turn the paper by a half turn. Chapter 6 allowed this turn for a cross. The upper $\ce{COOH}$ goes down, the lower one goes up, and right and left change places. You have the other cross. So the mirror image is the molecule itself.

The two ends of tartaric acid are equal. Nobody can say at which end the numbers begin. The rows *RS* and *SR* are one molecule, read from two ends. There are three tartaric acids and not four.
:::

::: definition def:han-meso (Meso form) {lean="none: a definition in words; the count for tartaric acid is worked out in the text"}
A **meso form** is a molecule that has centres and is its own mirror image.
:::

How can a molecule with two centres have no hand? One half is the mirror image of the other half. Whatever the *R* centre does to light, the *S* centre undoes. You see it best when you turn the molecule about its middle bond until both $\ce{COOH}$ groups are on the same side, as in @fig:han-meso-model.

::: figure fig:han-meso-model {fig=f4-11-meso-model width=0.85}
The meso form of tartaric acid. The mirror does not stand beside the molecule here. It stands inside.
:::

So @eq:han-two-to-the-n gives the largest number that is possible. You get fewer forms when the molecule has two equal halves. Before you count, compare the two ends.

## Same, mirror image, or neither? {#sec:han-same-or-not}

Two drawings are on your desk. They have the same skeleton, and you want to know if they show one substance or two. You can turn models in your hands. With the letters it goes faster, and @fig:han-same-or-not has the two questions.

::: figure fig:han-same-or-not {fig=f4-11-mirror-or-not width=1}
Two questions for two drawings with the same skeleton.
:::

The figure is about centres. If there is also a double bond with a letter, look at it separately. A mirror does not change *E* into *Z*, because two groups on the same side are still on the same side in the mirror. So mirror images have the same letter at each double bond. If these letters differ, the two drawings are neither the same nor mirror images.

::: check chk:han-count
1. How many forms has $\ce{CH3-CH(OH)-CH(NH2)-COOH}$, the amino acid threonine?
2. How many forms has butane-2,3-diol, $\ce{CH3-CH(OH)-CH(OH)-CH3}$?
3. One drawing of menthol is (1*R*,2*S*,5*R*) and another one is (1*R*,2*R*,5*S*). Same, mirror images, or neither?
4. A chain with a letter at one double bond and with one centre is not symmetrical. How many forms does it have?
5. In a molecule with equal ends, there are four centres in a chain. One drawing has the row *RRSR* and another one the row *RSRR*. One substance or two?
:::
