---
title: A record is a claim
---

The number 129.171 is nothing. It could be a price. With "Å³" behind it, it is a volume. With "the cell of ice" in front of it, it is a statement about nature. And with "measured by Goto, Hondoh and Mae, 1990" below it, you know whom to ask. A record in a database is this whole bundle and not the number in the middle.

## What belongs to a number {#sec:dbs-fields}

@fig:dbs-anatomy takes a real record apart. It is entry 1538173 of the Crystallography Open Database, a free collection of crystals. We will ask for this record by program later.

::: figure fig:dbs-anatomy {fig=f5-12-anatomy-of-a-record width=1}
One value and the seven things around it, for the cell of ordinary ice. One of them is missing in the record itself. Entry 1538173 of the Crystallography Open Database, read in December 2026, after Goto, Hondoh and Mae [@goto1990].
:::

Go through it slowly, because you will do this with every record from now on.

- *The value and its unit.* 129.171 cubic ångström. One ångström is $10^{-10}$ m.
- *What it belongs to.* The unit cell of ice, with four molecules in it.
- *The condition.* Ice shrinks in the cold, so a volume without a temperature is only half a statement. This record has no temperature. The paper has one, in its short summary: 243 K, which is −30 °C.
- *The source.* Three authors, a journal, a year, a page. This is the most important line. It says who measured.
- *The date and the version.* The record was last changed in September 2018. So it was changed at least once after somebody typed it.
- *The licence.* It says what you may do with the record. This collection gives its data into the public domain [@cod2026].
- *The number of the record.* With it, another person finds the same record and not a similar one.

A word on the third point. We did not see the gap at once. We looked for the temperature, did not find it, and opened the summary of the paper. A gap in a record is hard to see, because nothing is there. That is why a list like this one helps: you go down the list and not over the page.

::: definition def:dbs-record (Record) {lean="none: a definition, with nothing to prove"}
A *record* is one entry of a database: a value, or several, together with the unit, the thing and the condition they belong to, the source, the date, and a number or a key by which it is found again.
:::

What does a record promise? The people of the Crystallography Open Database gave a careful answer. They see a record as a statement of the person who put it in: *these authors claimed this in that paper* [@grazulis2012]. Read it twice. The database does not say that the cell of ice has this volume. It says that somebody reported it. If the authors were wrong, the record is still a good record. The first rule of the same people for their work is short: do not invent data.

## The way of a number {#sec:dbs-way}

How does a number come from a laboratory to your screen? @fig:dbs-way follows one.

::: figure fig:dbs-way {fig=f5-12-way-of-a-number width=1}
A number goes from hand to hand. At each step something can fall off or change. In our invented example two digits change places at the second step, and all later steps copy the mistake faithfully.
:::

Somebody measures and writes a paper. Somebody else, often years later and in another country, reads the paper and types the number into a form. A second database takes over the first one, thousands of records at once. Your page takes it from there. The measurement was done once. The copying was done four times.

Each step has its own way to go wrong. The author mixes two columns. The typist changes two digits. A program that converts units is used twice. The second database loses the footnote that said "at 80 °C". And from the second step on, nobody holds the paper in the hand any more.

How often does it happen? For structures of molecules some people have counted. In one database up to 8 percent of the compounds had an error, and in several others it was between 0.1 and 3.4 percent. Denis Fourches, Eugene Muratov and Alexander Tropsha put these counts together, and they add that a paper in medicinal chemistry has two such errors on average [@fourches2010]. These are counts for certain collections and certain years. Take from them only the size: not one in a million, and not every second one. In a list of a few hundred lines you should expect to meet one.

So a database is neither a book of truth nor a heap of rubbish. It is a thick notebook with many authors. You read it as you read the notebook of a good colleague: with thanks, and with a pencil in the hand.

::: figure fig:dbs-check-record {fig=f5-12-check-record width=1}
For question 1 of the check below. Four short records, all invented. In three of them something is missing that you need.
:::

## The alarm in the last digit {#sec:dbs-check-digit}

One kind of mistake is so common that people built an alarm against it. You know it from Volume F4: the last digit of a CAS number is worked out from the others (@sec:smi-cas). There you did it for one bottle. Now a program should do it for a list with a thousand lines, and first we do it by hand once more, in the way of the program.

::: example ex:dbs-check-digit (The envelope)
Is 7732-18-5 possible for water? And 7732-81-5?

*Take off the last digit.* It is 5. The others in a row are 7 7 3 2 1 8.

*Count the places from the right,* beginning with 1. The 8 stands on place 1, the 1 on place 2, the 2 on place 3, and the first 7 on place 6. @fig:dbs-sum has the whole row.

*Multiply and add.* $1 \times 8 + 2 \times 1 + 3 \times 2 + 4 \times 3 + 5 \times 7 + 6 \times 7 = 105$.

*Look at the last digit of the sum.* It is 5, and 5 stands in the number. They agree.

*Now the other one.* Here the 1 stands on place 1 and the 8 on place 2. The sum is $1 + 16 + 6 + 12 + 35 + 42 = 112$. The number needs a 2 at its end, and it has a 5. So nobody ever got this number from the register.
:::

::: figure fig:dbs-sum {fig=f5-12-check-digit-sum width=1}
The sum for the number of water. Each digit is multiplied by its place, counted from the right. Only the last digit of the sum matters.
:::

::: algorithm alg:dbs-check-digit (Test a CAS number)
1. Look at the form: two to seven digits, a hyphen, two digits, a hyphen, one digit. If it is different, stop and say so.
2. Put the digits of the first two parts in one row.
3. Multiply each digit by its place, counted from the right and beginning with 1. Add everything.
4. Compare the last digit of the sum with the last part. If they differ, say which digit stands there and which one is needed.
:::

The first listing does step 3. The digits come in as a text without hyphens.

```go file=examples/F5/ask/number.go region=digit
// LastDigit takes all digits of a CAS number but the last, and gives the last one.
func LastDigit(digits string) int {
    sum := 0
    for i, r := range digits {
        place := len(digits) - i // counted from the right: 1, 2, 3
        sum = sum + place*int(r-'0')
    }
    return sum % 10
}
```

The round goes through the digits from the left, as you read. The places count from the right. So the line with `place` turns the count around: for `"773218"` the first digit has `i` = 0 and the place $6 - 0 = 6$. The part `int(r-'0')` turns a character into its number, as in Chapter 1 (@sec:hlo-cut). And `sum % 10` is what is left when you divide by ten, which is the last digit.

The second listing puts steps 1, 2 and 4 around it.

```go file=examples/F5/ask/number.go region=number
// CheckNumber gives no error when the last digit of a CAS number agrees with the others.
func CheckNumber(number string) error {
    parts := strings.Split(number, "-")
    if !threeParts(parts) {
        return fmt.Errorf("%q: expected 2 to 7 digits, 2 digits and 1 digit, with hyphens",
            number)
    }
    need := LastDigit(parts[0] + parts[1])
    if parts[2] != strconv.Itoa(need) {
        return fmt.Errorf("%s: the last digit is %s, and the other digits need %d",
            number, parts[2], need)
    }
    return nil
}
```

`strings.Split` cuts a text at each hyphen and gives back the pieces. The helper `threeParts` looks at their lengths and is not shown. The whole program is in the folder `examples/F5/ask` of the repository of this book. We give it our two numbers and one with a hyphen too few, and it says:

```text
7732-18-5 agrees
7732-81-5: the last digit is 5, and the other digits need 2
"57-501": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens
```

Look at the second line once more. The program does not say "did you mean 7732-18-5?". It could. But the same last digit would also come out if somebody had typed one of the other digits wrong. The program knows *that* something is wrong and not *what*. If it mended the number, it would invent data.

*Break it.* Take `place*` out of the sum, so that the digits are only added. For water the sum is then 28, and for the wrong number it is 28 too. With this version you would never notice two digits that changed places. It is the multiplication that makes a place count.

In @fig:dbs-swap you can try it yourself.

::: figure fig:dbs-swap {fig=f5-12-swap-two-digits width=1 interactive=swap-two-digits}
You change one digit of the number of water, or you let two neighbours change places. The sum moves, and the last digit agrees or does not.
:::

::: misconception mis:dbs-in-the-database (It stands in a database, so it is true)
*The idea:* a database is made by experts and checked by computers, so the number in it is a fact.

*What is true:* a computer can check the form and the sum. It cannot check the world. The number 7647-14-5 has a last digit that agrees. If it stands in the line of water, it is wrong there, because it belongs to table salt, and no sum will tell you. @sec:dbs-check-digit says what the sum can hear.
:::

::: figure fig:dbs-error-knows {fig=f5-12-error-database-knows width=1}
Two alarms and what each of them can hear. The sum hears a slip of the fingers. That the number belongs to another jar is something only a second source can tell.
:::

How many slips does the sum miss? In Volume F4 you found where they hide: on the even places a difference of five, on place 5 every even difference (@der:smi-check-digit). For the number of water we let the program try all of them. There are 63 ways to type one digit wrong, and seven of them pass. Five swaps of neighbours change the number, and all five are found, also the one with the last digit. That is a good alarm for a price of one digit. But an alarm that is silent is no proof that nobody is in the house.

::: check chk:a-record-is-a-claim
1. Look at @fig:dbs-check-record. Which of the four records could you use as it is? What is missing in each of the others?
2. A record says "source: another database". Is that a source?
3. Test 58-08-2 and 58-80-2 on an envelope. Which one is possible?
4. The numbers of salt and water are in the wrong lines of a list. Which alarm rings?
:::
