# URL
https://adventofcode.com/2026/day/1#part2#part2

# Description
--- Part Two ---

That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the example list above, the three least common IDs are 45, 78, and 55; these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
from collections import Counter
import math

with open("input01", "r") as f:
	ids = [int(line.strip()) for line in f if line.strip()]

bottom_three = [id_num for id_num, _ in Counter(ids).most_common()[-3:]]
print("Bottom 3 IDs:", bottom_three)
print("Product:", math.prod(bottom_three))
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");
const ids = fs
	.readFileSync("input01", "utf-8")
	.trim()
	.split(/\s+/)
  	.map(Number);

const counts = new Map();
for (const id of ids) {
	counts.set(id, (counts.get(id) || 0) + 1);
}

const bottomThree = [...counts.entries()]
	.sort((a, b) => a[1] - b[1])
	.slice(0, 3)
	.map(([id]) => id);

const product = bottomThree.reduce((acc, id) => acc * id, 1);

console.log("Bottom 3 IDs:", bottomThree);
console.log("Product:", product);
```
- This Concludes Day 01 of The Advent of Code.
