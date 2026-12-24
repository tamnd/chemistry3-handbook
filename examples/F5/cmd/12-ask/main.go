// Ten questions to the practice server, asked slowly. Start the server first, in a second window.
//
//	go run ./F5/cmd/12-ask
package main

import (
	"fmt"
	"os"
	"path/filepath"
	"time"

	"github.com/tamnd/chemistry3-handbook/examples/F5/ask"
)

func main() {
	store := filepath.Join(os.TempDir(), "f5-ask-lab")
	a, err := ask.New("ask-lab/1.0", store, time.Second)
	if err != nil {
		fmt.Println(err)
		return
	}
	a.Tell = func(text string) { fmt.Println("...", text) }
	// region ask
	names := []string{"water", "salt", "table-salt", "caffeine", "sugar",
		"ice", "aspirin", "quartz", "vinegar"}
	for _, name := range names {
		answer, err := a.Get("http://127.0.0.1:8012/record/" + name)
		if err != nil {
			fmt.Println(err)
			continue
		}
		record, err := ask.Read(answer)
		if err == nil {
			err = record.Check()
		}
		fmt.Println(record.Name, record.Formula, record.Mass, record.Unit, err)
	}
	// endregion
	_, err = a.Get("http://127.0.0.1:8012/drafts/water")
	fmt.Println(err)
	fmt.Println(a.Asked, "questions went out; the answers are in", store)
}
