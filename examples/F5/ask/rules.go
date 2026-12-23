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
	rules, known := a.rules[place]
	if !known {
		got, err := a.once(place + "/robots.txt")
		if err != nil {
			return err
		}
		switch {
		case got.status == 200:
			rules = string(got.text)
		case got.status >= 400 && got.status < 500 && got.status != 429:
			rules = "" // the place has no such page
		default:
			return fmt.Errorf("%s: %d: we cannot read the rules, so we do not ask", place+"/robots.txt", got.status)
		}
		a.rules[place] = rules
		if d := delay(rules); d > a.Pause {
			a.Pause = d
			a.tell(fmt.Sprintf("%s: the rules ask for a pause of %v", place, d))
		}
	}
	if Closed(rules, a.Name, u.EscapedPath()) {
		return fmt.Errorf("%s: the rules of the place close this address; we do not ask", address)
	}
	return nil
}

// region closed
// Closed says whether a page of rules closes a path for the program with this name.
// Of all beginnings that fit the path, the longest one counts.
func Closed(rules, name, path string) bool {
	forUs, names, closed, longest := false, false, false, 0
	for _, line := range strings.Split(rules, "\n") {
		word, rest := cutRule(line)
		switch word {
		case "user-agent":
			forUs = names && forUs // a new group begins after other lines
			forUs = forUs || rest == "*" || isName(rest, name)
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
// A closed path with a star is cut before the star, so that we close more than the place asks and never less.
func cutRule(line string) (word, rest string) {
	line, _, _ = strings.Cut(line, "#")
	word, rest, _ = strings.Cut(line, ":")
	word, rest = strings.ToLower(strings.TrimSpace(word)), strings.TrimSpace(rest)
	if word == "disallow" {
		rest, _, _ = strings.Cut(rest, "*")
		rest = strings.TrimSuffix(rest, "$")
	}
	return word, rest
}

// isName compares the name in the rules with ours, without the number of the version.
func isName(rest, name string) bool {
	ours, _, _ := strings.Cut(name, "/")
	return rest != "" && strings.EqualFold(rest, ours)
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
