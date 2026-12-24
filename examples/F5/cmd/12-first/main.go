// The first question to another program. Start the practice server first, in a second window.
//
//	go run ./F5/cmd/12-first
package main

import (
	"fmt"
	"io"
	"net/http"
)

// region first
func main() {
	reply, err := http.Get("http://127.0.0.1:8012/record/water")
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	answer, err := io.ReadAll(reply.Body)
	reply.Body.Close()
	fmt.Println(reply.Status, err)
	fmt.Println(string(answer))
}

// endregion
