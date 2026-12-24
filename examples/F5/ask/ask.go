package ask

import (
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"path/filepath"
	"strings"
	"time"
)

// Asker asks slowly, says who it is, and keeps each answer in a folder.
type Asker struct {
	Name  string        // the name of the program, never the name of a person
	Pause time.Duration // at least this long between two questions
	Store string        // the folder of the answers
	Asked int           // how many questions went out
	Tell  func(string)  // is told when the program waits; may be nil

	rules  map[string]string   // the page of rules of each place
	unread map[string]error    // the places with a page of rules that we could not read
	last   time.Time           // when the last answer came
	sleep  func(time.Duration) // a test puts another one here
	client http.Client
}

// New gives an asker with an empty store, or with the store of the last time.
func New(name, store string, pause time.Duration) (*Asker, error) {
	a := Asker{Name: name, Pause: pause, Store: store, rules: map[string]string{}, unread: map[string]error{}, sleep: time.Sleep}
	a.client.Timeout = 10 * time.Second
	a.client.CheckRedirect = func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }
	return &a, os.MkdirAll(store, 0o755)
}

// region get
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

// endregion

// region patient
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

// endregion

// reply is what comes back: three digits, the kind of the text, the text, and a new address or a wait if there is one.
type reply struct {
	status int
	kind   string
	text   []byte
	moved  string
	wait   string
}

// region once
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

// endregion

var tooFast = errors.New("too fast")

// region meaning
// meaning turns the three digits into a sentence, or into nil when all is well.
func meaning(address string, got reply) error {
	say := ""
	switch {
	case got.status == 200 && strings.HasPrefix(got.kind, "text/html"):
		say = "a page came, and we wanted data"
	case got.status == 200:
		return nil
	case got.status >= 300 && got.status < 400:
		say = "the record moved to " + got.moved + "; correct your list"
	case got.status == 404:
		say = "no such record; is the address right?"
	case got.status == 429 && got.wait == "":
		return tooFast
	case got.status == 429:
		say = "too fast; come back after " + got.wait
	case got.status >= 500:
		say = "the service has a fault of its own; try once more tomorrow"
	default:
		say = "the service says no; we do not ask again"
	}
	return fmt.Errorf("%s: %d: %s", address, got.status, say)
}

// endregion

func (a *Asker) tell(text string) {
	if a.Tell != nil {
		a.Tell(text)
	}
}
