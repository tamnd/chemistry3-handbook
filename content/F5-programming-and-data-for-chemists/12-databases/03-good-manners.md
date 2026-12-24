---
title: Good manners
---

A free service is like a fruit tree at the side of a public path. Everybody may take an apple. If one person comes with a lorry and shakes the tree all night, there will be a fence in the morning. The fence then stands there for all the others too.

A program is a lorry without meaning it. It does not get tired, it does not look round, and it does not notice that somebody sighs at the other end. So manners must be written into it.

## Thirty-six thousand questions {#sec:dbs-loop}

::: example ex:dbs-loop (The lunch of the program)
A program asks for one record in a round that never ends. Each answer takes 0.1 s. How many questions go out in an hour?

*In a second* there are $1 / 0.1 = 10$ questions.

*In an hour* there are $10 \times 3600 = 36\,000$. All of them ask for the same thing, and the answer was known after the first.

*With a pause.* If the program waits one second after each answer, one question takes $0.1 + 1 = 1.1$ s. In an hour it sends $3600 / 1.1 = 3273$.

*With a store.* If the program keeps each answer in a file and looks there first, it sends one question. Tomorrow it sends none.
:::

::: figure fig:dbs-loop {fig=f5-12-ask-in-a-loop width=1}
Questions in an hour from four programs that all want the same 50 records again and again. The scale at the side goes up by a factor of ten each time. Computed with 0.1 s for each answer.
:::

What did you guess before lunch? Most of us guess too low. One person who clicks sends perhaps ten questions in a minute. One forgotten line sends six hundred.

The mistake in the program was a small one. But look at the figure once more. The pause makes the mistake ten times smaller. The store makes it vanish. That is why both belong into the program *before* you know whether it has a mistake.

Why does a pause help the others? @fig:dbs-queue has ten programs and one service that can answer two questions in a second. Each program sends its next question after a fixed time, whether an answer came or not. With a time of 5 s, ten programs send two questions in a second, and the service just keeps up. With 2 s they send five, and three of the five have to wait. After a minute there are 180 in the queue, and everybody waits a minute and a half for an apple.

::: figure fig:dbs-queue {fig=f5-12-queue-at-the-door width=1 interactive=queue-at-the-door}
You choose the time between two questions of each program, and you see the queue at the door of the service. Computed for ten programs and two answers in a second.
:::

There is a sharp edge in this picture. At 5 s there is no queue. At 4 s it grows for ever. No service falls slowly into trouble. It works well, and works well, and then it does not. The person who sends the last few questions cannot see that they were the last few. So nobody should walk close to the edge.

## Read the rules on the door {#sec:dbs-rules}

Many places have a page of rules for programs. It always has the same address: the name of the place, and then `/robots.txt`. It is a plain text, and you can read it in a browser too. The rules for this page were a custom for 28 years before they were written down as a standard in 2022 [@rfc9309].

::: figure fig:dbs-rules {fig=f5-12-page-of-rules width=1}
The page of rules of our practice server. The first group is for every program. The second group is for one program with a name, and it closes the whole place for it.
:::

The page has groups. A group begins with a name, and a star means everybody. If a page has a group with your own name, only that group counts for you, and not the star. Below the name stand the paths that are closed. `Disallow: /drafts/` closes everything that begins with `/drafts/`. If a path fits two lines, the longer one counts: `/drafts/old/` is open again. The line about the pause, `Crawl-delay`, is not in the standard. Some places write it all the same, and we obey it.

It takes a short function to read this. Two helpers are not shown. `cutRule` cuts a line at its colon, and `group` says which group is for us: our own name if the page has it, else the star.

```go file=examples/F5/ask/rules.go region=closed
// Closed says whether a page of rules closes a path for the program with this name.
// Of all beginnings that fit the path, the longest one counts.
func Closed(rules, name, path string) bool {
    whose := group(rules, name)
    forUs, names, closed, longest := false, false, false, 0
    for _, line := range strings.Split(rules, "\n") {
        word, rest := cutRule(line)
        switch word {
        case "user-agent":
            forUs = names && forUs // a new group begins after other lines
            forUs = forUs || strings.EqualFold(rest, whose)
        case "allow", "disallow":
            if forUs && strings.HasPrefix(path, rest) && len(rest) > longest {
                closed, longest = word == "disallow", len(rest)
            }
        }
        if word != "" {
            names = word == "user-agent"
        }
    }
    return closed
}
```

Follow it with the path `/drafts/water` and the name `ask-lab/1.0`. The page has no group with our name, so `whose` is the star. The first group has a star, so `forUs` becomes true. The path begins with `/drafts/`, so `closed` becomes true and `longest` 8. The path does not begin with `/drafts/old/`, so nothing changes. The second group has another name, and `forUs` is false again. The answer is: closed.

These rules are no lock. A program that does not read them gets the page. They are a request, as the sign "please do not walk on the grass" is a request. We obey it, and there is a second reason besides good manners. Whoever closes a path often knows something that you do not: behind it are drafts, or half a million pages that all look alike, or a machine that is easily overloaded.

What if there is no page of rules? Then the place asks for nothing special, and you still ask slowly. And if the page cannot be read because the service is broken? Then we do not ask at all. We cannot know what it would have said.

## First look at home {#sec:dbs-store}

Here is the function that does it all in the right order. @fig:dbs-store shows it as a way with three doors.

::: figure fig:dbs-store {fig=f5-12-store-of-answers width=1}
First look into the store. If the answer is there, no question goes out. If it is not, look at the rules, ask once, and put the answer into the store. A refusal is not put there.
:::

```go file=examples/F5/ask/ask.go region=get
// Get gives the answer for one address, from the store or from the service.
func (a *Asker) Get(address string) ([]byte, error) {
    kept := filepath.Join(a.Store, url.QueryEscape(address))
    answer, err := os.ReadFile(kept)
    if err == nil {
        return answer, nil // we asked this before
    }
    err = a.mayAsk(address)
    if err != nil {
        return nil, err
    }
    answer, err = a.patient(address)
    if err != nil {
        return nil, err // a refusal is never kept
    }
    return answer, os.WriteFile(kept, answer, 0o644)
}
```

The store is a folder. Each answer is one file, and the name of the file is made from the address. `os.ReadFile` tries to read it. If that works, we are finished, and this is the one place in the book where *no* error means "go home". Else we look at the rules, ask, and write the answer down.

Look at the line with the comment *a refusal is never kept*. Forget it, and your store fills with apologies. Tomorrow your program finds an apology at home, believes that it is the record, and never asks again.

The question itself is this one.

```go file=examples/F5/ask/ask.go region=once
// once waits for the pause to be over, sends one question and reads the answer.
func (a *Asker) once(address string) (reply, error) {
    question, err := http.NewRequest("GET", address, nil)
    if err != nil {
        return reply{}, err
    }
    question.Header.Set("User-Agent", a.Name)
    a.sleep(a.Pause - time.Since(a.last))
    a.Asked++
    back, err := a.client.Do(question)
    a.last = time.Now()
    if err != nil {
        return reply{}, fmt.Errorf("%s: no answer: %w", address, err)
    }
    text, err := io.ReadAll(back.Body)
    back.Body.Close()
    return reply{back.StatusCode, back.Header.Get("Content-Type"), text,
        back.Header.Get("Location"), back.Header.Get("Retry-After")}, err
}
```

`a.sleep` waits. In a real run it is `time.Sleep`. In a test it is a function that waits for nothing and only writes down how long it should have waited, so that the test takes no time. If the last answer came a second ago or more, the time to wait is zero or less, and Go does not wait at all.

And there is the line with `User-Agent`. That is the name with which the program says hello.

## Say who you are, and no more {#sec:dbs-name}

A service writes a log. If a program does harm by mistake, the people there would like to know which program it was. So give yours an honest name with a version, such as `ask-lab/1.0`. Do not let it say that it is a browser.

::: figure fig:dbs-tell {fig=f5-12-what-you-tell-them width=1}
Two questions for the same record. The upper one says which program asks. The lower one tells a stranger who you are, where you live and why you want to know. The person and the place are invented.
:::

But do not say more than that. Everything in an address stands in the log of the other side, and often in the logs of several computers on the way. So no name of a person goes into it, no street, no school, and no reason why you ask. Some places ask for an address of electronic mail. Then a grown-up decides whether a common one may be given, one that belongs to no single person.

A password or a key never stands in a program. Programs are copied, shown to friends and put on the net, and the key goes along with them. The programs of this book ask only places that want no key.

## Too fast {#sec:dbs-too-fast}

What if a 429 comes all the same? You were too fast, or a thousand others were. Then you wait. How long? If you knock again at once, you make the queue longer. If you wait an hour, you lose an hour. A good habit lies between them: wait a second, then two, then four, then eight. If the trouble was short, you lose little. If it is a long one, you ask less and less often.

::: figure fig:dbs-wait {fig=f5-12-wait-twice-as-long width=1}
Five questions, and four pauses that get longer. After the fifth "too fast" the program stops and says so.
:::

```go file=examples/F5/ask/ask.go region=patient
// patient asks, and after "too fast" it waits 1, 2, 4 and 8 seconds. Then it stops.
func (a *Asker) patient(address string) ([]byte, error) {
    wait := time.Second
    for {
        got, err := a.once(address)
        if err != nil {
            return nil, err
        }
        err = meaning(address, got)
        if err != tooFast {
            return got.text, err
        }
        if wait > 8*time.Second {
            return nil, fmt.Errorf("%s: five times \"too fast\"; we stop here", address)
        }
        a.tell(fmt.Sprintf("%s: too fast, we wait %v", address, wait))
        a.sleep(wait)
        wait = 2 * wait
    }
}
```

::: example ex:dbs-too-fast (Five times no)
The practice server says "too fast" to every question for ice. How many questions does our program send, and how long does it wait?

It asks once and gets 429. It waits 1 s and asks, 2 s and asks, 4 s and asks, 8 s and asks. These are 5 questions. The pauses add up to $1 + 2 + 4 + 8 = 15$ s. Then `wait` is 16 s, which is more than 8, and it stops:

```text
... http://127.0.0.1:8012/record/ice: too fast, we wait 1s
... http://127.0.0.1:8012/record/ice: too fast, we wait 2s
... http://127.0.0.1:8012/record/ice: too fast, we wait 4s
... http://127.0.0.1:8012/record/ice: too fast, we wait 8s
http://127.0.0.1:8012/record/ice: five times "too fast"; we stop here
```

It does not go on with another address or under another name. "Too fast" five times in a row is a no.
:::

Some services say how long you should wait, in a line with the name `Retry-After`. Our program then stops at once and tells you the time, because a person should decide what to do in an hour or tomorrow.

::: algorithm alg:dbs-ask (Ask a stranger)
1. Look into the store. If the answer is there, stop: you have it.
2. Read the page of rules of the place, once. If it closes the address, or cannot be read, stop.
3. Say the name of the program. Ask for one thing. Wait for the answer.
4. Wait for the pause before the next question.
5. If the answer is "too fast", wait 1, 2, 4 and 8 seconds. Then stop.
6. If the answer is any other refusal, stop and say so. Never look for a way around.
7. Check what came. Only a good answer goes into the store.
:::

::: figure fig:dbs-check-manners {fig=f5-12-check-manners width=1}
For question 1 of the check below. Four programs stand at your door. Each has a card that says how it works.
:::

::: check chk:good-manners
1. You run a small free service. Look at the four cards in @fig:dbs-check-manners. Which program do you let in, and what do you say to the others?
2. A list has 200 records. Each answer takes 0.2 s, and you wait 2 s between two questions. How long does the program run on the first day, and how long on the second, when it has a store?
3. The page of rules says `Disallow: /` under a star. May your program ask for one single record?
4. Why must the program not put a 404 into the store as if it were a record?
:::
