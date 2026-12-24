// Package rebuild makes the plots and the table of a paper on an enzyme again, from the readings that its authors gave away.
package rebuild

import (
	"crypto/sha256"
	"fmt"
	"os"
	"strings"
)

// region sum
// Sum gives the checksum of a file as 64 signs.
func Sum(name string) (string, error) {
	body, err := os.ReadFile(name)
	if err != nil {
		return "", err
	}
	return fmt.Sprintf("%x", sha256.Sum256(body)), nil
}

// endregion

// region compare
// Compare looks whether these files of a folder have the checksums of a list.
func Compare(folder, list string, names ...string) error {
	lines, err := os.ReadFile(list)
	if err != nil {
		return err
	}
	for _, name := range names {
		sum, err := Sum(folder + "/" + name)
		if err != nil {
			return err
		}
		if !strings.Contains(string(lines), sum+"  "+name+"\n") {
			return fmt.Errorf("%s/%s: its checksum begins with %s, and this is not in %s; "+
				"is it another version?", folder, name, sum[:8], list)
		}
	}
	return nil
}

// endregion
