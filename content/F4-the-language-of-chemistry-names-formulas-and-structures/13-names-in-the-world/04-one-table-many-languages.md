---
title: One Table, Many Languages
---

Hang the periodic tables of ten countries side by side. The numbers are equal, and so are the symbols. Only the words change. What can you learn from words that you cannot read?

## Two families for one metal {#sec:wor-sodium-names}

Sodium has the symbol Na. There is no N in the English word and no a, so a beginner asks at once: why Na? The answer stands on the walls of the other countries.

Two words were made at almost the same time. In 1808 Humphry Davy took *soda* and made *sodium* of it. Jöns Jacob Berzelius, a little later, used *natron*, the old name of the same white salt, and made *natrium* [@wiktionaryelements2026]. The symbol comes from the second word. The English word comes from the first.

::: example ex:wor-sodium (Counting two families)
*An open data base has the word for sodium under 203 codes of languages. How do the words divide, and can you find the family of a word in a script that you do not read?*

*Solution.* We wrote a program that looks only at how a word begins. There are 81 words that begin with the sound *natr-*, such as the Vietnamese *natri*, the Russian *натрий* and the Greek *νάτριο*. Another 101 begin like *soda*: *sodio*, *sód*, *sodyum* and the Hindi word, which sounds like "sodiyam". In 16 more stands the Chinese character 鈉 or its sound, *nà*. It was made for the first part of *natrium* [@wiktionaryelements2026]. That leaves 5 words that we could not place.

*Check.* $81 + 101 + 16 + 5 = 203$. The families do not follow the borders of the continents: Portugal and India say *sod-*, and Iceland, Vietnam and Finland say *natr-*.

*What the count does not say.* The data base has three rows for English and more than ten for Chinese. So these are counts of rows and not of languages, and much less of people [@wikidataelements2026].
:::

::: figure fig:wor-sodium {fig=f4-13-sodium-in-the-world width=0.8}
The 203 words for sodium in the data set [@wikidataelements2026], sorted by their beginning.
:::

## The acid maker {#sec:wor-acid-maker}

Oxygen is more fun, because many languages did not borrow the word. They translated it. In 1787 the authors in Paris built *oxygène* from two Greek words, "acid" and "I beget" (Chapter 1). In German this became *Sauerstoff*, a sour substance. The Russian *кислород* is the sour thing that gives birth. In Japan, in 1834, Udagawa Yōan put the sign for acid in front of the sign for element: 酸素.

::: figure fig:wor-acid-maker {fig=f4-13-acid-maker width=1}
Oxygen in twelve languages, with what the word says [@wiktionaryelements2026]. Eight say acid or sour, three go their own way, and Vietnamese has borrowed the sound.
:::

You know since Chapter 1 that Lavoisier was wrong about the acids. There is none of his oxygen in $\ce{HCl}$. But by then the mistake had been translated into many languages of Europe and Asia, and there it stays. A name is only a label, even when it looks like a sentence.

A few languages chose another idea, and three of them were lucky. In Danish oxygen is *ilt*, from the word for fire. In Lithuanian it is *deguonis*, from "to burn", and in Polish *tlen*, from "to smoulder". Things do burn in oxygen, so these names are right. The Chinese 氧 comes from a word for "to nourish", and this is not wrong either.

Hydrogen had the better start. Its Greek name means "water maker", and it does make water when it burns. So the many translations are correct too: *Wasserstoff*, *vodík*, *vety*, 水素. @fig:wor-element-map shows who translated and who borrowed.

::: figure fig:wor-element-map {fig=f4-13-element-map width=1}
The word for hydrogen, on a map. A filled mark: the word has "water" of the language itself in it. An open mark: the sound was borrowed from the French word. In Sweden stands *väte*, from the word for "wet". A violet mark: another idea, "burn" in Denmark and "light in weight" in China [@wiktionaryelements2026].
:::

Do neighbours do the same? Mostly in the north and the east of Europe, and not in the west and the south. But Hungary borrowed among neighbours who translated. A data lab at the end of the chapter lets you test such a guess on more words.

## A sign that tells you the state {#sec:wor-characters}

Chinese writes an element with one character, and most of these characters were made for the purpose. They have two parts. One part gives the sound, and the other tells you something that no European name does. Look at @fig:wor-characters before you read on. Which part do three metals share?

::: figure fig:wor-characters {fig=f4-13-characters-of-elements width=1}
Four kinds of characters. The part in colour says: a metal, a gas, a liquid, or a solid that is not a metal [@wikipediaeastasia2026].
:::

The part for *metal* is in sodium, potassium and nearly all the others. The part for *gas* is a roof over oxygen, hydrogen and chlorine. Bromine has the drops of *water*, because it is a liquid, and iodine has the sign for *stone*. A child who knows four signs can sort the periodic table by state, without any chemistry.

The system has its own trouble. Tin and selenium have different characters, 锡 and 硒, but both are read *xī* [@wikipediaeastasia2026]. On paper nobody mixes them up. On the phone somebody will.

New elements need new characters. For the four elements of Section 13.1 a committee in China published them in January 2017. Three of the four in the short script could not be typed at first. Computers learned them only in June 2018, when they got a place in the list of all characters, Unicode [@wikipediaeastasia2026].

## Two styles in one country {#sec:wor-vietnamese}

A country can also have two sets of names at once. In Vietnam grandparents learned *natri clorua* for table salt, and their grandchildren learn *sodium chloride*. Since the school programme of 2018 compounds have the names of IUPAC in English. Thirteen elements keep the word that everybody uses in daily life (@fig:wor-vietnamese), and the others have their English names [@wikipediaeastasia2026].

::: figure fig:wor-vietnamese {fig=f4-13-vietnamese-names width=1}
The thirteen elements that keep a Vietnamese name. Under the table stand two names of one salt.
:::

This gives odd pairs. The element is *natri*, but its salt is *sodium chloride*. Is that bad? The market and the pharmacy use the old words, the articles on the internet use the new ones, and a student needs both. It is the lesson of Chapter 1 again: old names do not die because somebody has written a rule.

Before you cross a border with a word, look out for one trap. The Bulgarian word *олово* is lead. The Russian word *олово* is tin [@wiktionaryelements2026]. The letters are the same, and the metals are not.

## Compare the key {#sec:wor-compare}

So two different words can mean one substance, and one word can mean two. Then how do you decide?

::: definition def:wor-same-substance (When two labels mean the same substance) {lean="none: a rule for comparing labels"}
Two labels mean the same substance when they lead to the same structure. Do not compare the words. Compare what does not depend on a language: the InChIKey or the CAS number, or the formula together with the drawing.
:::

::: figure fig:wor-six-labels {fig=f4-13-six-labels-one-substance width=1}
One substance in six languages [@wikidatalabels2026]. Three things are equal on all the labels, and none of them is a word.
:::

Remember the two places where even the key needs help. Cisplatin has the same standard key as its partner with the chlorides on opposite sides, so there you need the CAS number. And a salt with water in its crystals has another key than the dry salt, although a careless label may call both by one name.

::: check chk:languages
1. The symbols K and Na do not fit the English words *potassium* and *sodium*. The Vietnamese words are *kali* and *natri*. What do you conclude?
2. In Czech oxygen is *kyslík* and hydrogen is *vodík*. In Czech *voda* is water. What does *kyslý* mean, most probably?
3. Three characters: 氦, 锂, 硅. The elements are lithium, silicon and helium. Which is which? Use @fig:wor-characters.
4. Two bottles say *Citronensäure* and *kwas cytrynowy*. Give two ways to find out if it is the same substance.
:::
