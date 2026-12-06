# URL
https://adventofcode.com/2026/day/6

# Description
--- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

For example, suppose you had the following instruction manual:

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3


Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.

Visually, the above example unfolds into the following shape:

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7


To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.

Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?

# Method of Solve
- The Part 01 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
from collections import defaultdict, deque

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

# Start from every light on the outer border (fewer than 4 neighbors)
queue = deque(node for node, neighbors in adj.items() if len(neighbors) < 4)
visited = set(queue)
last = None

while queue:
    last = queue.popleft()
    for nxt in adj[last]:
        if nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

print("Middle light ID:", last)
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

const visited = new Set();
const queue = [];

// Start from every light on the outer border (fewer than 4 neighbors)
for (const [node, neighbors] of adj.entries()) {
  if (neighbors.size < 4) {
    visited.add(node);
    queue.push(node);
  }
}

for (let head = 0; head < queue.length; head++) {
  const curr = queue[head];
  for (const next of adj.get(curr)) {
    if (!visited.has(next)) {
      visited.add(next);
      queue.push(next);
    }
  }
}

console.log("Middle light ID:", queue[queue.length - 1]);
```
- This Solves The Part 01 of this challenge.
