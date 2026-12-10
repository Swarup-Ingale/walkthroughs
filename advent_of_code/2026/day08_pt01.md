# URL
https://adventofcode.com/2026/day/8

# Description
--- Day 8: Word Pass ---

This mountain pass is the only entrance to a large underground neutrino collector, and so the Elves made sure to put a dedicated train station here for easy neutrino transportation.

To access the facility, you need to know a special word which acts as the password for the pass. The pass password word used to be too easy to guess, so now the Elves instead generate it anticryptographically from a seed and some parameters (your puzzle input). Once generated, you can pass the pass password word challenge by passing the pass password word to the pass facility warden.

The seed is a small string of letters that act as the starting point for the string extension algorithm. The algorithm lets you generate a much longer string of letters from the seed. The parameters tell you which letters in the much longer string are the actual password.

The algorithm extends the seed into a much longer string over a series of steps. Each step takes the string from the previous step as input and produces a new, longer string. (On step 1, there is no previous step, and so its input is the seed.)

On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string, step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.

For example, suppose you had the following situation:

Seed: abcde
Password start: 60
Password length: 8


First, use the algorithm to extend the seed until it is long enough to contain the password. In this diagram, ^ points at the letters that are about to be copied, and v points at where those letters ended up (in reverse order) after that step completed:

Step 1:
abcde
^    v
abcdea

Step 2:
abcdea
 ^^   vv
abcdeacb

Step 3:
abcdeacb
  ^^^   vvv
abcdeacbedc

Step 4:
abcdeacbedc
   ^^^^    vvvv
abcdeacbedccaed

Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae

Step 6:
abcdeacbedccaedebcae
     ^^^^^^         vvvvvv
abcdeacbedccaedebcaecdebca

Step 7:
abcdeacbedccaedebcaecdebca
      ^^^^^^^             vvvvvvv
abcdeacbedccaedebcaecdebcaaccdebc

Step 8:
abcdeacbedccaedebcaecdebcaaccdebc
       ^^^^^^^^                  vvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

Step 9:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
        ^^^^^^^^^                        vvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

Step 10:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
         ^^^^^^^^^^                               vvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

Step 11:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
          ^^^^^^^^^^^                                       vvvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc


Once the string is long enough to contain the password, it can be read from the string based on the "Password start" and "Password length" parameters:

Password starting at 60th letter, 8 letters long:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
                                                           ^^^^^^^^


So, in this example, the password is dceacbed.

Using the seed, password start, and password length given to you by the Elves, what is the password?

# Method of Solve
- The Part 01 of this challenge can be solved using the following code:
- The Python version is as follows:
```python
import re
import math

with open("input08", "r") as f:
	raw = f.read()

seed = re.search(r"Seed:\s*(\S+)", raw, re.I).group(1)
start = int(re.search(r"Password start:\s*(\d+)", raw, re.I).group(1))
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
const start = BigInt(raw.match(/Password start:\s*(\d+)/i)[1]);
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
- This Solves The Part 01 of this challenge.
