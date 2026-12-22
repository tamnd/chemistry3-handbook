---
title: Twelve Rows from a Shop
---

**A lab with web pages.** You need the table below, a pencil, and the pages of PubChem. A program compared the table with the records, and no person has done the lab yet. You need no substance for it, only its codes.

## The question

A shop sends you its list of twelve substances. A tired hand typed it. Which rows can you trust? The list is invented, and so is the shop, but its mistakes are of the kinds that you have met in this chapter. Guess first: how many of them will the check digit find?

::: lab lab:smi-sixty-keys (Who typed this list?) {kind=data data=f4-names}

**The table.** The number in the last column leads to the record. The address of the page is `pubchem.ncbi.nlm.nih.gov/compound/` with this number at the end.

| | Substance | CAS number | InChIKey | Record |
| -- | ------------- | ----------- | ------------------------------ | -------- |
| 1 | caffeine | 58-08-2 | RYYVLZVUVIJVGH-UHFFFAOYSA-N | 2519 |
| 2 | ethanol | 64-17-5 | LFQSCWFLJHTTHZ-UHFFFAOYSA-N | 702 |
| 3 | citric acid | 77-92-9 | KRKNYBCHXYNGOX-UHFFFAOYSA-N | 311 |
| 4 | acetic acid | 64-19-7 | QTBSBXVTEAMEQO-UHFFFAOYSA-M | 176 |
| 5 | vanillin | 112-33-5 | MWOOGOJBHIARFG-UHFFFAOYSA-N | 1183 |
| 6 | salicylic acid | 69-77-2 | YGSDEFSMJLZEOE-UHFFFAOYSA-N | 338 |
| 7 | (−)-carvone, spearmint | 6485-40-1 | ULDHMXUKGWMISQ-VIFPVBQESA-N | 439570 |
| 8 | L-alanine | 56-41-7 | QNAYBMKLOCPYGJ-REOHCLBHSA-N | 5950 |
| 9 | iron(III) oxide | 1309-37-1 | LIKBJVNGSGBSGK-UHFFFAOYSA-N | 518696 |
| 10 | cisplatin | 14913-33-8 | LXZZYRPGZAFOLE-UHFFFAOYSA-L | 5702198 |
| 11 | β-D-glucose | 492-61-5 | WQZGKKKJIJFFOK-VFUOTHLCSA-N | 64689 |
| 12 | paracetamol | 103-90-2 | RZVAJINKPMORJF-UHFFFAOYSA-N | 1983 |

**Your work.**

1. **Without the network.** Test all twelve CAS numbers by their last digit. Which one falls out?
2. **Still without it.** Look at the last letter and at the middle part of each key. For three substances you know more than the letters say: is an acid the same as its ion, and does a substance with a hand have a key with a hand? Mark what looks odd.
3. **The records.** Open the page of each substance. Go to *Names and Identifiers*. Compare the key first, and then look for the CAS number in the list.
4. For each row write one of three words: *right*, *wrong*, or *ask*. For a wrong one, say what the code belongs to, if you can find out.
5. **Two rows need more than a yes or no:** 9 and 10. Remember what an InChI does with a bond to a metal (@sec:smi-chance).

:::

## Compare

Five rows are wrong, six are right, and one makes you ask. @fig:smi-shop-list shows which test finds which mistake.

::: figure fig:smi-shop-list {fig=f4-12-which-test-finds-it width=1}
The five wrong rows and four tests. A full field means that the test finds the mistake.
:::

- **Row 5: found by the check digit.** The sum for 112-33 is 24, so the last digit would have to be 4. Two digits changed places, and the number of vanillin is 121-33-5.
- **Row 6: not found by it.** The sum for 69-77 is $7 + 14 + 27 + 24 = 72$, and the last digit is 2. The number passes, but it is not in the record of salicylic acid. The right one is 69-72-7. The check digit and its neighbour changed seats, and they differ by 5. This is the gap that @der:smi-check-digit left open.
- **Row 4: the last letter.** M means one $\ce{H+}$ less. This is the key of the ion in a salt, and the row is about the acid.
- **Row 7: the hand.** The first part agrees, so formula and bonds are right. The middle part belongs to the other carvone, the one of caraway. If you order by this key, your chewing gum will taste of rye bread.
- **Row 10: only a person finds it.** The check digit is right. The key is right. The CAS number even stands in the record. But the record holds both forms under one key, and 14913-33-8 is the number of the *trans* form, which is no medicine. You must read which name belongs to which number.
- **Row 9: ask.** The CAS number is right, and the key differs from the record. Nobody made a mistake here. The shop drew ions, and the record has bonds. The formula tells you that both drawings mean $\ce{Fe2O3}$.
- **Row 11: right.** In the record, though, another number may come first: 9001-37-0, which belongs to an enzyme.

So the check digit finds one mistake of five. That sounds poor after the 91 percent of @ex:smi-caught. The two numbers answer different questions. The 91 percent are for single slips of the finger. Our tired hand did other things too: it copied from a wrong line, and it mixed up twins. No digit can warn you of that.

## Change one thing

- Look up the twelve substances in Wikipedia. When we read its pages in December 2026, the box about iron(III) oxide had the same key as PubChem. For glucose it gave a key with the middle GASJEMHNSA. The first part agrees with row 11. What did the maker of that key leave open? Chapter 6 has two rings of glucose.
- Choose ten more names from packets at home and make a list of your own, with two mistakes in it. Give it to a friend. You need only the labels, so every packet stays closed. If you are a child, leave cleaning products and medicines to an adult.
- Suppose the shop may add one column to its list. Which one would find the most mistakes: the molar mass, the SMILES, or the name in another language?
