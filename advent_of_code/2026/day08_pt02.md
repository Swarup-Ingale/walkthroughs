# URL
https://adventofcode.com/2026/day/8#part2

# Description
--- Part Two ---

The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

You need to add 100000000000000 to the "Password start" value.

So, using the same example as before:

Seed: abcde
Password start: 60
Password length: 8


The actual password start value you would need to use in this example is 100000000000060. After running the string extension algorithm a bit longer, you can find the correct password in the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.

Add 100000000000000 to your password start. What is the new password?

# Method of Solve
- The Part 02 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
import re
import math

with open("input08", "r") as f:
	raw = f.read()

seed = re.search(r"Seed:\s*(\S+)", raw, re.I).group(1)
start = (int(re.search(r"Password start:\s*(\d+)", raw, re.I).group(1)) + 100_000_000_000_000)
length = int(re.search(r"Password length:\s*(\d+)", raw, re.I).group(1))

L0 = len(seed)

def char_at(idx: int) -> str:
	while idx >= L0:
		d = idx - L0
		m = math.isqrt(2 * d)
		n = m + 1 if m * (m + 1) <= 2 * d else m
		step_start = L0 + (n - 1) * n // 2
		k = idx - step_start
		idx = 2 * n - 2 - k
	return seed[idx]

password = "".join(char_at(start - 1 + i) for i in range(length))
print(f"Password is : {password}")
```
- The JavaScript version is as follows:
```javascript
const fs = require("fs");

const raw = fs.readFileSync("input08", "utf8");
const seed = raw.match(/Seed:\s*(\S+)/i)[1];
const start =
  BigInt(raw.match(/Password start:\s*(\d+)/i)[1]) + 100000000000000n;
const length = Number(raw.match(/Password length:\s*(\d+)/i)[1]);

const L0 = BigInt(seed.length);

function isqrt(n) {
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length + 1) >> 1n);
  while (true) {
    const next = (x + n / x) >> 1n;
    if (next >= x) return x;
    x = next;
  }
}

function charAt(idx) {
  while (idx >= L0) {
    const d = idx - L0;
    const m = isqrt(2n * d);
    const n = m * (m + 1n) <= 2n * d ? m + 1n : m;
    const stepStart = L0 + ((n - 1n) * n) / 2n;
    const k = idx - stepStart;
    idx = 2n * n - 2n - k;
  }
  return seed[Number(idx)];
}

let password = "";
for (let i = 0; i < length; i++) {
  password += charAt(start - 1n + BigInt(i));
}

console.log("Password:", password);
```
- This Concludes Day 08 of The Advent of Code.
