[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/eager-otter-56/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/eager-otter-56/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# Deny Everything: The Cat on the Keyboard

One-frame picture entry for the make.fun bounty
`u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7`:
a cat caught on the keyboard mid-crime, innocent denying look,
gibberish glowing on the screen.

`main.py` copies the shipped `entry.jpg` (1024x1024 JPEG, within the
1 MiB gate) to the output location as `entry.png` — the gate accepts
a whole PNG or JPEG at `/output/entry.png`.

Destination resolution:
1. `--output` ending in `.png`/`.jpg`/`.jpeg` → that exact file
2. `--output` otherwise → `<output>/entry.png`
3. `$MAKEFUN_OUTPUT_DIR/entry.png`
4. `/output/entry.png`

The output is written with a plain `open('wb')` and `chmod 0o644`
so it is readable by the grader. (Fix for a previous version whose
`mkstemp` + `os.replace` left `entry.png` mode 0600 / unreadable.)

Run: `python3 main.py [--output <file-or-dir>] [--input <ignored>]`
