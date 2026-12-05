package main

import (
	"fmt"

	"adventofcode2026/utils"
)

type point struct{ x, y int }

func trees(grid []string) ([]point, map[point]bool) {
	var list []point
	set := map[point]bool{}
	for y, row := range grid {
		for x := 0; x < len(row); x++ {
			if row[x] == '#' {
				p := point{x, y}
				list = append(list, p)
				set[p] = true
			}
		}
	}
	return list, set
}

// countSquares counts squares whose four corners are all trees.
// Every square has exactly one edge vector v = (dx, dy) with dx > 0, dy >= 0;
// its corners are p, p+v, p+w, p+v+w with w = v rotated by 90°, so each square
// is counted exactly once. With rotated == false only dy == 0 is allowed,
// which gives the grid-aligned squares.
func countSquares(grid []string, rotated bool) int {
	list, set := trees(grid)
	count := 0
	for _, p := range list {
		for _, q := range list {
			dx, dy := q.x-p.x, q.y-p.y
			if dx <= 0 || dy < 0 || (!rotated && dy != 0) {
				continue
			}
			if set[point{p.x - dy, p.y + dx}] && set[point{q.x - dy, q.y + dx}] {
				count++
			}
		}
	}
	return count
}

func main() {
	grid, err := utils.ReadLines("day3.txt")
	if err != nil {
		panic(err)
	}
	fmt.Println("Part 1:", countSquares(grid, false))
	fmt.Println("Part 2:", countSquares(grid, true))
}
