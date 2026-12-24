package ask

import (
	"fmt"
	"net/url"
	"strconv"
	"strings"
	"time"
)

// mayAsk reads the rules of the place once, and gives an error when they close the address.
func (a *Asker) mayAsk(address string) error {
	u, err := url.Parse(address)
	if err != nil {
		return err
	}
	place := u.Scheme + "://" + u.Host
	if err := a.readRules(place); err != nil {
		return err
	}
	if Closed(a.rules[place], a.Name, u.RequestURI()) { // the path, and what stands behind a question mark
		return fmt.Errorf("%s: the rules of the place close this address; we do not ask", address)
	}
	return nil
}

// readRules asks for the page of rules, one time for each place. A try that failed is remembered too.
func (a *Asker) readRules(place string) error {
	if _, known := a.rules[place]; known {
		return nil
	}
	if err, known := a.unread[place]; known {
		return err
	}
	got, err := a.once(place + "/robots.txt")
	switch {
	case err != nil:
	case got.status == 200:
		a.rules[place] = string(got.text)
	case got.status >= 400 && got.status < 500 && got.status != 429:
		a.rules[place] = "" // the place has no such page
	default:
		err = fmt.Errorf("%s: %d: we cannot read the rules, so we do not ask", place+"/robots.txt", got.status)
	}
	if err != nil {
		a.unread[place] = err
		return err
	}
	if d := delay(a.rules[place]); d > a.Pause {
		a.Pause = d
		a.tell(fmt.Sprintf("%s: the rules ask for a pause of %v", place, d))
	}
	return nil
}

// region closed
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

// endregion

// cutRule cuts a line into its word, in small letters, and what stands behind the colon.
// A closed path with a star is cut before the star, so this line closes more than the place asks.
// One thing can still go wrong: a longer Allow can open a path again that the whole line, with its star, keeps closed.
// So read a page with stars yourself.
func cutRule(line string) (word, rest string) {
	line, _, _ = strings.Cut(line, "#")
	word, rest, _ = strings.Cut(line, ":")
	word, rest = strings.ToLower(strings.TrimSpace(word)), strings.TrimSpace(rest)
	if word == "disallow" {
		before, _, star := strings.Cut(rest, "*")
		rest = strings.TrimSuffix(before, "$")
		if star && rest == "" {
			rest = "/" // a star at the beginning: we close everything
		}
	}
	return word, rest
}

// group says which group of the page is for us: our own name, without the number of the version, or the star for everybody.
func group(rules, name string) string {
	ours, _, _ := strings.Cut(name, "/")
	for _, line := range strings.Split(rules, "\n") {
		word, rest := cutRule(line)
		if word == "user-agent" && rest != "" && strings.EqualFold(rest, ours) {
			return ours
		}
	}
	return "*"
}

// delay gives the longest pause that the rules ask for, or 0.
func delay(rules string) time.Duration {
	longest := 0.0
	for _, line := range strings.Split(rules, "\n") {
		word, rest := cutRule(line)
		seconds, err := strconv.ParseFloat(rest, 64)
		if word == "crawl-delay" && err == nil && seconds > longest {
			longest = seconds
		}
	}
	return time.Duration(longest * float64(time.Second))
}
