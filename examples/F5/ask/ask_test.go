package ask

import (
	"bytes"
	"fmt"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
	"time"
)

// practice starts the practice server for one test. It answers at once, and the log is in the buffer.
func practice(t *testing.T) (string, *bytes.Buffer) {
	t.Helper()
	log := &bytes.Buffer{}
	server := httptest.NewServer(&Practice{Log: log})
	t.Cleanup(server.Close)
	return server.URL, log
}

// asker gives an asker with an empty store. It does not wait but adds up how long it would have waited.
func asker(t *testing.T) (*Asker, *time.Duration) {
	t.Helper()
	a, err := New("ask-test/1.0", t.TempDir(), 0)
	if err != nil {
		t.Fatal(err)
	}
	waited := new(time.Duration)
	a.sleep = func(d time.Duration) { *waited += max(d, 0) }
	return a, waited
}

// region twice
func TestTheSameQuestionTwice(t *testing.T) {
	place, log := practice(t)
	a, _ := asker(t)
	one, err1 := a.Get(place + "/record/water")
	two, err2 := a.Get(place + "/record/water")
	if err1 != nil || err2 != nil || string(one) != string(two) {
		t.Errorf("the two answers are %q, %v and %q, %v", one, err1, two, err2)
	}
	if n := strings.Count(log.String(), "/record/water"); n != 1 {
		t.Errorf("the server was asked %d times, and we wanted 1", n)
	}
}

// endregion

func TestTheStoreOutlivesTheProgram(t *testing.T) {
	place, _ := practice(t)
	a, _ := asker(t)
	if _, err := a.Get(place + "/record/salt"); err != nil {
		t.Fatal(err)
	}
	b, err := New("ask-test/1.0", a.Store, 0)
	if err != nil {
		t.Fatal(err)
	}
	if _, err := b.Get(place + "/record/salt"); err != nil || b.Asked != 0 {
		t.Errorf("the next day: %d questions, %v; wanted none", b.Asked, err)
	}
}

func TestWhatThePracticeServerSays(t *testing.T) {
	cases := []struct {
		path, message string
		waited        time.Duration
	}{
		{"/record/water", "", 0},
		{"/record/salt", "", 0},
		{"/record/caffeine", "", 0},
		{"/record/sugar", "", 3 * time.Second}, // 1 + 2
		{"/record/ice", `five times "too fast"; we stop here`, 15 * time.Second}, // 1 + 2 + 4 + 8
		{"/record/table-salt", "301: the record moved to /record/salt; correct your list", 0},
		{"/record/aspirin", "200: a page came, and we wanted data", 0},
		{"/record/quartz", "500: the service has a fault of its own; try once more tomorrow", 0},
		{"/record/vinegar", "404: no such record; is the address right?", 0},
		{"/drafts/water", "the rules of the place close this address; we do not ask", 0},
	}
	for _, c := range cases {
		place, log := practice(t)
		a, waited := asker(t)
		a.rules[place] = strings.Replace(rules, "Crawl-delay: 1", "", 1) // no pause in the test
		answer, err := a.Get(place + c.path)
		want := ""
		if c.message != "" {
			want = place + c.path + ": " + c.message
		}
		if got := fmt.Sprint(err); (err == nil) != (want == "") || (err != nil && got != want) {
			t.Errorf("%s: got %q, wanted %q", c.path, got, want)
		}
		if err != nil && answer != nil {
			t.Errorf("%s: an answer came together with an error", c.path)
		}
		if *waited != c.waited {
			t.Errorf("%s: waited %v, wanted %v", c.path, *waited, c.waited)
		}
		if strings.HasPrefix(c.path, "/drafts") && log.Len() != 0 {
			t.Errorf("%s: a closed address was asked: %s", c.path, log)
		}
		kept, _ := os.ReadDir(a.Store)
		if (len(kept) == 1) != (err == nil) {
			t.Errorf("%s: %d answers in the store after the error %v", c.path, len(kept), err)
		}
	}
}

func TestTooSoonForThePracticeServer(t *testing.T) {
	log := &bytes.Buffer{}
	server := httptest.NewServer(&Practice{Log: log, Every: time.Hour})
	defer server.Close()
	for i, want := range []int{200, 429, 429} {
		back, err := http.Get(server.URL + "/record/water")
		if err != nil {
			t.Fatal(err)
		}
		back.Body.Close()
		if back.StatusCode != want {
			t.Errorf("question %d: %d, wanted %d", i+1, back.StatusCode, want)
		}
	}
}

func TestRulesOfAPlace(t *testing.T) {
	cases := []struct {
		status int
		body   string
		header string
		asked  int    // questions after two different records
		say    string // part of the error of the first
	}{
		{404, "none", "", 3, ""}, // no page of rules: all is open
		{200, "User-agent: *\nDisallow: /", "", 1, "close this address"},
		{200, "User-agent: ask-test\nDisallow: /r", "", 1, "close this address"},
		{503, "busy", "", 1, "cannot read the rules"},
		{200, "User-agent: *\nDisallow:", "", 3, ""},
		{200, "User-agent: *\nDisallow: /record/1?all=", "", 3, ""},
	}
	for _, c := range cases {
		n, name := 0, ""
		server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
			n++
			name = r.UserAgent()
			if r.URL.Path == "/robots.txt" {
				w.WriteHeader(c.status)
				fmt.Fprint(w, c.body)
				return
			}
			w.Header().Set("Content-Type", "text/plain")
			fmt.Fprint(w, "a record")
		}))
		a, _ := asker(t)
		_, err := a.Get(server.URL + "/record/1")
		_, _ = a.Get(server.URL + "/record/2")
		server.Close()
		if (err == nil) != (c.say == "") || (err != nil && !strings.Contains(err.Error(), c.say)) {
			t.Errorf("%d %q: got %v, wanted %q", c.status, c.body, err, c.say)
		}
		if n != c.asked || a.Asked != n {
			t.Errorf("%d %q: the server counted %d questions and the asker %d; wanted %d", c.status, c.body, n, a.Asked, c.asked)
		}
		if name != "ask-test/1.0" {
			t.Errorf("the server saw the name %q", name)
		}
	}
}

func TestRulesForWhatStandsBehindTheQuestionMark(t *testing.T) {
	a, _ := asker(t)
	a.rules["http://127.0.0.1:1"] = "User-agent: *\nDisallow: /search?q="
	_, err := a.Get("http://127.0.0.1:1/search?q=water")
	if err == nil || !strings.Contains(err.Error(), "close this address") || a.Asked != 0 {
		t.Errorf("%d questions, %v", a.Asked, err)
	}
}

func TestTheServiceNamesTheWait(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path == "/robots.txt" {
			fmt.Fprint(w, "User-agent: *\nCrawl-delay: 5")
			return
		}
		w.Header().Set("Retry-After", "3600")
		w.WriteHeader(429)
	}))
	defer server.Close()
	a, _ := asker(t)
	_, err := a.Get(server.URL + "/x")
	if err == nil || !strings.HasSuffix(err.Error(), "429: too fast; come back after 3600") {
		t.Errorf("got %v", err)
	}
	if a.Asked != 2 || a.Pause != 5*time.Second {
		t.Errorf("%d questions and a pause of %v; wanted 2 and 5s", a.Asked, a.Pause)
	}
}

func TestClosed(t *testing.T) {
	page := "User-agent: slow-reader\nUser-agent: picture-collector\nDisallow: /\n\n" +
		"User-agent: *   # everybody else\nDisallow: /drafts/\nAllow: /drafts/old/\nDisallow: /lists/*.csv\n"
	cases := []struct {
		name, path string
		want       bool
	}{
		{"ask-lab/1.0", "/record/water", false},
		{"ask-lab/1.0", "/drafts/water", true},
		{"ask-lab/1.0", "/drafts/old/water", false},
		{"ask-lab/1.0", "/drafts", false},     // the rule has a stroke at its end
		{"ask-lab/1.0", "/lists/a.txt", true}, // stricter than the place asks: we do not read stars
		{"picture-collector/2", "/record/water", true},
		{"Slow-Reader", "/record/water", true},
	}
	for _, c := range cases {
		if got := Closed(page, c.name, c.path); got != c.want {
			t.Errorf("%s %s: closed is %v, wanted %v", c.name, c.path, got, c.want)
		}
	}
	if Closed("", "ask-lab", "/x") {
		t.Error("a page with no line closes nothing")
	}
	ours := "User-agent: *\nAllow: /record/\n\nUser-agent: ask-lab\nDisallow: /\n"
	if !Closed(ours, "ask-lab/1.0", "/record/water") {
		t.Error("the group with our own name counts, and not the group with the star")
	}
	if !Closed("User-agent: *\nDisallow: *", "ask-lab/1.0", "/record/water") {
		t.Error("a star at the beginning closes everything")
	}
	if Closed("User-agent: *\nDisallow:", "ask-lab/1.0", "/record/water") {
		t.Error("an empty rule closes nothing")
	}
}

// The sums were worked out with a pencil: for water 1·8 + 2·1 + 3·2 + 4·3 + 5·7 + 6·7 = 105.
func TestCheckNumber(t *testing.T) {
	for _, number := range []string{"7732-18-5", "7647-14-5", "57-50-1", "58-08-2", "50-78-2", "14808-60-7"} {
		if err := CheckNumber(number); err != nil {
			t.Error(err)
		}
	}
	cases := []struct{ number, want string }{
		{"7732-81-5", "7732-81-5: the last digit is 5, and the other digits need 2"},
		{"7732-18", `"7732-18": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens`},
		{"773218-5", `"773218-5": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens`},
		{"77a2-18-5", `"77a2-18-5": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens`},
		{"", `"": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens`},
	}
	for _, c := range cases {
		if err := CheckNumber(c.number); err == nil || err.Error() != c.want {
			t.Errorf("%q: got %v, wanted %s", c.number, err, c.want)
		}
	}
}

func TestReadAndCheck(t *testing.T) {
	water, err := Read([]byte(records["/record/water"]))
	if err != nil || water.Check() != nil || water.Mass != 18.015 || water.Licence != "CC BY 4.0" {
		t.Errorf("water: %+v, %v, %v", water, err, water.Check())
	}
	sugar, err := Read([]byte(records["/record/sugar"]))
	want := "sugar: the record says 324.297 g/mol, and the formula C12H22O11 gives 342.297"
	if err != nil || fmt.Sprint(sugar.Check()) != want {
		t.Errorf("sugar: %v, %v", err, sugar.Check())
	}
	_, err = Read([]byte(apology))
	if fmt.Sprint(err) != `expected a record in JSON, and the answer begins with "<!doctype html>"` {
		t.Errorf("a page: %v", err)
	}
	empty, err := Read([]byte(`{"name": "water"}`))
	if err != nil || empty.Mass != 0 || empty.Check() == nil {
		t.Errorf("a record without a source must fail the check, not the reading: %v, %v", err, empty.Check())
	}
}

// 4 × 18.015 / (0.602214 × 129.171) = 0.92636, worked out with a calculator.
func TestCell(t *testing.T) {
	file := "data_1538173\n_cell_formula_units_Z            4\n_cell_volume                     129.171\n_cell_length_a 4.506(2)\n"
	volume, err := Field(file, "_cell_volume")
	if err != nil || volume != 129.171 {
		t.Errorf("volume %v, %v", volume, err)
	}
	if a, err := Field(file, "_cell_length_a"); err != nil || a != 4.506 {
		t.Errorf("a %v, %v", a, err)
	}
	if _, err := Field(file, "_cell_length_c"); err == nil {
		t.Error("a missing line must be an error")
	}
	if d := Density(4, 18.015, volume); d < 0.92635 || d > 0.92637 {
		t.Errorf("density %v", d)
	}
}

func TestJoin(t *testing.T) {
	a := []Row{{"W-01", "12"}, {"W-02", "15"}, {"W-7", "9"}}
	b := []Row{{"W-02", "8.1"}, {"W-01", "7.9"}, {"W-07", "8.0"}}
	pairs, onlyA, onlyB := Join(a, b)
	if fmt.Sprint(pairs, onlyA, onlyB) != "[{W-01 12 7.9} {W-02 15 8.1}] [W-7] [W-07]" {
		t.Error(pairs, onlyA, onlyB)
	}
	if len(pairs)+len(onlyA) != len(a) || len(pairs)+len(onlyB) != len(b) {
		t.Error("a row was lost without a word")
	}
	if got := Twice([]Row{{"mill", "1"}, {"pond", "2"}, {"mill", "3"}, {"mill", "4"}}); fmt.Sprint(got) != "[mill]" {
		t.Error(got)
	}
}
