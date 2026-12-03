# URL
https://adventofcode.com/2026/day/3#part2

# Description
--- Part Two ---

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....


These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..


This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#


This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######


Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
with open("input03", "r") as f:
    grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0])
trees = [
    (r, c)
    for r in range(rows)
    for c in range(cols)
    if grid[r][c] == "#"
]

count = 0
n = len(trees)

for i in range(n):
    r1, c1 = trees[i]
    for j in range(i + 1, n):
        r2, c2 = trees[j]
        dr = r2 - r1
        dc = c2 - c1

        if dc <= 0:
            continue

        r3, c3 = r2 + dc, c2 - dr
        r4, c4 = r1 + dc, c1 - dr

        if (
            r3 < rows
            and c4 >= 0
            and grid[r3][c3] == "#"
            and grid[r4][c4] == "#"
        ):
            count += 1

print("Total squares:", count)
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");

const grid = fs
  .readFileSync("input03", "utf8")
  .trim()
  .split(/\r?\n/);

const rows = grid.length;
const cols = grid[0].length;
const trees = [];

for (let r = 0; r < rows; r++) {
  for (let c = 0; c < cols; c++) {
    if (grid[r][c] === "#") trees.push([r, c]);
  }
}

let count = 0;

for (let i = 0; i < trees.length; i++) {
  const [r1, c1] = trees[i];
  for (let j = i + 1; j < trees.length; j++) {
    const [r2, c2] = trees[j];
    const dr = r2 - r1;
    const dc = c2 - c1;

    if (dc <= 0) continue;

    const r3 = r2 + dc;
    const c3 = c2 - dr;
    const r4 = r1 + dc;
    const c4 = c1 - dr;

    if (
      r3 < rows &&
      c4 >= 0 &&
      grid[r3][c3] === "#" &&
      grid[r4][c4] === "#"
    ) {
      count++;
    }
  }
}

console.log("Total squares:", count);
```
- This Concludes Day 03 of The Advent of Code.
