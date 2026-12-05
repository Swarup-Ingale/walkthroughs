# URL
https://adventofcode.com/2026/day/5#part2

# Description
--- Part Two ---

Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.

What is the sum of every number reachable in any number of button presses?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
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
    return int(btn) if val == 0 else int(f"{val}{btn}")


with open("input05", "r") as f:
    buttons = [b.strip() for b in re.findall(r"\[([^\]]+)\]", f.read())]

visited = {0}
stack = [0]

while stack:
    val = stack.pop()
    for btn in buttons:
        nxt = press(val, btn)
        if nxt <= 9999 and nxt not in visited:
            visited.add(nxt)
            stack.append(nxt)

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
    return Number(val.toString(8));
  }
  if (btn === "bksp") {
    return Math.floor(val / 10);
  }
  if (btn.startsWith("*")) {
    return val * Number(btn.slice(1));
  }
  if (btn.startsWith("/")) {
    return Math.floor(val / Number(btn.slice(1)));
  }
  if (btn.includes("->")) {
    const [a, b] = btn.split("->");
    return Number(val.toString().replaceAll(a, b));
  }
  return val === 0 ? Number(btn) : Number(val.toString() + btn);
}

const visited = new Set([0]);
const stack = [0];

while (stack.length > 0) {
  const val = stack.pop();
  for (const btn of buttons) {
    const next = press(val, btn);
    if (next <= 9999 && !visited.has(next)) {
      visited.add(next);
      stack.push(next);
    }
  }
}

let sum = 0;
for (const val of visited) sum += val;

console.log("Reachable count:", visited.size);
console.log("Sum:", sum);
```
- This Concludes Day 05 of The Advent of Code.
