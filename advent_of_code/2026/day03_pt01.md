# URL
https://adventofcode.com/2026/day/3

# Description
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#


These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.


This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#


This map contains 30 squares:

#####
#####
#####
#####
#####


Analyze your map of all the trees in the area. How many squares does the map contain?

# Method of Solve
- The Part 01 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
with open("input03", "r") as f:
	grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0])
count = 0

for r in range(rows):
	for c in range(cols):
		if grid[r][c] != "#":
			continue
		max_d = min(rows - 1 - r, cols - 1 - c)
		for d in range(1, max_d + 1):
			if (grid[r][c + d] == "#" and grid[r + d][c] == "#" and grid[r + d][c + d] == "#"):
				count += 1

print(f"Total Squares: {count}")
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");
const grid = fs
	.readFileSync("input03", "utf-8")
	.trim()
	.split(/\r?\n/);

const rows = grid.length;
const cols = grid[0].length;
let count = 0

for (let r = 0; r < rows; r ++) {
	for (let c = 0; c < cols; c++) {
		if (grid[r][c] !== "#") continue;
		const maxD = Math.min(rows - 1 - r, cols - 1 - c);
		for (let d = 1; d <= maxD; d ++) {
			if (grid[r][c + d] === "#" && grid[r + d][c] === "#" && grid[r + d][c + d] == "#") {
				count++;
			}
		}
	}
}

console.log(`Total Sqaures are: ${count}`);
```
- This Solves The Part 01 of this challenge.
