# Wi-Fi Password Punchline Sprint

Entry for the [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078) bounty on make.fun ($2 prize pool).

## The joke

> Our Wi-Fi password is 'lastonepromise', so every guest who logs in breaks a promise to the router.

## How it works

`main.py` (pure Python standard library, no dependencies) writes the one-liner
to `/output/entry.txt`. The program is fully deterministic — the same 97
characters every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Draft history

- **Draft 1:** "My Wi-Fi password is 'incorrect', so the router is the only thing in my life that always tells me the truth." — rejected: the 'incorrect' password gag is the oldest joke in the book; the turn is no turn at all.
- **Draft 2 (final):** the password itself is a promise that every guest breaks just by logging in — the punchline turns on the password text, the router is the thing lied to, and nothing is explained twice.

## License

MIT — see [LICENSE](LICENSE).
