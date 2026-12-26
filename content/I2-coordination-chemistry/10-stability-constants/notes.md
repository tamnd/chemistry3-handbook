---
title: Notes
---

## History

::: note {for=history}
Jannik Bjerrum had a famous father. Niels Bjerrum worked in the same city on acids and on ions in water, and "Bjerrum" in a book of chemistry can be the one or the other. The son began with copper and ammonia, in three papers of 1931, 1932 and 1934 [@bjerrum1931; @bjerrum1932; @bjerrum1934]. In 1941 came the general method with the glass electrode, which made it possible to do in days what the air stream had done in weeks [@wikipediastability2026].

Before him one asked for *the* complex: which formula, and one constant. He asked how many ligands an ion holds *in the mean*, and let the number be 1.58. For a chemist of his time a broken number must have looked like dirt in the glass. It was the key that opened the door to all the steps.

The words "Irving-Williams series" come from a note of 1948 and a paper of 1953 [@irving1948; @irving1953]. We have read only their titles, and the thesis of 1941 we have not opened.
:::

## Where it is used today

The grass in a soil full of lime was one case (@sec:stb-soil). The same sums run wherever a metal and several ligands meet in water. A program for waters in the ground has a file with thousands of constants, of which we have used a few dozen [@phreeqcminteq2024]. It takes the totals that a laboratory has measured, does what you did by halving, for all metals and all ligands at once, and prints the shares.

Chemists who look for a metal in a sample want one step with a huge constant and nothing between. For this reason they use ligands that hold with many hands. How that works in hard water is told in A1. Why many hands hold so well is the question of the next chapter.

## Where it goes

Chapter 11 puts ammonia and en side by side and asks why one molecule with two hands holds so much better than two molecules with one. Chapter 12 asks how long a ligand stays. A large constant gives no answer to that. Chapter 13 uses the row of metals and the halving to take metals apart.

## Other books

The three papers on copper are free to read, in German, and the one of 1945 in English. Look into the tables even if you do not read German: a table of 1931 has the same columns as yours in @sec:stb-glasses-question. The page of Wikipedia on stability constants has the methods, the programs and many words for the same thing [@wikipediastability2026].

If you want to look up a constant, look for the salt and the temperature first. A table that does not give them is not worth your time.

## Talk about it

1. The mean of a class test is 6.3 of 10 points, and nobody has 6.3. When is a mean a useful number, and when does it hide the interesting part?
2. Bjerrum needed up to 250 litres of air for one number. What would make you trust such a number more: a second one of the same kind, or one of another kind?
3. An equation can be balanced and still be the wrong story. Do you know another case from this book?

## The hazards of the substances {#sec:stb-hazards}

This chapter needs no substance. The glasses are drawings with computed colours, and the solutions are numbers from tables. Nothing here is a reason to buy, open or mix one. If you meet one of these in a laboratory, its own label counts. The lines below are shortened. It is not a full list, and a substance that is missing here is not harmless.

| Substance | Lines |
| --- | --- |
| ammonia in water | severe burns of the skin and damage to the eyes (H314); its gas may irritate the airways (H335); poisonous for life in water (H400) [@pubchem2026] |
| nickel(II) salts, here nickel sulfate | harmful if swallowed or breathed in (H302, H332); irritates the skin (H315); may cause allergy of the skin and of the airways (H317, H334); may cause cancer when breathed in (H350i); may damage the unborn child (H360D); damages organs after a long time (H372); poisonous for life in water, with effects that last long (H410) [@pubchem2026] |
| cobalt(II) salts, here cobalt(II) chloride | harmful if swallowed (H302); serious damage to the eyes (H318); may cause allergy of the skin and of the airways (H317, H334); may cause cancer (H350); may damage fertility or the unborn child (H360); poisonous for life in water (H410) [@pubchem2026] |
| copper(II) salts, here copper sulfate | harmful if swallowed (H302); irritates the skin (H315); serious damage to the eyes (H318); poisonous for life in water, with effects that last long (H410) [@pubchem2026] |
| ethane-1,2-diamine (en) | a liquid that burns, and its vapour too (H226); harmful if swallowed or breathed in (H302, H332); toxic or harmful on the skin (H311, H312); severe burns of the skin and the eyes (H314); may cause an allergy of the skin (H317), and allergy or asthma when breathed in (H334) [@pubchem2026] |

## Credits for the pictures and the data {#sec:stb-credits}

- *The constants with ammonia and with en* are from tables in the papers of Jannik Bjerrum [@bjerrum1931; @bjerrum1932; @bjerrum1945]. The numbers that we use, his thirteen glasses and his measured light are in the data set `copper-ammonia-1931`. A program compares them with each other. No person has compared them with the pages so far.
- *The constants at an ionic strength of 0* are from the file `minteq.v4.dat` of the program PHREEQC [@phreeqcminteq2024]. The manual of the program MINTEQA2 tells where most of them come from [@epaminteqa2supplement1999]. One number for comparison is from another file of the same program [@phreeqcllnl2026]. The first papers behind these files were not opened.
- *The colours of the glasses* are computed from the light of 1932 and a formula for the eye. Between 520 nm and the violet nothing was measured, and we let the band end like a bell curve. So the colours are a good guess and no photograph.
- *The shapes of the complexes* are ideal and not measured.
- *The soil* is from a paper of 2014 [@schenkeveld2014]. The picture is a model.
- All shares, means, differences and factors are our own sums. A program made the main ones a second way.
