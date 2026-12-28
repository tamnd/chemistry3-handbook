---
title: Six messages of one gene
---

**A lab on paper.** You need a pencil, squared paper and a ruler.

## The question {#sec:rnp-six-question}

A database lists six messages for the gene of insulin. How many different proteins do they give? I expect that there are ______ .

::: lab lab:rnp-messages-of-insulin (Six messages of one gene) {kind=data data=B3/messages-of-insulin}

The table is from Ensembl [@ensemblinsulin2026]. The places are counted along the copy of the gene, and place 13 is letter 1 of the gene as this book counts it. "1 to 80" means that all letters from 1 to 80 are in the message.

| Message | First piece | Second piece | Last piece | Stop word |
| --- | ---: | ---: | ---: | --- |
| INS-201 | 1 to 80 | 234 to 437 | 1225 to 1443 | yes |
| INS-202 | 13 to 54 | 234 to 437 | 1225 to 1443 | yes |
| INS-203 | none | 18 to 437 | 1225 to 1443 | yes |
| INS-204 | none | 64 to 437 | 1350 to 1439 | no |
| INS-205 | none | 251 to 437 | 1261 to 1370 | yes |
| INS-206 | 13 to 54 | 234 to 437 | 1233 to 1443 | no |

In all six the text for the protein begins at place 251, with AUG. In INS-202 it ends at place 1370, with the stop word.

**Your work.**

1. **Letters.** How many letters has each message?
2. **To scale.** Draw the six messages below each other, 1 mm for 10 letters. Draw the pieces as boxes and what is cut out as a thin line. Mark place 251 in each row.
3. **What is different behind 251?** All six have the piece up to 437. For each message write down how many letters are missing at the beginning of the last piece, compared with INS-202.
4. **Divide by three.** For which messages do the words behind the seam stay the same as in INS-202?
5. **Proteins.** Which messages give the same protein? How many amino acids has the protein of INS-205, if INS-202 gives 110?
6. **One sentence.** Write down one thing that this list does not tell you.
:::

## Compare {#sec:rnp-six-compare}

*Step 1.* 503, 465, 639, 464, 297 and 457 letters.

*Step 2.* The first three rows are in @fig:rnp-three-messages.

*Step 3.* None for the first three. INS-204 lacks $1350 - 1225 = 125$ letters, INS-205 lacks 36, and INS-206 lacks 8.

*Step 4.* For the first three, and for INS-205, because $36 = 3 \times 12$. In INS-204 and INS-206 the rest is 2. There each word behind the seam is another one, and the right stop word is not read. This is why their column says "no".

*Step 5.* INS-201, 202 and 203 give the same 110 amino acids. INS-205 gives $110 - 12 = 98$. The twelve are numbers 63 to 74. They lie in a stretch that is cut out of the protein later and is not in the insulin of the blood [@uniprotinsulinhuman2026]. Would the short chain still fold and be cut in the right way? The table cannot tell, and we have read no test of it.

So six messages give two proteins that end in the right place, and two texts without an end. A cell has a control that finds messages without a stop word and destroys them.

*Step 6.* Our sentence is: "The list does not say which of these messages a cell does make, and how much of each." A message is in the list because somebody once found a piece of it. One slip among a million right ones is enough.

## What these numbers cannot do {#sec:rnp-six-limits}

A list has no column for *how often*. To fill it you must count messages in a certain tissue on a certain day. It has no column for *what for* either. And some of the six begin or end in the middle of a piece, as INS-205 does with the first letter of the text. Perhaps the message was longer, and only a part of it was found.

The list also changes. We took it in December 2026. If you look today and find seven, neither of us has made a mistake.
