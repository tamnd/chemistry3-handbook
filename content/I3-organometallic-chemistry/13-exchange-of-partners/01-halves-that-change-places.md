---
title: Halves That Change Places
---

## Two and four from three {#sec:mts-two-and-four}

In the 1950s and 1960s chemists in the petroleum industry saw something that nobody had asked for. Over certain catalysts with molybdenum or tungsten propene turned into two other alkenes, ethene and but-2-ene [@nobelchemistry2005background].

$$\ce{2 CH3-CH=CH2 <=> CH2=CH2 + CH3-CH=CH-CH3}$$

Count the carbon atoms: 3 and 3 have become 2 and 4. Count the bonds: two double bonds before, two after. Nothing was burned, nothing was added, and no hydrogen atom had to move. It looks as if somebody had cut both molecules in the middle of the double bond and had put the wrong halves together.

Is that what happened? It could also be that a methyl group went over from one molecule to the other. That would be a cut at a *single* bond, and it gives the same two products. The answer came from heavy hydrogen. But-2-ene with only light hydrogen and but-2-ene with only heavy hydrogen were mixed, and out came a but-2-ene with four of each [@wikipediaolefinmetathesis2026]. Each half has four hydrogen atoms, $\ce{=CH-CH3}$. So whole halves had changed places, and the cut was at the double bond.

::: definition def:mts-olefin-metathesis (Olefin metathesis) {lean="none: the name of a reaction"}
In an **olefin metathesis** the double bonds of alkenes open between their two carbon atoms, and the halves come together again with other partners. The number of double bonds stays the same.
:::

*Olefin* is the old name of an alkene, and *metathesis* is Greek for a change of places. M1 has used this reaction to open rings and to make long chains, and it has a rule for it: cut and swap (@law:rop-cut-and-swap). There it was enough to know *what* comes out. Here we ask how.

## Something strong is cut {#sec:mts-strong}

The question is a serious one, for a double bond between two carbon atoms is one of the strong bonds. If it broke in the middle, each half would be a free carbene, a carbon atom with two partners and two electrons that have nobody. Such a thing falls on the next molecule that it meets. A flask full of them would give a hundred products and not two.

So the halves are not free. Somebody holds them all the time, and the only candidate is the metal. There are two ways to do it, and around 1970 both of them had their friends.

::: figure fig:mts-pairs {fig=i3-13-pair-by-pair width=1}
Pair by pair. The metal holds two whole alkenes. For a moment four carbon atoms form a square, and then it opens the other way. A colour stands for a half. This was the first idea, and it is wrong.
:::

*Pair by pair.* Two alkenes sit side by side on one metal. All four halves let go and take hold again, and two new alkenes leave. Between two such exchanges the metal is empty. Most people thought so, and one of them was a young chemist in Michigan, Robert Grubbs, who had a version of his own [@grubbslecture2005].

::: figure fig:mts-halves {fig=i3-13-half-by-half width=1}
Half by half. The metal holds one half all the time. An alkene comes, leaves one of its halves on the metal and takes the old one away.
:::

*Half by half.* The metal always holds *one* half, with a double bond of its own. When an alkene comes, the metal gives its half away and gets another one for it. Between two exchanges the metal is not empty. It remembers.

Which one is it? If you look at propene only, you cannot know. Both paths give ethene and but-2-ene, in the same amounts, and they end at the same mixture.

## The trick with the ring {#sec:mts-ring-trick}

::: figure fig:mts-partners {fig=i3-13-ring-and-chain width=1}
The two partners, and the halves in two colours. The ring has two equal ends when it opens. The chain gives two different halves, one with 2 carbon atoms and one with 3.
:::

Chauvin's test needs two partners. Pent-2-ene, $\ce{CH3-CH=CH-CH2-CH3}$, gives two *different* halves: one with two carbon atoms, call it A, and one with three, call it B. The ring gives a piece with *two* open ends and five carbon atoms. So a chain with one ring in it has the ring piece in the middle and one half at each end. It can be

- A, ring, A: $2 + 5 + 2 = 9$ carbon atoms,
- A, ring, B: $2 + 5 + 3 = 10$,
- B, ring, B: $3 + 5 + 3 = 11$.

With two rings in the chain you get 14, 15 and 16, and so on. These are the groups of three.

Now let each of the two ideas make its first chain.

*Pair by pair.* One ring and one pentene meet. The ring opens, and its two ends get the two halves of *this one* pentene: A at one end and B at the other. So the first chain has 10 carbon atoms, and so has the next, and the next. Chains with 9 and 11 can only come later, when pentene has already changed into but-2-ene (A and A) and hex-3-ene (B and B), or when finished chains exchange their ends.

*Half by half.* The metal holds a half that some pentene has left there, A or B. It opens a ring, and this half is now at one end of the chain, while the metal sits at the other end. Then the *next* pentene comes. It gives its A or its B to the other end. This pentene knows nothing about the first one. The two ends are two throws of a coin.

::: proposition prop:mts-one-two-one (One, two, one) {lean="none: a count of four equal cases, shown in the text"}
If each end of a chain gets a half A or B independently of the other end, and both halves are equally frequent, then the chains with A and A, with A and B, and with B and B have the shares $\tfrac14$, $\tfrac12$ and $\tfrac14$. This holds from the first chain on.
:::

The reason takes one line. There are four equal cases, AA, AB, BA and BB, and AB and BA are the same chain read from two sides.

So the two ideas differ at the beginning: 0, 100, 0 against 25, 50, 25. And in the end? In the end every double bond has been opened many times, no end remembers where it came from, and *both* ideas give 25, 50, 25.

::: figure fig:mts-first-minutes {fig=i3-13-first-minutes-decide width=1 interactive=first-minutes-decide}
The share of the middle chain against the share of the pentene that has already changed. The lower line is the path half by half. The upper curve is the path pair by pair, computed with the assumption that every double bond of a chain is equally easy to open. The points are two of Chauvin's runs [@chauvinlecture2005].
:::

Follow the upper curve from left to right. It starts at 100 and falls, because the ends of the finished chains exchange as well. At 50 on the horizontal axis the pentene is mixed to the end: half of it is still pent-2-ene, a quarter is but-2-ene, and a quarter is hex-3-ene. There the curve meets the straight line. A sample from the right side of the picture says nothing. You must take one from the left.

## Seven minutes {#sec:mts-seven-minutes}

::: figure fig:mts-runs {fig=i3-13-three-runs-of-chauvin width=1}
The numbers behind the opening picture, as amounts relative to each other [@chauvinlecture2005]. The first two runs have a catalyst with tungsten and tin, the third one has tungsten and aluminium. The last column is for the chains with one ring.
:::

::: example ex:mts-three-peaks (Seven minutes decide)
*The question.* After 7 minutes the chains with 9, 10 and 11 carbon atoms stood at 4.5, 9.5 and 4.3. Which path do they fit?

*The shares.* The sum is $4.5 + 9.5 + 4.3 = 18.3$. So the shares are
$$\frac{4.5}{18.3} = 24.6\ \%, \qquad \frac{9.5}{18.3} = 51.9\ \%, \qquad \frac{4.3}{18.3} = 23.5\ \%.$$

*How early is it?* Look at the other partner. Butenes, pentenes and hexenes stood at 9.3, 58 and 8.8, sum 76.1. So $18.1/76.1 = 24\ \%$ of the pentene had changed. This is about half of the way to the end, which lies at 50 %.

*What the two paths foretell.* Half by half: 25, 50, 25. Pair by pair, read at 24 % in @fig:mts-first-minutes: about 15, 69, 15.

*The answer.* The measured middle peak is at 52. It is 2 away from the one path and 17 away from the other. The path half by half fits.

*And after 14 minutes?* The shares are 23.5, 52.6 and 23.8. That looks even better in a lecture, but the pentenes are 46 % of their group by then. They are mixed to the end. Both paths foretell 25, 50, 25 there, so this run decides nothing.
:::

This is worth a moment. The finest numbers of the table, one after 14 minutes and one after a day, are the ones that cannot answer the question. The answer sits in the run that somebody stopped early.

::: figure fig:mts-check-first {fig=i3-13-check-what-comes-first width=1}
For @chk:mts-what-comes-first. Three sets of bars. Two of them are foretold by the two paths for the first moment.
:::

::: check chk:mts-what-comes-first
A ring of *eight* carbon atoms with one double bond, cyclooctene, is mixed with equal amounts of two chains: but-2-ene (two halves with 2 carbon atoms) and oct-4-ene (two halves with 4).

1. Which numbers of carbon atoms can a chain with one ring have?
2. Which of the bars in @fig:mts-check-first does the path pair by pair foretell for the first moment? And the path half by half?
3. The third set of bars belongs to neither path. Is there a time at which it could still be right?
:::

## A hole, and how it was closed {#sec:mts-hole}

Is the case closed with that? Be as strict as the friends of the other path were. They could say: "The metal holds the ring and the pentene as a pair, and it does not let the new chain go at once. The chain stays for a while and exchanges its ends with other pentenes. When you see it for the first time, it is mixed already." With this extra idea the pair path gives 25, 50, 25 as well.

To close the hole one needs a test in which a product cannot come back to the metal. Grubbs, who had first believed in pairs, made such a test with his group [@grubbslecture2005]. They took octa-1,7-diene, a chain with a double bond at each end. When its two ends exchange, a ring of six closes, cyclohexene, and an ethene leaves. Cyclohexene does not open again. The trick is once more in the label: half of the dienes had heavy hydrogen at both ends, $\ce{CD2=}$, and the other half had light hydrogen, $\ce{CH2=}$.

Now ask where the two ends of an ethene come from. If a whole molecule closes on itself and lets its own two ends go together, ethene is either all heavy or all light. If the metal carries one end away and gives it to the next molecule, then mixed ethene with two D and two H comes at once. The strictest form of the pair path foretells 1 : 0 : 1 for heavy, mixed and light. Other forms go up to 1 : 1.6 : 1. The path half by half foretells 1 : 2 : 1.

Found was the mixture of chance, and it was there from the start and did not come from later exchanges [@grubbslecture2005]. Grubbs had shown that his own first idea was wrong, and he told it so in Stockholm.

What we have now is a path that fits all these tests, and others that do not. That is as much as an experiment can say about a [[reaction-mechanism|mechanism]]. But something in the picture is still a white spot. The metal gives one half away and gets another one. *How* does it do that?
