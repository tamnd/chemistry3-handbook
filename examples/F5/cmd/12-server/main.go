// The practice server. It runs on your own computer, and only programs on the same computer can ask it.
//
//	go run ./F5/cmd/12-server
//
// Stop it with Ctrl and C.
package main

import (
	"fmt"
	"net/http"
	"os"
	"time"

	"github.com/tamnd/chemistry3-handbook/examples/F5/ask"
)

func main() {
	service := &ask.Practice{Log: os.Stdout, Slow: 3 * time.Second, Every: time.Second}
	fmt.Println("the practice server listens at http://127.0.0.1:8012")
	fmt.Println(http.ListenAndServe("127.0.0.1:8012", service))
}
