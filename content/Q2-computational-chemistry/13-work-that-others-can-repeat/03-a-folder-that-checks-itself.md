---
title: A folder that checks itself
---

In this section you make a folder for one small result, and a program looks for the holes. Then you break the folder on purpose and see what the program does not find.

## A small study {#sec:aga-small-study}

We take a result that costs only seconds, so that you can repeat all of it. In Chapter 9 a crystal of 108 argon atoms got a push and fell apart (@sec:spr-first-run). How warm is the box afterwards? The answer is 207 K, the mean of three runs with three seeds.

What must lie beside this number? @fig:aga-tree has the folder. Every file in it is a text that you can open with any editor, today and in twenty years.

::: figure fig:aga-tree {fig=q2-13-folder-as-a-tree width=1}
The folder of the small study. A person wrote the files on white. A program wrote the grey ones.
:::

- `first-page.txt` has the question, the answer in one line and the command. A stranger opens it first (@sec:onc-first-page).
- `input.txt` has all that the program was told: the model, the push of 400 K, the step of 10 fs, the length, and the seeds 1, 2 and 3.
- `versions.txt` has the version of the program and of the language.
- `raw` is a folder with the three outputs, as the program printed them.
- `table.txt` was made from `raw` by a program.
- `sums.txt` is the list of all files with their checksums.

The file of versions is the short one, and it is the one that people leave out. You can only write it on the day of the run. A year later nobody can tell you which version stood on your computer in December.

## Four words for each file {#sec:aga-four-words}

F5 had a list of checksums beside the data and a program that compared it (@sec:onc-list). There the program stopped at the first file that did not fit. For a folder that you get from somebody else we want more. We want to know about *every* file, and also about files that nobody told us about.

```go file=examples/Q2/folder/folder.go region=look
// Look compares the files of a folder with its list and gives one word for each name.
func Look(dir fs.FS) (map[string]string, error) {
    now, err := Sums(dir)
    if err != nil {
        return nil, err
    }
    list, err := fs.ReadFile(dir, List)
    if err != nil {
        return nil, err
    }
    word := map[string]string{}
    for name := range now {
        word[name] = "not in the list"
    }
    for line := range strings.Lines(string(list)) {
        sum, name, _ := strings.Cut(strings.TrimSpace(line), "  ")
        switch now[name] {
        case sum:
            word[name] = "ok"
        case "":
            word[name] = "missing"
        default:
            word[name] = "changed"
        }
    }
    return word, nil
}
```

The function reads all files of the folder and makes their sums. Then it goes through the list. For each name there are four possible words: `ok`, `changed`, `missing`, and `not in the list`. The first three compare a line of the list with a file. The fourth is for a file without a line. Perhaps it is a run that somebody added later. Perhaps it is the only right one. The program cannot know, and so it only points at it.

A second function looks for a line that begins with a word, such as `seed` or `version`.

```go file=examples/Q2/folder/folder.go region=says
// Says gives the first line of the folder that begins with this word, and the name of its file.
func Says(dir fs.FS, word string) (line, name string) {
    sums, _ := Sums(dir)
    for _, name := range slices.Sorted(maps.Keys(sums)) {
        body, _ := fs.ReadFile(dir, name)
        for line := range strings.Lines(string(body)) {
            if strings.HasPrefix(line, word) {
                return strings.TrimSpace(line), name
            }
        }
    }
    return "", ""
}
```

Together they look like this for the good folder:

```text
$ go run ./Q2/cmd/13-check-my-study Q2/folder/testdata/good
first-page.txt   ok
input.txt        ok
raw/seed-1.txt   ok
raw/seed-2.txt   ok
raw/seed-3.txt   ok
table.txt        ok
versions.txt     ok
seed?            seed      1 2 3 (input.txt)
version?         version   go1.27.5 linux/amd64 (versions.txt)
table again?     the same
0 holes
```

::: figure fig:aga-reads-folder {fig=q2-13-program-reads-the-folder width=1}
The same program on two folders. On the right somebody has worked in the folder since it was closed.
:::

::: example ex:aga-one-byte (Two digits have changed places)
*In the second folder of @fig:aga-reads-folder one raw output is called `changed`. What happened?*

*Look at the sums.* The list says that the sum of `raw/seed-1.txt` begins with 31f361e5. The file that lies there has 806187c9. So it is not the file of the list. The sum does not say where the change is.

*Look for the line.* If you still have the good file, a command such as `diff` shows it. In the line for 7.0 ps the temperature was 213 K, and now it is 231 K.

*Does it matter?* The table is made again from the raw output. The mean of the first run goes from 208.2 to 211.2 K. A mean over six lines has moved by 3 K because of two digits.

*Look at it as a chemist.* In the same line the energy of motion is 284.8, as for 213 K. For 231 K it would have to be about 309. So the line does not agree with itself, and now you know which number is the old one.
:::

::: figure fig:aga-sum {fig=q2-13-sum-of-a-file width=1}
Two digits of a raw output change places. In a file of 564 characters nobody sees it. The sum is another one. Four of its 64 signs, in blue, stand at their old place by chance.
:::

## One command {#sec:aga-one-command}

The last line of the output is the most useful one. `table again? the same` means that the program has read the raw outputs, made the table a second time and compared it with the one in the folder. No hand was needed on the way.

::: law law:aga-one-command (One command) {lean="none: a rule for work and not a statement of mathematics"}
One command, written on the first page, makes every table and every figure of the study again from the raw output. If a step needs a hand, it is not yet part of the study.
:::

The rule is the one of F5 (@alg:onc-rebuild), with a border in it. The command begins at the *raw output* and not at the input. In a study with molecules that is the place where days turn into seconds. A stranger can check your tables this evening. If she has the time and the program, she can also begin at the input, but nobody has to do that only to find a wrong sum.

::: figure fig:aga-one-command {fig=q2-13-one-command width=1}
The border of the command. To the right of it all is made again in a second. To the left it takes as long as it took you.
:::

In the small study the border does not matter, because the whole thing takes a few seconds. In your study of alanine it does.

## Break it on purpose {#sec:aga-break}

A test that has never failed has not told you anything. So we break the folder in five ways and look what the program says. On the screen you go through them one by one. Guess each time before you look.

::: figure fig:aga-break {fig=q2-13-break-it-on-purpose width=1 interactive=break-it-on-purpose}
Five ways to break a folder. The program finds the first three. The last two pass.
:::

1. *Two digits in a raw output change places.* The sum does not fit, and the table comes out different. Found twice.
2. *The file of versions gets lost.* The list has a line without a file. Found.
3. *Somebody takes the line with the seeds out of the input and makes a new list.* All sums fit now, because the list was made after the change. But the word `seed` is nowhere. Found, by the second function.
4. *Somebody changes the raw output, makes the table again, and then makes a new list.* All sums fit, the words are there, and the table comes out the same. Not found.
5. *The box was too warm from the start, because the input said 400 K and the question was about 300 K.* Not found. All files are as they were on the first day, and they answer another question.

Number four is worth a minute. A list of sums inside the folder guards against accidents. It does not guard against a person who can also change the list. For that the list must have a second home that he cannot reach: a history on another computer, or an archive that gives each version a number and a date (@sec:onc-number).

And number five is the old story of the silver. No program finds a wrong question. That is work for a person who thinks about argon.

::: check chk:aga-folder
1. One file of the folder in @fig:aga-which-missing is missing. Which one, and what can the stranger not do without it?
2. The program prints `not in the list` for `raw/seed-4.txt`. Give two harmless stories and one that is not harmless.
3. You correct a typing mistake in the first page. What does the program say now, and what do you do?
4. Why is `table.txt` in the list at all, when the command can make it again?
:::

::: figure fig:aga-which-missing {fig=q2-13-check-which-file-is-missing width=1}
For the check: the folder of another study, with the output of two programs. It is invented.
:::
