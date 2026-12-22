---
title: Mixing for directions
---

With two atoms there is only one direction that matters, the line between them. Methane has four bonds, and they point to the corners of a tetrahedron, 109.5° apart. Chapter 11 found this angle by letting groups of electrons push each other. Now look at it from the side of the orbitals, and you meet a riddle.

A carbon atom has a 2s orbital, which has no direction at all, and three 2p orbitals at right angles. Nothing in the left half of @fig:mag-methane-problem points to the corners of a tetrahedron. If hydrogen atoms came and used the orbitals as they are, you would expect three bonds at 90° and a fourth one somewhere. Methane has four equal bonds, and no angle of 90°.

::: figure fig:mag-methane-problem {fig=p1-12-methane-problem width=1}
The orbitals of the outer shell of a carbon atom, and the four equal bonds of methane. The length of an orbital in a direction shows how often the electron is found in that direction.
:::

## Two waves on one atom

You know what waves do. They add and cancel, and nobody said that the two waves must belong to different atoms. In 1931 Linus Pauling let the waves of *one* atom add.

Take the 2s wave, which has the same sign everywhere, and a 2p wave, which is plus on the right and minus on the left. On the right they add. On the left they cancel for the most part. The sum has a large lobe on one side and a small one on the other, as in the upper row of @fig:mag-mixing-s-and-p. Subtract the p wave, and the large lobe is on the left.

::: figure fig:mag-mixing-s-and-p {fig=p1-12-mixing-s-and-p width=1}
A 2s wave and a 2p wave of one atom, added (above) and subtracted (below). The colour is the sign of the wave. The mixes are drawn for equal shares of s and p.
:::

Such a mix of orbitals of one atom is a **hybrid orbital**. It has something that neither parent has: it points one way. For two equal shares, and two waves that fall off alike with the distance, the electron is on the front side in 93 of 100 measurements. A wave of hydrogen that comes from this side meets it better than it would meet a 2p wave, and a better meeting means a lower bonding level.

Two waves went in and two mixes came out, exactly as in @sec:waves-add-or-cancel. You can also take one s wave and two p waves, or one s and all three p. Then three or four mixes come out. If they are to be equal, each gets an equal share of the s wave, and their directions are fixed, as in @fig:mag-sp-sp2-sp3.

::: figure fig:mag-sp-sp2-sp3 {fig=p1-12-sp-sp2-sp3 width=1 interactive=mix-and-turn}
The three sets of equal mixes. Only the large lobes are drawn. The name counts the waves that went in: sp³ is made of one s wave and three p waves.
:::

There they are, the four corners. Where does the angle come from? From one demand, and you can work it out on one line.

::: example ex:mag-hybrid-angle (From the share of s to the angle)
Let each of two equal mixes have the share $w$ of s and the share $1-w$ of p. The two must be independent of each other: an electron that is in one of them is not at the same time partly in the other. As a sum, "how much of the one is in the other" must be zero.

The s parts agree completely and give $w$. The p parts are two arrows with the angle $\theta$ between them. Of one arrow the part $\cos\theta$ lies along the other, so they give $(1-w)\cos\theta$. Together
$$ w + (1-w)\cos\theta = 0, \qquad \cos\theta = -\frac{w}{1-w}. $$

One part of s and three parts of p mean $w = \frac14$, so $\cos\theta = -\frac13$ and $\theta = 109.5°$, the angle of the tetrahedron. For $w = \frac13$ you get $\cos\theta = -\frac12$ and 120°. For $w = \frac12$ it is $-1$ and 180°. And without any s, $w = 0$, you are back at the 90° of the bare p orbitals.
:::

::: model mod:mag-hybrid (Hybrid orbitals) {lean="none: a way to describe bonds, with its limits in the text"}
1. The s and p waves of an atom are mixed first, before the neighbours come. As many mixes come out as waves went in.
2. Each mix points one way. For equal mixes, the share of s fixes the angle.
3. A mix makes a $\sigma$ bond with one neighbour, or it holds a lone pair. A p wave that was left out of the mixing can make a $\pi$ bond.
:::

## Read the angle backwards

The formula also runs the other way. Measure the angle, and it tells you which share of s would give it. @fig:mag-share-of-s does this for the molecules that Chapter 11 left with a question.

::: figure fig:mag-share-of-s {fig=p1-12-share-of-s width=0.97}
The share of s in a bond that a given angle asks for. The points are the measured angles of Chapter 11.
:::

In water, 104.5° asks for 20 percent of s in each bond, not far from the 25 percent of methane. The rest of the s wave, 60 percent, then goes to the two lone pairs. In hydrogen sulfide, 92.1° asks for only 4 percent. There the bonds are made of nearly bare p waves, and the s pair stays by itself.

This says the old question again in a sharper form, and that is worth something. But be honest about it: it is not an answer. We put the angle in, and the share came out. The mixing does not tell you *why* sulfur mixes less than oxygen.

## What a double bond is made of

The same tool shows what Chapter 10 draws as two lines. In ethene each carbon atom has three neighbours in one plane, and the angles are near 120°. So take three mixes, sp², for the frame. One of them points to the other carbon atom and makes a $\sigma$ bond. One p wave is left on each carbon atom, across the plane, and these two meet side by side. That is a $\pi$ bond, as in oxygen. @fig:mag-ethene-ethyne-frames has the frame and the cloud.

::: figure fig:mag-ethene-ethyne-frames {fig=p1-12-ethene-ethyne-frames width=1}
The double bond of ethene is one $\sigma$ bond and one $\pi$ bond. The triple bond of ethyne is one $\sigma$ bond and two $\pi$ bonds. The two colours of a $\pi$ cloud are the two signs of one wave, so above and below belong to the same pair of electrons.
:::

So the two lines of a double bond are not two equal things. And this has a result that you can check. A $\sigma$ bond does not mind if one end turns, because it looks the same all the way round. In a $\pi$ bond, both p waves must stand side by side. If one end turned by 90°, the plus side of one wave would meet as much plus as minus, and the bond would be gone. That is why ethane turns easily about its C-C bond at room temperature and ethene does not, and why ethene is flat. It has a second result. Put a different group at each end in place of one hydrogen atom. Then there are two molecules with the same bonds, one with both groups on the same side and one with the groups on opposite sides, and at room temperature the one does not turn into the other.

In ethyne two mixes are enough, sp, and two p waves are left on each atom. The frame is a straight line with two $\pi$ bonds round it. The distance between the carbon atoms goes down with each pair: 153.6 pm in ethane, 133.9 pm in ethene, 120.3 pm in ethyne [@nistgeometry2022].

## Four equal bonds, two different energies

Up to here you could think that a methane molecule *has* four sp³ orbitals, as a chair has four legs. Many people learn it so. Then ask the lamp again. Eight electrons sit in four equal bonds. How many groups should the spectrum show?

One, you would say. The measurement shows two (@fig:mag-methane-two-peaks). Most of the electrons need 13.6 eV [@linstrom2026], and some need much more, 22.9 eV [@grell2020].

::: figure fig:mag-methane-two-peaks {fig=p1-12-methane-two-peaks width=1}
Left: the two groups of outer electrons in methane. The energies are measured. The heights and the widths are drawn: the areas stand for six electrons and for two, while a real lamp does not show each electron with the same strength. Right: four equal bonds that act on each other give one lower level and three equal higher ones.
:::

Does this say that the hybrids are wrong? No, and the reason is a good exercise in what this chapter is about. The four bonds are equal, but they meet at the carbon atom, so they are not independent. Two equal levels that act on each other part, one lower and one higher. What do four do?

::: derivation der:mag-four-bonds (Four equal levels part into one and three)
Let each bond have the energy $\alpha$, and let each pair of bonds act on each other with the coupling $\beta$. An orbital has the amounts $c_1, c_2, c_3, c_4$ of the four. As in @sec:waves-add-or-cancel, what the others do to the first amount has to come out as $E$ times this amount:
$$ \alpha c_1 + \beta\,(c_2 + c_3 + c_4) = E c_1, $$
and the same for the other three. Write $s$ for the sum of all four amounts. Then $c_2 + c_3 + c_4 = s - c_1$, and each of the four lines says
$$ (\alpha - \beta - E)\,c_i = -\beta s. $$

There are two ways out. Either all four amounts are equal. Then $s = 4c_1$, and $E = \alpha + 3\beta$. That is one orbital. Or $s = 0$, and then $E = \alpha - \beta$. The amounts must only add up to zero, as in $(1, 1, -1, -1)$, $(1, -1, 1, -1)$ and $(1, -1, -1, 1)$. These are three orbitals with the same energy.
:::

::: lean der:mag-four-bonds
**A computer checked this.** Lean checked that these two ways out are the only ones when $\beta$ is not zero. It also checked that any four amounts that add up to zero are made of the three orbitals of the text, and in one way only. So there are exactly three with the energy $\alpha - \beta$. The four equations went in as they are. They are a model of a molecule, and a spectrum has to test it.
:::

One and three, so two electrons and six. Put the measured numbers in: $\alpha$ is $-15.9$ eV and $\beta$ is $-2.3$ eV. The lower level is then at $-22.9$ eV and the three higher ones at $-13.6$ eV. Look at the three patterns of signs, too. They are the three directions of space, so these are the orbitals that the 2p waves of carbon make with the hydrogen atoms, and the pattern with four equal amounts is the one of the 2s wave.

So both descriptions lead to the same two groups, if you do them to the end. The mistake was a silent step: from "four equal bonds" to "four electron pairs with one energy".

## The same cloud, cut in two ways

Which orbitals does methane have, then, four equal ones or one and three? Do the sum at one place near the atom. Suppose that the 2s wave has the height 2 there, and the three 2p waves have the heights 1, 1 and 0. One electron in each of the four gives the cloud
$$ 2^2 + 1^2 + 1^2 + 0^2 = 6. $$
The four hybrids are half the sum of the four waves with the signs of the four corners. Their heights are $\frac12(2+1+1+0) = 2$, then $\frac12(2+1-1-0) = 1$, then $\frac12(2-1+1-0) = 1$, and $\frac12(2-1-1+0) = 0$. The cloud is
$$ 2^2 + 1^2 + 1^2 + 0^2 = 6. $$

It comes out equal at every place, for the same reason. @fig:mag-same-total-density shows it for all directions at once.

::: figure fig:mag-same-total-density {fig=p1-12-same-total-density width=1}
Four hybrids (above), or one s and three p orbitals (below). With one electron in each, both sets give the same cloud, and it is a ball.
:::

Eight electrons in four full orbitals have one cloud, and a cloud can be measured. How you cut it into four orbitals is your choice. A cut into four equal bonds is good when you ask about directions, or about one bond at a time. The cut into one and three is good when you ask what one electron needs to leave. A careful group of theorists said it in 2019 in one sentence: "Different types of orbitals are useful for different purposes" [@truhlar2019].

So "carbon is sp³" is not a fact about a carbon atom, as its six protons are. It is a sentence about a description that we chose for a carbon atom with four neighbours.

::: check chk:mixing-for-directions
1. Which mixes describe the frame of a molecule in which the central atom has three neighbours in a plane? How many p waves are left?
2. In ammonia the angle is 106.7°. Is the share of s in its bonds more or less than ¼?
3. How many $\sigma$ bonds and how many $\pi$ bonds does ethyne have?
4. Four equal mixes need one s wave in all. In water, 20 percent of it sits in each O-H bond. How much is left for each lone pair?
5. A friend says: "The spectrum of methane has two groups, so the four C-H bonds are not equal." Where is the mistake?
:::
