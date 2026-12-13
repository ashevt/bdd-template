# Echo · a complete change in miniature

A learner claps 170 metres from a wall. Should the sound return after half a second or one second? Read [the intent](docs/product.md), [feature](docs/features/hear_an_echo.md) and [agreement](docs/behavior.md). Run `make example` from the repository root.

The fixed implementation counts the journey back. The example supplies a literal expected result. Repeating the calculation in the test would hide the original error. A different case exercises replay from history. Two outline rows check that impossible distances leave it unchanged.

## Reproduce the bug safely

From the root after `make setup`, run this in a disposable directory. The commands do not edit your checkout.

```sh
sandbox=$(mktemp -d)
cp -R examples/echo "$sandbox/echo"
runner="$PWD/.venv/bin/python"
sed 's/2 \* metres \/ 340/metres \/ 340/' examples/echo/lesson.py > "$sandbox/echo/lesson.py"
(cd "$sandbox/echo" && "$runner" -m behave specs --no-color)
```

Expect one failure with `Expected 1.0 s, got 0.5`. Now copy the fixed implementation into the same experiment and leave the feature file alone.

```sh
cp examples/echo/lesson.py "$sandbox/echo/lesson.py"
(cd "$sandbox/echo" && "$runner" -m behave specs --no-color)
```

Expect four passing scenarios. The [red revision](https://github.com/ashevt/bdd-template/commit/4a09b3ba1eeebedd0be08e22d41439e5d01c1ad8) and [fix](https://github.com/ashevt/bdd-template/commit/d47dd67dc06ab9087249d528abd93fb1cf42cf45) live in the original template history.

## Try the first real change

Ask a teammate whether a successful clap at 85 metres should be displayed as half a second or rounded to a whole second. Distinguish the physical measurement from the display rule. Before building a display, agree on the output, capture a clause and add a distinguishing example. Keep the earlier expectations intact.

This is an in-memory simulation. It cannot establish that a child understands the idea, a microphone works or history survives a process restart.
