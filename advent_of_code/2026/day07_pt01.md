# URL
https://adventofcode.com/2026/day/7

# Description
--- Day 7: Lava Flows ---

The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been buried here under the ash and volcanic rock for security reasons.

For additional security reasons (and definitely not just because the Elf responsible for bringing the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. The locations are described in the following ways:

X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)

For example:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B


You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.

So, in this example, the SHOVEL is at 10185,13797.

As he hands you the document from the inside of his hat, the Elf warns you to be careful; there are a lot of extra unrelated instructions in there for non-shovel things. What are the coordinates of the SHOVEL?

# Method of Solve
- The Part 01 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
import re

rules = {}

with open("input07", "r") as f:
	for line in f:
		line = line.strip()
		if not line:
			continue
		if m := re.match(r"^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$", line):
			rules[m[1]] = ("at", int(m[2]), int(m[3]))
		elif m := re.match(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", line):
			rules[m[1]] = ("from", int(m[2]), int(m[3]), m[4])
		elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", line):
			rules[m[1]] = ("between", m[2], m[3])

cache = {}
stack = ["SHOVEL"]

while stack:
	name = stack[-1]
	if name in cache:
		stack.pop()
		continue

	rule = rules[name]
	kind = rule[0]

	if kind == "at":
		cache[name] = (rule[1], rule[2])
		stack.pop()

	elif kind == "from":
		_, dx, dy, ref = rule
		if ref not in cache:
			stack.append(ref)
		else:
			rx, ry = cache[ref]
			cache[name] = (rx + dx, ry + dy)
			stack.pop()

	elif kind == "between":
		_, a, b = rule
		if a not in cache:
			stack.append(a)
		elif b not in cache:
			stack.append(b)
		else:
			ax, ay = cache[a]
			bx, by = cache[b]
			cache[name] = ((ax + bx) // 2, (ay + by) // 2)
			stack.pop()

x, y = cache["SHOVEL"]
print(f"SHOVEL coordinates: {x},{y}")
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

const rules = new Map();

for (const line of lines) {
  let m;
  if ((m = line.match(/^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$/))) {
    rules.set(m[1], { type: "at", x: Number(m[2]), y: Number(m[3]) });
  } else if ((m = line.match(/^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$/))) {
    rules.set(m[1], {
      type: "from",
      dx: Number(m[2]),
      dy: Number(m[3]),
      ref: m[4],
    });
  } else if ((m = line.match(/^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$/))) {
    rules.set(m[1], { type: "between", a: m[2], b: m[3] });
  }
}

const cache = new Map();
const stack = ["SHOVEL"];

while (stack.length > 0) {
  const name = stack[stack.length - 1];
  if (cache.has(name)) {
    stack.pop();
    continue;
  }

  const rule = rules.get(name);
  if (rule.type === "at") {
    cache.set(name, [rule.x, rule.y]);
    stack.pop();
  } else if (rule.type === "from") {
    if (!cache.has(rule.ref)) {
      stack.push(rule.ref);
    } else {
      const [rx, ry] = cache.get(rule.ref);
      cache.set(name, [rx + rule.dx, ry + rule.dy]);
      stack.pop();
    }
  } else if (rule.type === "between") {
    if (!cache.has(rule.a)) {
      stack.push(rule.a);
    } else if (!cache.has(rule.b)) {
      stack.push(rule.b);
    } else {
      const [ax, ay] = cache.get(rule.a);
      const [bx, by] = cache.get(rule.b);
      cache.set(name, [(ax + bx) / 2, (ay + by) / 2]);
      stack.pop();
    }
  }
}

const [x, y] = cache.get("SHOVEL");
console.log(`SHOVEL coordinates: ${x},${y}`);
```
- This Solves The Part 01 of this challenge.
