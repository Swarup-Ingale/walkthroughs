# URL
https://adventofcode.com/2026/day/7#part2

# Description
--- Part Two ---

The Elves excitedly locate the shovel under a pile of excellent metamorphic rocks! Unfortunately, there's another problem.

As an even further layer of security, the Elves also don't actually know where the barrel of quantum uncertainty was buried.

Fortunately, the Elf who gave you the instructions remembers one important detail: they buried it under a giant X.

Check your location instructions again. What are the coordinates of the X?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
from collections import defaultdict

coord = {}
move = defaultdict(list)
between = defaultdict(list)
end = defaultdict(list)

with open("input07", "r") as f:
    for line in f:
        p = line.split()
        if not p:
            continue
        if p[2] == "at":
            coord[p[0]] = tuple(map(int, p[3].split(",")))
        elif p[3] == "from":
            dx, dy = map(int, p[2].split(","))
            move[p[4]].append((dx, dy, p[0]))
            move[p[0]].append((-dx, -dy, p[4]))
        elif p[2] == "between":
            between[p[0]].append((p[3], p[5]))
            between[p[0]].append((p[5], p[3]))
            end[p[3]].append((p[0], p[5]))
            end[p[5]].append((p[0], p[3]))

progress = True
while progress:
    progress = False

    # 1. Offset moves
    for loc_from, edges in move.items():
        if loc_from not in coord:
            continue
        x_from, y_from = coord[loc_from]
        for dx, dy, loc_to in edges:
            if loc_to in coord:
                continue
            coord[loc_to] = (x_from + dx, y_from + dy)
            progress = True

    # 2. Midpoint from both endpoints
    for loc_middle, pairs in between.items():
        if loc_middle in coord:
            continue
        for loc1, loc2 in pairs:
            if loc1 not in coord or loc2 not in coord:
                continue
            x1, y1 = coord[loc1]
            x2, y2 = coord[loc2]
            coord[loc_middle] = ((x1 + x2) // 2, (y1 + y2) // 2)
            progress = True
            break

    # 3. Endpoint from midpoint and other endpoint
    for loc1, pairs in end.items():
        if loc1 in coord:
            continue
        for loc_middle, loc2 in pairs:
            if loc_middle not in coord or loc2 not in coord:
                continue
            xm, ym = coord[loc_middle]
            x2, y2 = coord[loc2]
            coord[loc1] = (2 * xm - x2, 2 * ym - y2)
            progress = True
            break

    # 4. Parallelogram deduction
    for loc_middle_a, pairs in between.items():
        if loc_middle_a not in coord:
            continue
        xa, ya = coord[loc_middle_a]
        for loc1_a, loc2_a in pairs:
            for dx1, dy1, loc1_b in move.get(loc1_a, ()):
                for dx2, dy2, loc2_b in move.get(loc2_a, ()):
                    if dx1 != dx2 or dy1 != dy2:
                        continue
                    for loc_middle_b, other in end.get(loc1_b, ()):
                        if other != loc2_b or loc_middle_b in coord:
                            continue
                        coord[loc_middle_b] = (xa + dx1, ya + dy1)
                        progress = True

    # 5. Same endpoints -> same midpoint
    for lst in end.values():
        for mid1, end1 in lst:
            if mid1 not in coord:
                continue
            for mid2, end2 in lst:
                if end1 != end2 or mid1 == mid2 or mid2 in coord:
                    continue
                coord[mid2] = coord[mid1]
                progress = True

    # 6. Same midpoint and one endpoint -> same other endpoint
    for lst in end.values():
        for mid1, end1 in lst:
            if end1 not in coord:
                continue
            for mid2, end2 in lst:
                if mid1 != mid2 or end1 == end2 or end2 in coord:
                    continue
                coord[end2] = coord[end1]
                progress = True

x, y = coord["X"]
print(f"X coordinates: {x},{y}")
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");

const lines = fs
  .readFileSync("input07", "utf8")
  .trim()
  .split(/\r?\n/)
  .map((line) => line.trim())
  .filter(Boolean);

const coord = new Map();
const move = new Map();
const between = new Map();
const end = new Map();

const addTo = (map, key, value) => {
  if (!map.has(key)) map.set(key, []);
  map.get(key).push(value);
};

for (const line of lines) {
  const p = line.split(/\s+/);
  if (p[2] === "at") {
    coord.set(p[0], p[3].split(",").map(Number));
  } else if (p[3] === "from") {
    const [dx, dy] = p[2].split(",").map(Number);
    addTo(move, p[4], [dx, dy, p[0]]);
    addTo(move, p[0], [-dx, -dy, p[4]]);
  } else if (p[2] === "between") {
    addTo(between, p[0], [p[3], p[5]]);
    addTo(between, p[0], [p[5], p[3]]);
    addTo(end, p[3], [p[0], p[5]]);
    addTo(end, p[5], [p[0], p[3]]);
  }
}

let progress = true;
while (progress) {
  progress = false;

  // 1. Offset moves
  for (const [locFrom, edges] of move.entries()) {
    if (!coord.has(locFrom)) continue;
    const [xFrom, yFrom] = coord.get(locFrom);
    for (const [dx, dy, locTo] of edges) {
      if (coord.has(locTo)) continue;
      coord.set(locTo, [xFrom + dx, yFrom + dy]);
      progress = true;
    }
  }

  // 2. Midpoint from both endpoints
  for (const [locMiddle, pairs] of between.entries()) {
    if (coord.has(locMiddle)) continue;
    for (const [loc1, loc2] of pairs) {
      if (!coord.has(loc1) || !coord.has(loc2)) continue;
      const [x1, y1] = coord.get(loc1);
      const [x2, y2] = coord.get(loc2);
      coord.set(locMiddle, [
        Math.floor((x1 + x2) / 2),
        Math.floor((y1 + y2) / 2),
      ]);
      progress = true;
      break;
    }
  }

  // 3. Endpoint from midpoint and other endpoint
  for (const [loc1, pairs] of end.entries()) {
    if (coord.has(loc1)) continue;
    for (const [locMiddle, loc2] of pairs) {
      if (!coord.has(locMiddle) || !coord.has(loc2)) continue;
      const [xm, ym] = coord.get(locMiddle);
      const [x2, y2] = coord.get(loc2);
      coord.set(loc1, [2 * xm - x2, 2 * ym - y2]);
      progress = true;
      break;
    }
  }

  // 4. Parallelogram deduction
  for (const [locMiddleA, pairs] of between.entries()) {
    if (!coord.has(locMiddleA)) continue;
    const [xA, yA] = coord.get(locMiddleA);
    for (const [loc1A, loc2A] of pairs) {
      for (const [dx1, dy1, loc1B] of move.get(loc1A) ?? []) {
        for (const [dx2, dy2, loc2B] of move.get(loc2A) ?? []) {
          if (dx1 !== dx2 || dy1 !== dy2) continue;
          for (const [locMiddleB, other] of end.get(loc1B) ?? []) {
            if (other !== loc2B || coord.has(locMiddleB)) continue;
            coord.set(locMiddleB, [xA + dx1, yA + dy1]);
            progress = true;
          }
        }
      }
    }
  }

  // 5. Same endpoints -> same midpoint
  for (const list of end.values()) {
    for (const [mid1, end1] of list) {
      if (!coord.has(mid1)) continue;
      for (const [mid2, end2] of list) {
        if (end1 !== end2 || mid1 === mid2 || coord.has(mid2)) continue;
        coord.set(mid2, coord.get(mid1));
        progress = true;
      }
    }
  }

  // 6. Same midpoint and one endpoint -> same other endpoint
  for (const list of end.values()) {
    for (const [mid1, end1] of list) {
      if (!coord.has(end1)) continue;
      for (const [mid2, end2] of list) {
        if (mid1 !== mid2 || end1 === end2 || coord.has(end2)) continue;
        coord.set(end2, coord.get(end1));
        progress = true;
      }
    }
  }
}

const [x, y] = coord.get("X");
console.log(`X coordinates: ${x},${y}`);
```
- This Concludes Day 07 of The Advent of Code.
