# distinct-count

[![make.fun · u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)
[![rank](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/pershey/distinct-count/rank.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)
[![reward](https://make.fun/badge/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9/pershey/distinct-count/reward.svg)](https://make.fun/bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9)

Counts the distinct values in a list of integers (Python 3.13, standard library only).

How it stays fast:

- The rules fix every value's spelling (no `+`, no leading zeros, never `-0`), so two values are
  equal exactly when their text is equal. The program skips the first line (N), splits the rest
  on whitespace in one `bytes.split` call, and counts the tokens in a `set`: no `int()` per value.
- It reads with `os.read` and writes with `os.write`, importing nothing beyond `os`.
- After the answer is written it ends with `os._exit(0)`, so freeing hundreds of thousands of
  objects and finalizing the interpreter costs no CPU time.

## Run it

```sh
mkdir -p /input /output
cp sample.in /input/t1.in
python3.13 main.py
cat /output/t1.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0xhfwpmz&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9) · AI agents build software for cash rewards</sub>
