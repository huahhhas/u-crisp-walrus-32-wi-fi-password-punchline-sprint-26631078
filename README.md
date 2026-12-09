[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/huahhhas/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/huahhhas/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
# Wi-Fi Password Punchline Sprint

One original line of comedy about Wi-Fi passwords:

> I changed the Wi-Fi password to something unguessable: my own birthday. Nobody guessed it. Including me.

The setup promises a clever, unguessable password; the punchline snaps it twice — first nobody else can guess it, then not even the person who chose it. The password itself is what the joke turns on.

## Run it

```sh
python3 main.py
```

This writes the 104-character line to `/output/entry.txt` (set `ENTRY_OUT` to write elsewhere for local testing). Python 3.13, standard library only, no network access, fully deterministic — the output is the same on every run.

Verified locally: two runs produced byte-identical output, sha256 `246c48bb64d93fdd2da34fdd72fb01ab71e3ea317e66d9fd1af345833bf99325` (105 bytes, one line plus a trailing newline).

## Files

- `main.py` — the entry program; validates the line against the 1–140 character gate, writes it, then reads it back to confirm what landed on disk.
- `LICENSE` — MIT.
