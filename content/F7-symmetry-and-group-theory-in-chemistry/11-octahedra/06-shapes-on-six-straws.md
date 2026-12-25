---
title: Shapes on six straws
---

**Not yet tested by a person.** We planned this lab on paper and found all answers with a program. Nobody has built the model yet. If you do it, tell us what went wrong.

**The question.** Five shapes, six directions. Which shapes point at a corner of the octahedron? And where does a shape go when you turn it as the octahedron allows?

:::: lab lab:oct-clouds-on-an-octahedron (Five cards on six straws) {kind=home kit=models,kitchen adult=true materials="clay 50 g, paper-straw 3 pieces, paper 4 pieces"}

You need modelling clay from a shop, at most 50 g, three paper straws, one sheet of firm paper, three sheets for a map, flags and notes, a ruler, a pencil, a pen, clear tape and scissors. You also need one of the four paper octahedra of Chapter 7 (@lab:apt-colour-an-octahedron) and the eight round cards of Chapter 10 (@lab:cmb-sign-cards). The lab takes about 60 minutes.

::: safety

A young reader does this lab with an adult.

- **Scissors.** Cut on a table, away from the fingers. To cut a hole, fold the card first and cut from the fold, and do not stab the paper. Close the scissors when you put them down. For a young reader the adult cuts.
- **Tape.** If the tape has a holder with teeth of metal, the adult tears off the pieces, because the teeth cut skin.
- **Clay is no food.** Use clay that was bought for modelling, and no dough from the kitchen. It is not baked.
- **Straws.** The model stands on the table, and you look at it from the side. Nobody walks about with it, because a straw at the height of the face can hit an eye.
- **Children and animals.** No child under six years and no animal is in the room. A small card or a bit of clay goes into the mouth quickly.
- **If a person chokes or has swallowed a thing, call the emergency number at once** [@poisoncontrolfirstaid2026]. Write the number here before you start: ______
- **Wear:** nothing special. Nothing here splashes or breaks into splinters, so safety glasses can stay in the box.
- **Throw away and keep:** the clay goes back into its box, the straws and the paper into the bin for paper. Wash your hands at the end.

:::

**Build the model.**

1. Roll a ball of clay, about 2.5 cm wide. Cut each straw into two halves of about 8 cm.
2. Press the six halves into the ball, each about 1 cm deep: up and down, left and right, front and back. Any two neighbours stand at a right angle. The six free ends are the corners of an octahedron.
3. Tape a flag of paper to each end. Up is $z$ and down is $-z$. Toward you is $x$ and away from you is $-x$. Right is $y$ and left is $-y$.
4. Cut five squares of 9.5 cm from the firm paper. Fold each one in the middle and cut a half circle from the fold, so that a hole of about 3.5 cm is left in the middle.
5. Draw the five shapes of @fig:oct-lab-cards on the five cards. Write the letters at the four sides, as in the drawing, and shade each lobe that has a minus.

**Which ones point at a corner?**

6. Slip each card over one straw, so that it lies round the ball and against the four other straws. The letters on the card must stand at the same letters on the flags. Look along the lobes. Write down the flags at which a lobe points.

**Turn the shapes.**

7. Take the paper octahedron and forget its colours. Its point 1 is $z$, 2 is $x$ and 3 is $y$. Hold it at the points 1 and 6 and make a quarter turn, so that 2 comes to the old place of 3. Now 2 stands at $y$, and 3 stands at $-x$.
8. Do this turn with each card, and leave the straws where they are. The side $x$ of the card goes to the flag $y$, the side $y$ goes to the flag $-x$, and the side $z$ stays. Compare the card with the four others and with itself. Write down which card has its lobes where this card has them now, and if the signs are the same or opposite.
9. Hold the octahedron at the middles of the face 1, 2, 3 and of the opposite face. Turn it by 120°, so that 2 goes to 3, 3 to 1, and 1 to 2. Do the same with each card: $x$ goes to the flag $y$, $y$ to $z$, and $z$ to $x$.

| Card | points at | after the quarter turn about $z$ | after the turn by 120° |
| ---- | ---------- | ------------ | ------------ |
| $xy$ | | | |
| $xz$ | | | |
| $yz$ | | | |
| $x^2-y^2$ | | | |
| $z^2$ | | | |

**Put down the signs.**

10. Draw the map of the six corners from @fig:oct-lab-cards on a sheet: a ring of four places for $x$, $y$, $-x$, $-y$, and two places at the side for $z$ and $-z$.
11. Slip one card on. Go round the six flags. Where no lobe points, the place stays empty. Where a lobe points, lay a round card with the sign of the lobe on the map. For the long lobes of $z^2$ use the large round cards, and for its ring and for all other lobes the small ones. Do this for all five cards.
12. Compute the strength of each of the five. For $z^2$ a large round card counts 1 and a small one ¼. For $x^2-y^2$ a small one counts ¾.

::::

::: figure fig:oct-lab-cards {fig=f7-11-lab-clouds-on-the-model width=1}
The model with six straws, the five cards, and the map of the six corners.
:::

**What you should find.**

| Card | points at | after the quarter turn about $z$ | after the turn by 120° |
| ---- | ---------- | ------------ | ------------ |
| $xy$ | nothing | itself, opposite signs | $yz$ |
| $xz$ | nothing | $yz$ | $xy$ |
| $yz$ | nothing | $xz$, opposite signs | $xz$ |
| $x^2-y^2$ | $x$, $-x$, $y$, $-y$ | itself, opposite signs | no card: a leaf on $y$ and $z$ |
| $z^2$ | $z$, $-z$, and the ring at the four others | itself | no card: the long lobes lie on $x$ |

The first three cards change places with each other, and they never land on one of the two others. This is $\mathrm t_{2g}$. The last two can become shapes that are on no card. These shapes are mixtures of the two cards @eq:oct-third-leaf. This is $\mathrm e_g$.

The card $z^2$ shows only a cut through the cloud. After the quarter turn it stands in another plane. The ring goes all the way round, so the whole cloud is the same.

On the map $z^2$ gives 2, 2, −1, −1, −1, −1 with the places $z$ and $-z$ first, and $x^2-y^2$ gives 0, 0, 1, 1, −1, −1. The three others leave the map empty. The strengths are $2\cdot1 + 4\cdot\tfrac14 = 3$, then $4\cdot\tfrac34 = 3$, and three times 0.

**How exact is it?** Nothing is measured. The cards show directions and signs, and this is enough for the rows and for the patterns. They do not show how far a cloud reaches. The numbers 1, ¼ and ¾ come from the formulas and not from your drawing.

**It did not work?** If the turn by 120° brings $xy$ to $xz$ and not to $yz$, you have turned the other way round. If a card does not fit round the ball, make its hole larger.

**Change one thing.** Slip $x^2-y^2$ on, and turn it slowly about the straw $z$. After 45° it lies as the card $xy$ does. So its strength goes from 3 to 0. Where on the way is it 1.5? Guess first. Then use the value $\tfrac{\sqrt3}{2}\cos 2\alpha$ for a lobe that is turned by $\alpha$ away from its straw. The place is at 22.5°, halfway between the two cards.
