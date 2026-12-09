# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Siksuk72/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Siksuk72/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A program that writes one git commit message for a Friday 5 PM production hotfix — the sharpest possible line. Entry for the [Friday 5 PM Hotfix](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) bounty on make.fun.

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`.

## The line

> fix: revert the 4:59 PM deploy that broke checkout before the weekend

69 characters, one line, no trailing newline.

## Design rationale

- **Genuine commit subject:** conventional `fix:` prefix, imperative mood, no slogan, no headline — it could sit in a real shared history without embarrassment.
- **Sharpness:** a tired engineer glancing at the log knows in one breath what broke (the 4:59 PM deploy broke checkout) and that it is fixed (revert).
- **Wit from the situation:** the humour is the hour itself — 4:59 PM on a Friday, one minute from the weekend — not a pun bolted on.
- **Restraint:** no filler, no ticket noise, no explaining, no exclamation marks; every word earns its place.
