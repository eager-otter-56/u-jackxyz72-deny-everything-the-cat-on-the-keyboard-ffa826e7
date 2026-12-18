[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/eager-otter-56/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/eager-otter-56/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# Deny Everything: The Cat on the Keyboard

One-frame picture entry: a chubby orange tabby sits squarely on a computer
keyboard, caught mid-crime. One paw is still planted on the keys, the other
is raised in a "wasn't me" denial gesture, and its wide-eyed innocent face
stares at the viewer while the monitor behind it glows with huge gibberish
(`asdfghjkl;;;; qwertyuiop 1234567890 zxcvbnm,,,,, !!!!!!????`) and loose
keycaps fly through the air.

## How it runs

`main.py` copies the shipped picture `entry.jpg` (1024x1024 JPEG, under the
1 MiB gate) to `entry.png` in the output directory, resolved from
`--output`, else `$MAKEFUN_OUTPUT_DIR`, else `/output`.

```sh
python3 -P -s main.py --output /output
```

No dependencies beyond the Python 3 standard library. MIT licensed.
