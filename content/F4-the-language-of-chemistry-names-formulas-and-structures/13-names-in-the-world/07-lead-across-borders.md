---
title: Lead across Borders
---

**A lab on paper.** You need this page and four or five coloured pencils. The data are the words for lead in 34 countries of Europe, out of the data set of this chapter [@wikidataelements2026].

## The question

In Section 13.4 you made a guess about neighbours: do they use the same word? For hydrogen the answer was mixed. Lead is a harder test, because the metal is much older than chemistry. The Romans made water pipes of it, and nobody in Paris could choose its name in 1787.

Look at @fig:wor-lead-network for a minute. Then guess. The lines are the 61 borders on land between these countries. On how many of them does one family of words stand on both sides? Write down your number: ______.

::: figure fig:wor-lead-network {fig=f4-13-lead-network width=1}
The word for lead in 34 countries [@wikidataelements2026]. A line joins two countries that share a border on land. The boxes stand roughly where the countries lie. Countries with several large languages, and some small ones, are left out.
:::

::: lab lab:wor-element-names (Do neighbours share a word?) {kind=data data=element-names}

**Your work.**

1. **Read.** Say each word aloud. The Cyrillic words of the south are read *olovo*, and those of the east *svinets*. The Greek one is *mólyvdos*.
2. **Sort by ear.** Put words into one family when they sound as if they had one source, and give each family a colour. How many families do you have? Which words have no family?
3. **Count the borders.** Mark each line whose two ends have one colour. How many of the 61 are marked?
4. **Is that much?** Imagine that somebody shuffles the 34 words and deals them out again. Some borders would still join two equal colours, by luck. To find out how many, take a family with $n$ words and count its pairs, $\tfrac12 n(n-1)$. Add this up over your families, and divide by the $\tfrac12 \cdot 34 \cdot 33 = 561$ pairs that there are. Multiply by 61.
5. **Find the walls.** Where does a line run between two colours for a long way, from sea to sea?
6. **Doubt your ear.** Which word did you put into its family with some doubt? What could you look up to decide?

:::

## Compare

Do your own count first. @fig:wor-lead-sorted has ours.

::: figure fig:wor-lead-sorted {fig=f4-13-lead-sorted width=1}
Our sorting by ear, in five families. White boxes have a word of their own. The thick lines are the 27 borders with one family on both sides.
:::

- **The families.** We hear *plumb-* in 6 countries, *blei* in 6, *olovo* in 9, *svin-* in 6 and *lead* in 3. Four words have no family here: the Greek, the Finnish, the Estonian and the Turkish one.
- **The borders.** 27 of 61 lines have one colour at both ends, which is 44 %. If you have 24 or 30, you sorted one or two words in another way.
- **By luck.** The pairs in the families are $15 + 15 + 36 + 15 + 3 = 84$. Of 561 pairs this is 15 %, so shuffled words would give about 9 borders. We count three times as many. Neighbours do share words.
- **The walls.** One runs along the whole east side of France and Italy, where *plomb* and *piombo* meet *Blei* and *svinec*. The second cuts the Slavic languages in two. Poland says *ołów*, Czechia and Bulgaria say *olovo*, while Russia and Ukraine say *svinets*. Slovenia, far away from Russia, has *svinec*.

Now the doubt. An ear hears sounds and not history. We looked up the words [@wiktionaryelements2026]. The Finnish *lyijy* comes from an old Swedish form of *bly*, and the Estonian *plii* from the *blī* of the German merchants on the Baltic coast. So both belong to the family of *Blei*. That gives two more borders, 29. The Hungarian *ólom* sounds like a brother of *olovo*, but its origin is disputed. Without it three borders go away again, and 26 are left.

The number moves by a few, and the answer stays. That is what you want from a count like this. If your result changes from yes to no when one word changes its box, you do not have a result yet.

What does the count not tell? Languages do not end at a border, and we gave one word to each country. Whether a word is shared because the languages are related, as in Portugal and Spain, or because a merchant brought it, as in Estonia, you cannot see from the map. For that somebody has to read old books.

## Change one thing

- Choose tin instead of lead. Be careful with *олово*.
- Take the words for hydrogen in the data set and do the same count. Is the share larger or smaller than for lead?
- Ask the question the other way round: which countries have the same word and no common border? What joins them?
