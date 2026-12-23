package table

import (
	"fmt"
	"strings"
)

// Piece is one piece of a packed line: its text, its kind and its number.
type Piece struct {
	Text   string
	Kind   string // "value", "step" or "count"
	Number int
}

// longest is how many signs a piece of a packed line may have.
const longest = 9

// region first
// first says what the first sign of a piece means: its kind, its sign, and its first digit.
func first(r byte) (string, int, int) {
	switch {
	case r == '@':
		return "value", 1, 0
	case r >= 'A' && r <= 'I':
		return "value", 1, int(r-'A') + 1
	case r >= 'a' && r <= 'i':
		return "value", -1, int(r-'a') + 1
	case r == '%':
		return "step", 1, 0
	case r >= 'J' && r <= 'R':
		return "step", 1, int(r-'J') + 1
	case r >= 'j' && r <= 'r':
		return "step", -1, int(r-'j') + 1
	case r >= 'S' && r <= 'Z':
		return "count", 1, int(r-'S') + 1
	case r == 's':
		return "count", 1, 9
	}
	return plain(r)
}

// endregion

// plain is for numbers that are not packed. A blank or a sign stands before each of them.
func plain(r byte) (string, int, int) {
	switch r {
	case ' ', '+':
		return "value", 1, 0
	case '-':
		return "value", -1, 0
	}
	return "", 0, 0
}

// Pieces cuts a packed line into its pieces. The line begins behind the place x.
func Pieces(line string) ([]Piece, error) {
	line = strings.ReplaceAll(strings.ReplaceAll(line, " +", "+"), " -", "-")
	pieces := []Piece{}
	i := 0
	for i < len(line) {
		kind, sign, n := first(line[i])
		if kind == "" {
			return nil, fmt.Errorf("position %d: found %q, which begins no value, no step and no count", i+1, line[i:i+1])
		}
		next := i + 1
		for next < len(line) && line[next] >= '0' && line[next] <= '9' {
			n = 10*n + int(line[next]-'0')
			next++
		}
		text := line[i:next]
		switch {
		case len(text) > longest:
			return nil, fmt.Errorf("position %d: found a piece with %d signs; at most %d are read", i+1, len(text), longest)
		case strings.Contains(" +-", text):
			return nil, fmt.Errorf("position %d: found %q, and no number behind it", i+1, text)
		case kind != "value" && len(pieces) == 0:
			return nil, fmt.Errorf("position %d: found the %s %q, but a line begins with a value", i+1, kind, text)
		case kind == "count" && (n < 1 || n > 1_000_000):
			return nil, fmt.Errorf("position %d: found the count %d; a count is from 1 to 1000000", i+1, n)
		}
		pieces = append(pieces, Piece{Text: text, Kind: kind, Number: sign * n})
		i = next
	}
	return pieces, nil
}

// region unpack
// Unpack gives the values of one packed line. The line begins behind the place x.
func Unpack(line string) ([]int, error) {
	pieces, err := Pieces(line)
	if err != nil {
		return nil, err
	}
	values := []int{}
	y, step := 0, 0
	for _, p := range pieces {
		times := 1
		switch p.Kind {
		case "value":
			y, step = p.Number, 0
		case "step":
			step = p.Number
		case "count": // it counts the piece before it, which was made once already
			times = p.Number - 1
		}
		for range times {
			y = y + step
			values = append(values, y)
		}
	}
	return values, nil
}

// endregion
