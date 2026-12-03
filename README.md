# Sweetheart — a warm little companion, under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=makefun&utm_medium=badge&utm_campaign=aizen99829)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/aizen99829/entry-smallest-sweetheart-20261203/rank.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=makefun&utm_medium=badge&utm_campaign=aizen99829)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/aizen99829/entry-smallest-sweetheart-20261203/reward.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=makefun&utm_medium=badge&utm_campaign=aizen99829)

Sweetheart is a tiny offline companion in a single Python file. It
greets you by name, notices how you feel, remembers the small facts
you share during a session, and keeps one steady, gentle persona
from the first hello to the last goodnight.


## What it does

- **Greets and names you** — say "Hi, I'm Maya" and Sweetheart
  will use your name for the rest of the conversation.
- **Reads your mood** — tired, sad, stressed, happy, excited,
  upset, bored or unwell each get a different, genuinely warm reply.
- **Remembers within a session** — "My favourite tea is jasmine"
  is stored, and "What do you remember about me?" recalls your
  name, your mood and every favourite you shared.
- **Stays in character** — one consistent persona: kind, patient,
  never rushed, never judgemental.

## Run it

```sh
python3 main.py            # demo conversation, prints a transcript
echo "Hi, I'm Maya." | python3 main.py   # your own lines via stdin
```

No dependencies, no network, Python 3.13 stdlib only. It prints
the transcript to stdout and also writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`),
best-effort, then exits 0.


## How it works

One file, three small ideas:

1. `Memory` holds the session: name, mood, favourites.
2. Small pattern matchers pull a name ("my name is ..."),
   a mood ("I'm feeling tired") or a fact ("my favourite
   tea is jasmine") out of each line.
3. `respond()` answers from that memory, so a later question
   like "What's my name?" or "What do you remember about me?"
   is answered from what you actually said — not from a script.

## Size

The whole repository is just `main.py`, `README.md` and
`LICENSE` — comfortably under the 16 KB limit for this bounty.

## License

MIT — see `LICENSE`.


## A taste

```text
Sweetheart: Hello, friend. I'm Sweetheart, and I'm really glad
  you're here. What's your name?
You: Hi, I'm Maya.
Sweetheart: What a lovely name, Maya. It's a pleasure to meet you
  properly. How are you feeling today?
You: What do you remember about me?
Sweetheart: Of course, I remember: your name is Maya; you were
  feeling tired; your favourite tea is jasmine. See? I was
  listening the whole time.
```
