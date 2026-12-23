---
title: Forty bottles on paper
---

**A lab on paper.** You need this page and a pencil, or a spreadsheet, and no substance at all. No person has tested it yet. A program computed the numbers under "Compare".

## The question

The store of this chapter had ten bottles and five groups. We chose them, so it is no wonder that everything found a place. What happens with forty bottles that nobody chose to be easy? Do the codes on a label tell you the group, so that a computer could do it?

Write down two guesses. Of 40 substances, ______ find their group by the codes only. And ______ have no place in the five groups.

::: lab lab:was-sort-the-registry (Forty bottles on paper) {kind=data data=ghs-registry}

The table has 40 of the substances that this series uses, each with its codes from the common list of the European Union [@clp2026, Annex VI]. We took liquids and solids that a teaching laboratory could own, and left out the gases. The full table is the file `data/F2/ghs-registry/extract/registry.csv` in the folder of this series.

You need four kinds of codes. H224, H225 and H226 stand on a liquid that burns. H271 and H272 stand on something that feeds a fire. H314 is about skin and eyes, and H260 is about water.

| No. | Substance | Codes |
| --- | ------------ | ---------------------------- |
| 1 | acetic acid | H226, H314 |
| 2 | acetone | H225, H319, H336, EUH066 |
| 3 | ammonium chloride | H302, H319 |
| 4 | barium carbonate | H302 |
| 5 | barium chloride | H301, H332 |
| 6 | barium hydroxide | H302, H332 |
| 7 | benzoic acid | H315, H318, H372 |
| 8 | calcium chloride | H319 |
| 9 | citric acid | H319, H335 |
| 10 | copper(II) oxide | H410 |
| 11 | copper(II) sulfate | H302, H315, H319, H410 |
| 12 | dichloromethane | H351 |
| 13 | diethyl ether | H224, H302, H336, EUH019, EUH066 |
| 14 | ethane-1,2-diol | H302 |
| 15 | ethanol | H225 |
| 16 | ethyl acetate | H225, H319, H336, EUH066 |
| 17 | formic acid | H226, H290, H302, H314, H331, EUH071 |
| 18 | hexane | H225, H304, H315, H336, H361f, H372, H411 |
| 19 | hydrogen peroxide | H271, H302, H314, H332 |
| 20 | iron(II) sulfate | H302, H315, H319 |
| 21 | methanol | H225, H301, H311, H331, H370 |
| 22 | nitric acid | H272, H314, H330, EUH071 |
| 23 | oxalic acid | H302, H312 |
| 24 | phosphoric acid | H314 |
| 25 | potassium hydroxide | H302, H314 |
| 26 | potassium permanganate | H272, H302, H361d, H410 |
| 27 | propan-2-ol | H225, H319, H336 |
| 28 | propanoic acid | H314 |
| 29 | salicylic acid | H302, H318, H361d |
| 30 | silver nitrate | H272, H314, H410 |
| 31 | sodium | H260, H314, EUH014 |
| 32 | sodium carbonate | H319 |
| 33 | sodium hydrogensulfate | H318 |
| 34 | sodium hydroxide | H314 |
| 35 | sodium hypochlorite | H314, H410, EUH031 |
| 36 | sulfuric acid | H314 |
| 37 | trichloromethane | H302, H315, H319, H331, H351, H361d, H372 |
| 38 | zinc chloride | H302, H314, H410 |
| 39 | zinc oxide | H410 |
| 40 | zinc sulfate | H302, H318, H410 |

**Your work.**

1. **By code.** Give the group "liquids that burn" to each substance with H224, H225 or H226, and "oxidizers" to each one with H271 or H272. Count what is left.
2. **By name.** Look at the rest. Which are acids, which are bases, which are salts or other solids? The name helps with most of them.
3. **Two groups.** Find the substances that are an acid and also stand in one of the two groups of step 1. What does the store of @sec:was-groups do with each of them?
4. **No group.** Which substances fit into none of the five? Say in half a sentence what is special about each.
5. **One code, many groups.** Mark each substance with H314. In how many of your groups does it turn up?
6. **The alphabet once more.** Leave out the ones without a group. The others stand on a shelf in the order of the table. Count the gaps where @fig:was-matrix says "apart". Is that better than bottles that somebody put on the shelf with closed eyes?

:::

## Compare

Do your own sorting first. @fig:was-lab-forty has ours.

::: figure fig:was-lab-forty {fig=f2-13-lab-forty-bottles width=1}
Forty substances in their groups. Each circle has the number of the table. Three stand between two groups, and five stand outside.
:::

**By code.** Nine have a code for a liquid that burns, and four have a code for an oxidizer. The other 27 do not say it in a code. So a program that reads only the codes stops at 13 of 40.

**By name.** Eight are acids and nothing else, four are bases, and ten are salts or oxides. Benzoic acid (7) and salicylic acid (29) are powders. For them the hazard comes before the form, so they stand with the acids and not with the salts. Two names mislead. Sodium hydrogensulfate (33) gives off hydrogen ions in water and counts as an acid, and a solution of sodium carbonate (32) is basic.

**Two groups.** There are three. Acetic acid (1) and formic acid (17) are acids that burn. The matrix says "ask" for the first, and the second is like it. Nitric acid (22) is an acid and an oxidizer, and it gets a place of its own. You did not need its codes for that, but they say the same: H272 and H314 stand side by side.

The common list is the least that a label must show, and a maker can add codes. For propanoic acid (28) it has only H314, but in the reports of companies that PubChem sums up, one in five adds H226 [@pubchempropanoic2026]. With that code it is an acid that burns, and it is judged like acetic acid.

**No group.** Dichloromethane (12) and trichloromethane (37) are liquids with chlorine in them. No code for fire stands on them, and they are neither acids nor bases. For their waste there was a bottle in @sec:was-five, and the store needs a place for them as well. Ethane-1,2-diol (14) is a liquid with no more than H302. Sodium (31) has the flame on its label, like acetone. But its code is H260, and it says that water is the danger, so it does not belong beside anything that is a solution. Sodium hypochlorite (35) is what bleach is made of. It stays apart from each acid, and @sec:was-kitchen said the same for the cupboard at home.

If you put the diol to the solvents or the hypochlorite to the bases, you have a reason, and a person in charge might agree. In a real store you would write "ask" and not decide it by yourself.

**One code, many groups.** H314 stands on 13 substances. They are acids, bases, oxidizers, liquids that burn and one salt, and two have no group. So this code turns up in every one of the five groups. It tells you to protect your skin, and it says nothing about the neighbour.

**The alphabet once more.** Without the five, 35 bottles are left, with 34 gaps. In 22 gaps the table says "apart", in 3 "ask" and in 9 "together". What would closed eyes give? Among the 35 bottles there are $35 \times 34/2 = 595$ pairs, and 461 of them should part, which is 77 percent. So a shelf without any order has about 26 bad gaps of 34. The alphabet has 22. It does a little better because some names begin with the metal, and salts of one metal stand side by side.

**What can you conclude?** For these 40 substances the codes of the common list are not enough to find the group, and the name with Section 10 of the data sheet is. The number 13 of 40 belongs to our choice of substances. With more solvents in the table it would be larger. The reason does not depend on the choice. A code says what a substance can do to you or to a fire, and a store asks what it does to the bottle beside it. And the group is only the first step. Two bottles of the same group may still have to part, as nitric acid and acetic acid do, and the data sheet says so.

## Change one thing

- Make a sixth group, and give it a name. Which of the five substances outside does it take in, and which of the old groups must stand apart from it? Which one would you ask about first?
- Put the 35 bottles in the order of their second letter. Count the gaps again. Do you expect 22, 26 or something else?
- Take ten more rows of the file with your eyes closed. How many of them are gases or have the entry "none"? What does the store need for them that has not been in this chapter?
