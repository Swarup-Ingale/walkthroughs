# URL
https://adventofcode.com/2026/day/6#part2

# Description
--- Part Two ---

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs 1, 2, and 3 at specific coordinates:

The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.

After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID 1 at 11,20, place the light with ID 2 at 10,22, and place the light with ID 3 at 12,20, then the light with ID 7 would end up at coordinates 12,22. (This example uses much smaller coordinates for light IDs 1, 2, and 3 because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
from collections import defaultdict

adj = defaultdict(set)

with open("input06", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-")
        a = left.strip()
        for b in right.split(","):
            b = b.strip()
            if b:
                adj[a].add(b)
                adj[b].add(a)

# 1. Reconstruct the 2D grid starting from any corner (degree 2)
corner = next(node for node, nbrs in adj.items() if len(nbrs) == 2)
visited = {corner}

curr = next(iter(adj[corner]))
row0 = [corner, curr]
visited.add(curr)

while len(adj[curr]) > 2:
    curr = next(n for n in adj[curr] if n not in visited and len(adj[n]) <= 3)
    row0.append(curr)
    visited.add(curr)

size = len(row0)
grid = [row0]

for r in range(1, size):
    first = next(n for n in adj[grid[r - 1][0]] if n not in visited)
    row = [first]
    visited.add(first)

    for c in range(1, size):
        up = grid[r - 1][c]
        left = row[c - 1]
        nxt = next(n for n in adj[up] if n not in visited and n in adj[left])
        row.append(nxt)
        visited.add(nxt)
    grid.append(row)

pos = {grid[r][c]: (r, c) for r in range(size) for c in range(size)}

# 2. Match the 8 possible orientations + translation against lights 1, 2, and 3
anchors = [
    ("1", 47, 30),
    ("2", 29, 59),
    ("3", 56, 35),
]

transforms = [
    lambda r, c: (r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, r),
    lambda r, c: (-c, -r),
]

target_id = "2026"

for transform in transforms:
    id0, x0, y0 = anchors[0]
    u0, v0 = transform(*pos[id0])
    tx, ty = x0 - u0, y0 - v0

    if all(
        transform(*pos[node_id]) == (x - tx, y - ty)
        for node_id, x, y in anchors
    ):
        u, v = transform(*pos[target_id])
        print(f"Light {target_id} coordinates: {u + tx},{v + ty}")
        break
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");

const lines = fs
  .readFileSync("input06", "utf8")
  .trim()
  .split(/\r?\n/)
  .map((line) => line.trim())
  .filter(Boolean);

const adj = new Map();
const addEdge = (a, b) => {
  if (!adj.has(a)) adj.set(a, new Set());
  if (!adj.has(b)) adj.set(b, new Set());
  adj.get(a).add(b);
  adj.get(b).add(a);
};

for (const line of lines) {
  const [left, right] = line.split("-");
  const a = left.trim();
  for (const b of right.split(",")) {
    if (b.trim()) addEdge(a, b.trim());
  }
}

// 1. Reconstruct the 2D grid starting from any corner (degree 2)
const corner = [...adj.entries()].find(([, nbrs]) => nbrs.size === 2)[0];
const visited = new Set([corner]);

// Walk along one outer edge to build row 0
let curr = [...adj.get(corner)][0];
const row0 = [corner, curr];
visited.add(curr);

while (adj.get(curr).size > 2) {
  curr = [...adj.get(curr)].find((n) => !visited.has(n) && adj.get(n).size <= 3);
  row0.push(curr);
  visited.add(curr);
}

const size = row0.length;
const grid = [row0];

// Fill each remaining row using common unvisited neighbors
for (let r = 1; r < size; r++) {
  const first = [...adj.get(grid[r - 1][0])].find((n) => !visited.has(n));
  const row = [first];
  visited.add(first);

  for (let c = 1; c < size; c++) {
    const up = grid[r - 1][c];
    const left = row[c - 1];
    const next = [...adj.get(up)].find(
      (n) => !visited.has(n) && adj.get(left).has(n)
    );
    row.push(next);
    visited.add(next);
  }
  grid.push(row);
}

const pos = new Map();
for (let r = 0; r < size; r++) {
  for (let c = 0; c < size; c++) {
    pos.set(grid[r][c], [r, c]);
  }
}

// 2. Match the 8 possible orientations + translation against lights 1, 2, and 3
const anchors = [
  ["1", 47, 30],
  ["2", 29, 59],
  ["3", 56, 35],
];

const transforms = [
  (r, c) => [r, c],
  (r, c) => [r, -c],
  (r, c) => [-r, c],
  (r, c) => [-r, -c],
  (r, c) => [c, r],
  (r, c) => [c, -r],
  (r, c) => [-c, r],
  (r, c) => [-c, -r],
];

const targetId = "2026";

for (const transform of transforms) {
  const [id0, x0, y0] = anchors[0];
  const [u0, v0] = transform(...pos.get(id0));
  const tx = x0 - u0;
  const ty = y0 - v0;

  const matchesAll = anchors.every(([id, x, y]) => {
    const [u, v] = transform(...pos.get(id));
    return u + tx === x && v + ty === y;
  });

  if (matchesAll) {
    const [u, v] = transform(...pos.get(targetId));
    console.log(`Light ${targetId} coordinates: ${u + tx},${v + ty}`);
    break;
  }
}
```
- This Concludes Day 06 of The Advent of Code.
