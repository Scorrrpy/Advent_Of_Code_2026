package main

import (
	"fmt"
	"math/big"
	"os"
	"strings"
)

type button func(string) string

func normalize(s string) string {
	s = strings.TrimLeft(s, "0")
	if s == "" {
		return "0"
	}
	return s
}

func toBig(s string) *big.Int {
	n, ok := new(big.Int).SetString(s, 10)
	if !ok {
		panic("bad number: " + s)
	}
	return n
}

func parseButton(tok string) button {
	tok = strings.TrimSuffix(strings.TrimPrefix(tok, "["), "]")
	switch {
	case tok == "oct":
		return func(v string) string { return toBig(v).Text(8) }
	case tok == "bksp":
		return func(v string) string {
			if len(v) <= 1 {
				return "0"
			}
			return v[:len(v)-1]
		}
	case strings.HasPrefix(tok, "*"):
		a := toBig(tok[1:])
		return func(v string) string { return new(big.Int).Mul(toBig(v), a).String() }
	case strings.HasPrefix(tok, "/"):
		a := toBig(tok[1:])
		return func(v string) string { return new(big.Int).Quo(toBig(v), a).String() }
	case strings.Contains(tok, "->"):
		parts := strings.SplitN(tok, "->", 2)
		from, to := parts[0], parts[1]
		return func(v string) string { return normalize(strings.ReplaceAll(v, from, to)) }
	default:
		a := normalize(tok)
		return func(v string) string {
			if v == "0" {
				return a
			}
			return normalize(v + a)
		}
	}
}

// reachable explores values from 0. presses < 0 means unlimited presses;
// maxDigits > 0 makes any press that would exceed that many digits a no-op.
func reachable(buttons []button, presses, maxDigits int) map[string]bool {
	seen := map[string]bool{"0": true}
	frontier := []string{"0"}
	for i := 0; len(frontier) > 0 && (presses < 0 || i < presses); i++ {
		var next []string
		for _, v := range frontier {
			for _, b := range buttons {
				w := b(v)
				if maxDigits > 0 && len(w) > maxDigits {
					continue
				}
				if !seen[w] {
					seen[w] = true
					next = append(next, w)
				}
			}
		}
		frontier = next
	}
	return seen
}

func sumOf(values map[string]bool) string {
	sum := new(big.Int)
	for v := range values {
		sum.Add(sum, toBig(v))
	}
	return sum.String()
}

func main() {
	data, err := os.ReadFile("day5.txt")
	if err != nil {
		panic(err)
	}
	var buttons []button
	for _, tok := range strings.Fields(string(data)) {
		buttons = append(buttons, parseButton(tok))
	}

	fmt.Println("Part 1:", sumOf(reachable(buttons, 3, 0)))
	fmt.Println("Part 2:", sumOf(reachable(buttons, -1, 4)))
}
