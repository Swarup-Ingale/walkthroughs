# URL
https://adventofcode.com/2026/day/5

# Description
--- Day 5: Rhythmic Factory ---

You exit the mountain pass and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]


Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]


The sum of all of these numbers (counting each distinct number only once) is 4268.

Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?

# Method of Solve
- The Part 01 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
import re


def press(val: int, btn: str) -> int:
    if btn == "oct":
        return int(format(val, "o"))
    if btn == "bksp":
        return val // 10
    if btn.startswith("*"):
        return val * int(btn[1:])
    if btn.startswith("/"):
        return val // int(btn[1:])
    if "->" in btn:
        a, b = btn.split("->", 1)
        return int(str(val).replace(a, b))
    # [A]: append A (or replace 0)
    return int(btn) if val == 0 else int(f"{val}{btn}")


with open("input05", "r") as f:
    buttons = [b.strip() for b in re.findall(r"\[([^\]]+)\]", f.read())]

visited = {0}
frontier = {0}

for _ in range(3):
    next_frontier = set()
    for val in frontier:
        for btn in buttons:
            nxt = press(val, btn)
            if nxt not in visited:
                visited.add(nxt)
                next_frontier.add(nxt)
    frontier = next_frontier

print("Reachable count:", len(visited))
print("Sum:", sum(visited))
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");

const raw = fs.readFileSync("input05", "utf8");
const buttons = [...raw.matchAll(/\[([^\]]+)\]/g)].map((m) => m[1].trim());

function press(val, btn) {
  if (btn === "oct") {
    return BigInt(val.toString(8));
  }
  if (btn === "bksp") {
    return val / 10n;
  }
  if (btn.startsWith("*")) {
    return val * BigInt(btn.slice(1));
  }
  if (btn.startsWith("/")) {
    return val / BigInt(btn.slice(1));
  }
  if (btn.includes("->")) {
    const [a, b] = btn.split("->");
    return BigInt(val.toString().replaceAll(a, b));
  }
  // [A]: append A (or replace 0)
  return val === 0n ? BigInt(btn) : BigInt(val.toString() + btn);
}

const visited = new Set([0n]);
let frontier = [0n];

for (let step = 0; step < 3; step++) {
  const nextFrontier = [];
  for (const val of frontier) {
    for (const btn of buttons) {
      const next = press(val, btn);
      if (!visited.has(next)) {
        visited.add(next);
        nextFrontier.push(next);
      }
    }
  }
  frontier = nextFrontier;
}

let sum = 0n;
for (const val of visited) sum += val;

console.log("Reachable count:", visited.size);
console.log("Sum:", sum.toString());
```
- This Solves The Part 01 of this challenge.
