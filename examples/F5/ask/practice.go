package ask

import (
	"fmt"
	"io"
	"net/http"
	"sync"
	"time"
)

// Practice is a small service for your own computer. It has a few records and some bad habits, and they are there on purpose.
type Practice struct {
	Log   io.Writer     // gets one line for each question
	Slow  time.Duration // how long the slow answer takes
	Every time.Duration // a question that comes sooner after the last one is too fast

	lock  sync.Mutex // one question after the other
	asked map[string]int
	start time.Time
	last  time.Time
}

// region practice
// answer gives the three digits and the text for one path.
func (p *Practice) answer(path string) (int, string) {
	p.asked[path]++
	switch path {
	case "/robots.txt":
		return 200, rules
	case "/record/water", "/record/salt":
		return 200, records[path]
	case "/record/table-salt": // the address of last year
		return 301, "/record/salt"
	case "/record/caffeine": // an answer that takes its time
		time.Sleep(p.Slow)
		return 200, records[path]
	case "/record/sugar": // the first two questions come at a bad moment
		if p.asked[path] < 3 {
			return 429, "too fast"
		}
		return 200, records[path]
	case "/record/ice": // too fast, whatever you do
		return 429, "too fast"
	case "/record/aspirin": // a page, and no record
		return 200, apology
	case "/record/quartz":
		return 500, "something broke in here"
	}
	return 404, "no such record"
}

// endregion

// ServeHTTP takes a question, looks at the clock, sends the answer and writes one line into the log.
func (p *Practice) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	p.lock.Lock()
	defer p.lock.Unlock()
	now := time.Now()
	if p.asked == nil {
		p.asked, p.start, p.last = map[string]int{}, now, now.Add(-p.Every)
	}
	status, text := 429, "too fast"
	if now.Sub(p.last) >= p.Every {
		status, text = p.answer(r.URL.Path)
	}
	p.last = now
	kind := "application/json"
	switch {
	case status == 301:
		w.Header().Set("Location", text)
	case text == apology:
		kind = "text/html; charset=utf-8"
	case text == rules || status != 200:
		kind = "text/plain; charset=utf-8"
	}
	w.Header().Set("Content-Type", kind)
	w.WriteHeader(status)
	fmt.Fprintln(w, text)
	fmt.Fprintf(p.Log, "%5.1f s  %d  %-18s  %s\n", now.Sub(p.start).Seconds(), status, r.URL.Path, r.UserAgent())
}

// rules is the page of rules of the practice server.
const rules = `User-agent: *
Crawl-delay: 1
Disallow: /drafts/
Allow: /drafts/old/

User-agent: picture-collector
Disallow: /`

const apology = `<!doctype html>
<title>Sorry</title>
<p>Our records are asleep. Please come back on Monday.`

// The mass of sugar is wrong on purpose: two digits changed places.
var records = map[string]string{
	"/record/water": `{"number": "7732-18-5", "name": "water",
 "formula": "H2O", "mass": 18.015, "unit": "g/mol",
 "source": "computed in Chapter 1",
 "date": "2026-12-24", "licence": "CC BY 4.0"}`,
	"/record/salt": `{"number": "7647-14-5", "name": "salt",
 "formula": "NaCl", "mass": 58.44, "unit": "g/mol",
 "source": "computed in Chapter 1",
 "date": "2026-12-24", "licence": "CC BY 4.0"}`,
	"/record/caffeine": `{"number": "58-08-2", "name": "caffeine",
 "formula": "C8H10N4O2", "mass": 194.194, "unit": "g/mol",
 "source": "computed in Chapter 1",
 "date": "2026-12-24", "licence": "CC BY 4.0"}`,
	"/record/sugar": `{"number": "57-50-1", "name": "sugar",
 "formula": "C12H22O11", "mass": 324.297, "unit": "g/mol",
 "source": "typed by hand",
 "date": "2026-12-24", "licence": "CC BY 4.0"}`,
}
